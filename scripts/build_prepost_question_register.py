#!/usr/bin/env python3
"""Build the pre/post teacher-question register (P1, 2026-12-10).

Reads, read-only:
  - the current Build Log of every pre/post set under data/pre_post_assessments
    (latest version per unit: science v2, Maths v3; superseded v1 and the
    Maths Indices v2 draft are skipped)
  - data/review_package_2026-12-04/PrePost_Pilot_Teacher_Questions.docx
    (the 24 numbered items A1 to D6)

Writes:
  data/pre_post_assessments/PREPOST_TEACHER_QUESTIONS_REGISTER_<date>.csv
  data/pre_post_assessments/PREPOST_TEACHER_QUESTIONS_REGISTER_<date>.md

One row per teacher check. Nothing is sent anywhere. Run with the project venv
(python-docx):  venv/bin/python3 scripts/build_prepost_question_register.py
"""
import csv
import re
import sys
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

import docx
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
PP = ROOT / "data" / "pre_post_assessments"
PILOT_DOC = ROOT / "data" / "review_package_2026-12-04" / "PrePost_Pilot_Teacher_Questions.docx"
DATE = "2026-12-10"
OUT_CSV = PP / f"PREPOST_TEACHER_QUESTIONS_REGISTER_{DATE}.csv"
OUT_MD = PP / f"PREPOST_TEACHER_QUESTIONS_REGISTER_{DATE}.md"

OWNER = {
    "Biology": "Biology lead",
    "Chemistry": "Chemistry lead",
    "Physics": "Physics lead",
    "Mathematics": "Maths leads (Esther, Matilda)",
}
MOD_RE = re.compile(r"(?<![A-Za-z0-9])((?:bio|chem|phys|math)_\d_\d)(?!\d)")
HEAD_RE = re.compile(r"^(\d+) {1,2}(\S.*)$")
BULLET_RE = re.compile(r"^(?:[••\-–]\s*|\d+\.\s+)")
# A non-"judge" line becomes a row only if it carries an explicit ask.
CUE_RE = re.compile(
    r"\b(confirm\w*|please check|to check|for the (?:teacher|teachers|maths leads|leads)|"
    r"teachers? (?:may|should|can|to)|ask the|whether|which is right|decide|prefer\w*|"
    r"acceptable|for the teacher to judge)\b|\?",
    re.I,
)
# Process notes and plain statements that match the cue by accident.
NOISE_RE = re.compile(
    r"^(permanent id rule|kenyan places|v2 changes|code changes|pretest and posttest are identical|"
    r"the teacher.s original scheme of work was not read|the answer sheet follows)",
    re.I,
)
REF_RE = re.compile(r"\b(Q\d+[a-c]?(?: [ivx]+)?|\d[a-c] [ivx]+|[IRSW]\d+[a-z]?|L\d+(?:[ -]to[ -]L?\d+)?)\b")


def set_dirs():
    """Latest set per unit: science v2, Maths v3. Superseded drafts are skipped."""
    out = []
    for d in sorted(PP.iterdir()):
        if not d.is_dir():
            continue
        n = d.name
        if (n.startswith(("Biology_", "Chemistry_", "Physics_")) and n.endswith("_v2")) or (
            n.startswith("Mathematics_") and n.endswith("_v3")
        ):
            out.append(d)
    return out


def block_items(path):
    """Yield ('P', text) and ('T', [cells]) in document order."""
    d = docx.Document(str(path))
    for ch in d.element.body.iterchildren():
        if ch.tag == qn("w:p"):
            t = "".join(x.text or "" for x in ch.iter(qn("w:t"))).strip()
            if t:
                yield "P", t
        elif ch.tag == qn("w:tbl"):
            tbl = docx.table.Table(ch, d)
            for r in tbl.rows:
                cells = []
                for c in r.cells:
                    if not cells or c.text != cells[-1]:
                        cells.append(c.text.strip())
                yield "T", cells


def parse_log(d):
    log = next(d.glob("*BuildLog*.docx"))
    items = list(block_items(log))
    head = " ".join(t for k, t in items[:6] if k == "P")
    m = MOD_RE.search(head)
    module = m.group(1) if m else ""
    uid = re.search(r"ARES-U-[A-Z0-9]{8}", head)
    title = next((t for k, t in items if k == "P" and t.startswith("Build Log:")), "")
    unit = re.sub(r"^Build Log:\s*", "", title)
    unit = re.sub(r"\s+Pre/Post Assessment.*$", "", unit)
    subject = d.name.split("_")[0]
    sections = []  # (num, title, [paragraphs])
    cur = None
    for k, t in items:
        if k == "P":
            hm = HEAD_RE.match(t)
            if hm and len(t) < 120 and not BULLET_RE.match(t):
                cur = [int(hm.group(1)), hm.group(2), []]
                sections.append(cur)
                continue
            if cur is not None:
                cur[2].append(t)
    return {
        "dir": d.name,
        "log": log.name,
        "module": module,
        "unitId": uid.group(0) if uid else "",
        "unit": unit,
        "subject": subject,
        "sections": sections,
    }


