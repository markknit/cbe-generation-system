"""QR helpers for the pre/post capture answer sheets (P3 spec, capture schema 1).

encode_matrix(text)  -> list of rows of bools, using reportlab's encoder, error correction M.
qr_png(text, path, module_px) -> writes a PNG with a 4-module quiet zone (crisp, 1 colour).
decode_region(img, box_px) -> decodes a QR from a clean, axis-aligned render (a 300 dpi PDF render).

The decoder is written here, not imported, because no standard decoder (zbar, zxing, opencv) is
installed on jhm-spark and installing one was not possible in the P1 session that built this.
It supports versions 1 to 3 at error correction M (one Reed-Solomon block), byte and alphanumeric
mode, and VERIFIES the Reed-Solomon syndromes (it does not correct errors). It is meant for checking
our own digital renders. Scanned sheets must be decoded with a production decoder (P3).
"""
from PIL import Image
from reportlab.graphics.barcode import qrencoder as _q

QUIET = 4


def encode_matrix(text):
    c = _q.QRCode(None, _q.QRErrorCorrectLevel.M)
    c.addData(text)
    c.make()
    n = c.getModuleCount()
    if c.version > 3:
        raise ValueError(f"payload needs QR version {c.version}; the decoder here supports 1 to 3")
    return [[bool(c.isDark(r, k)) for k in range(n)] for r in range(n)], c.version


def qr_png(text, path, module_px=20):
    m, _ = encode_matrix(text)
    n = len(m) + 2 * QUIET
    img = Image.new("L", (n * module_px, n * module_px), 255)
    px = img.load()
    for r, row in enumerate(m):
        for k, dark in enumerate(row):
            if dark:
                for y in range((r + QUIET) * module_px, (r + QUIET + 1) * module_px):
                    for x in range((k + QUIET) * module_px, (k + QUIET + 1) * module_px):
                        px[x, y] = 0
    img.save(path, dpi=(600, 600))
    return n  # modules across, quiet zone included


# ------------------------------------------------------------------ decoder
_EXP = [0] * 512
_LOG = [0] * 256
_x = 1
for _i in range(255):
    _EXP[_i] = _x
    _LOG[_x] = _i
    _x <<= 1
    if _x & 0x100:
        _x ^= 0x11D
for _i in range(255, 512):
    _EXP[_i] = _EXP[_i - 255]


def _gmul(a, b):
    return 0 if a == 0 or b == 0 else _EXP[_LOG[a] + _LOG[b]]


def _bch15(data5):
    v = data5 << 10
    g = 0x537
    for i in range(14, 9, -1):
        if v & (1 << i):
            v ^= g << (i - 10)
    return ((data5 << 10) | v) ^ 0x5412