def clean(t):
    return re.sub(r"\s+", " ", BULLET_RE.sub("", t)).strip()


def refs(text):
    seen = []
    for m in REF_RE.finditer(text[:260]):
        r = m.group(1)
        if r not in seen:
            seen.append(r)
    return ", ".join(seen[:5])


def norm(t):
    return re.sub(r"[^a-z]+", " ", t.lower()).strip()


# Pilot proposals that no longer fit the current (v2) set.
PILOT_STALE = {
    "PILOT-B7": "v1 had no Lesson 6 question; v2 has one temperature line (4a iii)",
}


def pilot_rows():
    """The 24 numbered items A1..D6 of the pilot teacher-questions document."""
    part_module = {"B": "bio_2_3", "C": "phys_1_5", "D": "chem_1_2"}
    part_meta = {
        "bio_2_3": ("Biology", "Plant Gaseous Exchange and Respiration"),
        "phys_1_5": ("Physics", "Moments and Equilibrium"),
        "chem_1_2": ("Chemistry", "The Atom"),
    }
    out = []
    for k, cells in block_items(PILOT_DOC):
        if k != "T" or len(cells) < 3 or not re.fullmatch(r"[A-D]\d", cells[0]):
            continue
        code = cells[0]
        if code[0] == "A":
            mod, subj, unit, who = "ALL", "All", "All three pilot units", "All leads (Biology, Chemistry, Physics)"
        else:
            mod = part_module[code[0]]
            subj, unit = part_meta[mod]
            who = OWNER[subj]
        out.append({
            "id": f"PILOT-{code}", "module": mod, "subject": subj, "unit": unit, "unitId": "",
            "set": "", "source": f"Pilot Teacher Questions docx, item {code} (draft v1, 2026-12-05)",
            "kind": "PILOT-DOC", "refs": "", "whoAnswers": who,
            "question": clean(cells[1]), "ourProposal": clean(cells[2]),
        })
    return out


def main(argv):
    rows = []
    stats = Counter()
    sets = [parse_log(d) for d in set_dirs()]
    for s in sets:
        seen = set()
        for num, title, paras in s["sections"]:
            tl = title.lower()
            if tl.startswith("for the teacher to judge"):
                kind = "JUDGE"
            elif tl.startswith("unit problems found"):
                kind = "UNIT-PROBLEM"
            elif tl.startswith("assumptions and cautious choices"):
                kind = "ASSUMPTION"
            else:
                continue
            for p in paras:
                text = clean(p)
                if len(text) < 25:
                    continue
                key = norm(text)
                if key in seen:
                    stats["dup-in-set"] += 1
                    continue
                seen.add(key)
                if kind != "JUDGE":
                    if NOISE_RE.match(text) or not CUE_RE.search(text):
                        stats[f"{kind}-not-a-question"] += 1
                        continue
                    kind_out = "CHECK"
                else:
                    kind_out = "JUDGE"
                rows.append({
                    "module": s["module"], "subject": s["subject"], "unit": s["unit"],
                    "unitId": s["unitId"], "set": s["dir"],
                    "source": f"Build Log section {num} ({title.split(' (')[0]})",
                    "kind": kind_out, "refs": refs(text), "whoAnswers": OWNER[s["subject"]],
                    "question": text, "ourProposal": "",
                })
                stats[f"{kind}->{kind_out}"] += 1

    # Collapse wording that repeats in 4 or more sets into one global row each.
    def gkey(r):
        if r["question"].lower().startswith("time check") or "timing has not been tested" in r["question"].lower():
            return "TIME"
        return norm(r["question"])[:70]
    groups = defaultdict(list)
    for r in rows:
        groups[gkey(r)].append(r)
    keep, globals_ = [], []
    for key, rs in groups.items():
        if len({r["module"] for r in rs}) >= 4:
            first = rs[0]
            mods = sorted({r["module"] for r in rs})
            subs = {r["subject"] for r in rs}
            gsub = next(iter(subs)) if len(subs) == 1 else "All"
            gwho = OWNER[gsub] if gsub != "All" else "All leads (Biology, Chemistry, Physics, Maths)"
            globals_.append({
                "module": "ALL", "subject": gsub, "unit": f"{len(mods)} {gsub} sets",
                "unitId": "", "set": "", "source": "Build Logs (same wording in each): " + ", ".join(mods),
                "kind": "GLOBAL", "refs": "", "whoAnswers": gwho,
                "question": first["question"], "ourProposal": "",
            })
            stats["collapsed-rows"] += len(rs)
        else:
            keep.extend(rs)
    rows = keep

    # Pilot docx items: the v2 Build Log wording is current, so a matching log row
    # keeps its text and takes the pilot item's proposal; unmatched items stay as rows.
    pil = pilot_rows()
    merged, leftovers = [], []
    for pr in pil:
        best, br = None, 0.0
        for r in rows + globals_:
            if r["module"] == pr["module"] and r["kind"] in ("JUDGE", "GLOBAL"):
                ratio = SequenceMatcher(None, norm(r["question"]), norm(pr["question"])).ratio()
                if ratio > br:
                    best, br = r, ratio
        if best is not None and br >= 0.5 and not best.get("pilotId"):
            best["pilotId"] = pr["id"]
            best["ourProposal"] = pr["ourProposal"]
            if pr["id"] in PILOT_STALE:
                best["ourProposal"] = ""
                best["source"] += f" [pilot proposal dropped: {PILOT_STALE[pr['id']]}]"
            best["source"] += f"; also asked as {pr['id']} in the pilot docx (no answer on file)"
            merged.append((pr["id"], round(br, 2), pr["question"][:90], best["question"][:90]))
        else:
            leftovers.append(pr)
    stats["pilot-merged-into-log-row"] = len(merged)
    stats["pilot-kept-as-own-row"] = len(leftovers)
    dropped = merged
    pil = leftovers

    # Order and ids.
    mod_order = {"bio": 0, "chem": 1, "phys": 2, "math": 3}
    def mkey(m):
        if m == "ALL":
            return (-1, 0, 0)
        a, b, c = m.split("_")
        return (mod_order[a], int(b), int(c))
    kind_order = {"GLOBAL": 0, "PILOT-DOC": 1, "JUDGE": 2, "CHECK": 3}
    allrows = globals_ + pil + rows
    allrows.sort(key=lambda r: (mkey(r["module"]), kind_order[r["kind"]]))
    counter = Counter()
    for r in allrows:
        if "id" not in r:
            pref = {"GLOBAL": "G", "JUDGE": "J", "CHECK": "C"}[r["kind"]]
            counter[(r["module"], pref)] += 1
            r["id"] = f"{r['module']}-{pref}{counter[(r['module'], pref)]:02d}" if r["module"] != "ALL" else f"ALL-G{counter[(r['module'], pref)]:02d}"
        r["status"] = "OPEN" if r["kind"] != "PILOT-DOC" else "OPEN (asked in pilot docx; no answer on file)"
        r["note"] = ""
        if r["subject"] == "Mathematics" and "essential" in r["question"].lower():
            if "core" in r["question"].lower() and not re.search(r"essential scope|essmath_|essential (?:plan|unit|lesson)", r["question"], re.I):
                r["note"] = "Mentions the Essential paper; only the Core part applies while the pilot is Core only."
            else:
                r["status"] = "HOLD (Essential only; Maths pilot is Core only, Mark 2026-12-10)"
                stats["held-essential-only"] += 1
        r["answer"] = r["answeredBy"] = r["answeredOn"] = ""
    return sets, allrows, stats, dropped