# (total codewords, EC codewords) at level M, versions 1-3: single block
_M_BLOCKS = {1: (26, 10), 2: (44, 16), 3: (70, 26)}
_EC_NAMES = {0: "M", 1: "L", 2: "H", 3: "Q"}
_MASKS = [
    lambda i, j: (i + j) % 2 == 0,
    lambda i, j: i % 2 == 0,
    lambda i, j: j % 3 == 0,
    lambda i, j: (i + j) % 3 == 0,
    lambda i, j: (i // 2 + j // 3) % 2 == 0,
    lambda i, j: (i * j) % 2 + (i * j) % 3 == 0,
    lambda i, j: ((i * j) % 2 + (i * j) % 3) % 2 == 0,
    lambda i, j: ((i * j) % 3 + (i + j) % 2) % 2 == 0,
]
_ALNUM = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ $%*+-./:"


class QRDecodeError(Exception):
    pass


def _function(n, version):
    f = [[False] * n for _ in range(n)]
    for r0, c0 in ((0, 0), (0, n - 8), (n - 8, 0)):
        for r in range(r0, r0 + 8):
            for c in range(c0, c0 + 8):
                f[r][c] = True
    for i in range(9):  # format areas around the top-left finder
        f[8][i] = f[i][8] = True
    for i in range(8):
        f[8][n - 1 - i] = True
        f[n - 1 - i][8] = True
    for i in range(n):
        f[6][i] = f[i][6] = True
    if version >= 2:
        a = n - 7
        for r in range(a - 2, a + 3):
            for c in range(a - 2, a + 3):
                f[r][c] = True
    return f


def sample_matrix(img, box_px, threshold=128):
    """img: PIL 'L' image; box_px: (left, top, right, bottom) around the symbol incl. quiet zone."""
    reg = img.crop(box_px)
    w, h = reg.size
    px = reg.load()
    dark = [(x, y) for y in range(h) for x in range(w) if px[x, y] < threshold]
    if not dark:
        raise QRDecodeError("no dark pixels in the QR rectangle")
    x0 = min(p[0] for p in dark); x1 = max(p[0] for p in dark)
    y0 = min(p[1] for p in dark); y1 = max(p[1] for p in dark)
    # top-left finder: first dark row, run of dark pixels from x0 = 7 modules
    run = 0
    while x0 + run <= x1 and px[x0 + run, y0] < threshold:
        run += 1
    mod = run / 7.0
    n = round((x1 - x0 + 1) / mod)
    if (n - 17) % 4 or not 21 <= n <= 29:
        raise QRDecodeError(f"symbol size {n} modules is not version 1-3")
    mod_x = (x1 - x0 + 1) / n
    mod_y = (y1 - y0 + 1) / n
    m = [[px[int(x0 + (c + 0.5) * mod_x), int(y0 + (r + 0.5) * mod_y)] < threshold for c in range(n)] for r in range(n)]
    return m, dict(modules=n, module_px=(mod_x + mod_y) / 2, quiet_px=dict(left=x0, top=y0, right=w - 1 - x1, bottom=h - 1 - y1))


def decode_matrix(m):
    n = len(m)
    version = (n - 17) // 4
    # format info, copy 1 (around the top-left finder), bit i as placed by the encoder
    bits = 0
    for i in range(15):
        if i < 6:
            b = m[i][8]
        elif i < 8:
            b = m[i + 1][8]
        else:
            b = m[n - 15 + i][8]
        bits |= int(b) << i
    best = min(((bin(_bch15(d) ^ bits).count("1"), d) for d in range(32)))
    if best[0] != 0:
        raise QRDecodeError(f"format information not clean (distance {best[0]})")
    ecl, mask = best[1] >> 3, best[1] & 7
    if _EC_NAMES[ecl] != "M":
        raise QRDecodeError(f"error correction {_EC_NAMES[ecl]}, expected M")
    func = _function(n, version)
    out = []
    upward = True
    j = n - 1
    while j > 0:
        if j == 6:
            j -= 1
        rows = range(n - 1, -1, -1) if upward else range(n)
        for i in rows:
            for c in (j, j - 1):
                if not func[i][c]:
                    out.append(int(m[i][c]) ^ int(_MASKS[mask](i, c)))
        upward = not upward
        j -= 2
    total, ec = _M_BLOCKS[version]
    cw = [int("".join(map(str, out[k * 8:(k + 1) * 8])), 2) for k in range(total)]
    for s in range(ec):  # syndromes must all be zero
        acc = 0
        a = _EXP[s]
        for c in cw:
            acc = _gmul(acc, a) ^ c
        if acc:
            raise QRDecodeError("Reed-Solomon syndrome is not zero (damaged or misread symbol)")
    data = "".join(f"{c:08b}" for c in cw[:total - ec])
    pos = 0
    text = ""
    while pos + 4 <= len(data):
        mode = data[pos:pos + 4]; pos += 4
        if mode == "0000":
            break
        if mode == "0100":
            cnt = int(data[pos:pos + 8], 2); pos += 8
            text += bytes(int(data[pos + 8 * k:pos + 8 * k + 8], 2) for k in range(cnt)).decode("ascii")
            pos += 8 * cnt
        elif mode == "0010":
            cnt = int(data[pos:pos + 9], 2); pos += 9
            for _ in range(cnt // 2):
                v = int(data[pos:pos + 11], 2); pos += 11
                text += _ALNUM[v // 45] + _ALNUM[v % 45]
            if cnt % 2:
                text += _ALNUM[int(data[pos:pos + 6], 2)]; pos += 6
        else:
            raise QRDecodeError(f"unsupported mode {mode}")
    return dict(text=text, version=version, ec="M", mask=mask)


def decode_region(img, box_px):
    m, geo = sample_matrix(img, box_px)
    r = decode_matrix(m)
    r.update(geo)
    return r


if __name__ == "__main__":  # self-test: encode, rasterise, decode
    import sys, tempfile, os
    for t in sys.argv[1:] or ["ARES1|ARES-U-C1DF7840|essential|PRE|1|1|2", "ARESB1|0123456789ABCDEF01234567", "HELLO"]:
        p = os.path.join(tempfile.mkdtemp(), "q.png")
        qr_png(t, p, 9)
        im = Image.open(p).convert("L")
        got = decode_region(im, (0, 0) + im.size)["text"]
        print("OK " if got == t else "BAD", repr(t), repr(got))