def write_md(sets, rows, stats):
    kinds = Counter(r["kind"] for r in rows)
    held = sum(1 for r in rows if r["status"].startswith("HOLD"))
    per = defaultdict(Counter)
    for r in rows:
        per[(r["module"], r["unit"])][r["kind"]] += 1
    with_rows = {r["module"] for r in rows}
    no_rows = [s["module"] for s in sets if s["module"] not in with_rows]
    subj = Counter(r["subject"] for r in rows)
    L = []
    L.append(f"# Pre/post teacher-question register (P1, {DATE})")
    L.append("")
    L.append("**Status:** built by script, **read by P1 only as a sample, not line by line**. Nothing has been sent. "
             "P1 does not contact leads; P0 sends, after reading. Wording is the Build Log's own, so it contains internal "
             "terms (v2, Section 4, codes such as M5) that P0 should rephrase for teachers.")
    L.append("")
    L.append(f"**{len(rows)} rows** from {len(sets)} sets (latest version per unit: science v2, Maths v3). "
             f"Owner per row is in `whoAnswers` (same owners as the CFU register).")
    L.append("")
    L.append("| Kind | Rows | Meaning |")
    L.append("|---|---|---|")
    L.append(f"| JUDGE | {kinds['JUDGE']} | A line under the Build Log's own \"For the teacher to judge\" section. A real question. |")
    L.append(f"| CHECK | {kinds['CHECK']} | A line from Build Log Section 4 (unit problems) or 5 (assumptions) that carries an explicit ask (confirm, whether, should, a question mark, etc.). Some are statements; read before sending. |")
    L.append(f"| GLOBAL | {kinds['GLOBAL']} | Same wording in 4 or more sets, collapsed to one row (the `source` column lists the sets). |")
    L.append(f"| PILOT-DOC | {kinds['PILOT-DOC']} | Items of `PrePost_Pilot_Teacher_Questions.docx` (A1 to D6) that no Build Log row restates. {stats['pilot-merged-into-log-row']} others were merged into the matching, current Build Log row (their proposal is in `ourProposal`). |")
    L.append("")
    L.append(f"By subject: " + ", ".join(f"{k} {v}" for k, v in sorted(subj.items())) + f". **{held} rows are on HOLD** (Maths Essential-only; the Maths pilot is Core only, Mark 2026-12-10). Do not send them unless Mark says the Essential paper is back.")
    L.append("")
    L.append("## Not in the register, and why")
    L.append(f"- **{stats['UNIT-PROBLEM-not-a-question'] + stats['ASSUMPTION-not-a-question']} lines** of Build Log Sections 4 and 5 are statements with no ask ("
             f"{stats['UNIT-PROBLEM-not-a-question']} unit problems, {stats['ASSUMPTION-not-a-question']} assumptions: layout, Kenyan places, codes, point totals). They stay in the Build Logs. The unit-problem lines are mostly lesson-plan defects for the lesson owners, not teacher questions.")
    L.append("- **The design question** (parts hinting at later parts, the STATUS row's third source) was **decided by Mark on 2026-12-06** ('keep the design') and removed from the covering note. Not a row.")
    L.append("- **The covering note** (2026-12-05) has no pre/post teacher question; its section 5 says no set has been teacher-reviewed.")
    L.append("- **Superseded sets:** the v1 sets and the Maths Indices v2 draft (replaced by v3).")
    L.append("- **Build Log sections 6 (invented numbers) and 7 (self-check)** are not read as questions. Section 10 and 'Guide issues' are for P1, not teachers.")
    L.append("")
    L.append("## Rows per unit")
    L.append("| Module | Unit | JUDGE | CHECK | PILOT-DOC |")
    L.append("|---|---|---|---|---|")
    for (m, u), c in sorted(per.items(), key=lambda kv: kv[0]):
        if m == "ALL":
            continue
        L.append(f"| {m} | {u} | {c['JUDGE']} | {c['CHECK']} | {c['PILOT-DOC']} |")
    if no_rows:
        L.append("")
        L.append("Units with no row: " + ", ".join(no_rows))
    L.append("")
    L.append("## Columns")
    L.append("`id` (module-J/C/G number, in Build Log order; rebuilding from changed logs can renumber), `module`, `subject`, `unit`, `unitId` (permanent), `kind`, `source`, `refs` (question numbers found in the text), `whoAnswers`, `question`, `ourProposal` (only where the pilot docx had one), `note`, `status`, then blank `answer`, `answeredBy`, `answeredOn` for whoever records the reply.")
    L.append("")
    L.append("Rebuild: `venv/bin/python3 scripts/build_prepost_question_register.py --write` (read-only on the Build Logs; overwrites this file and the CSV).")
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")


COLS = ["id", "module", "subject", "unit", "unitId", "kind", "source", "refs", "whoAnswers",
        "question", "ourProposal", "note", "status", "answer", "answeredBy", "answeredOn"]


if __name__ == "__main__":
    sets, rows, stats, dropped = main(sys.argv[1:])
    print(len(sets), "sets;", len(rows), "rows;", dict(stats))
    print(Counter(r["kind"] for r in rows))
    print("pilot merged:", len(dropped))
    if "--write" in sys.argv:
        with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        print("wrote", OUT_CSV)
        write_md(sets, rows, stats)
        print("wrote", OUT_MD)
