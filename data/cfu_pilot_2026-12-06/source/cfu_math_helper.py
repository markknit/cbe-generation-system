import sys; sys.path.insert(0, '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source')
import json
from cfu_common_v2 import C
def codes_for(module):
    return json.load(open('/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source/prepost_v3_%s_codes.json' % module))['codes']
def make_K(module):
    CODES = codes_for(module)
    def K(n, tag, when, nxt, code, q, right, wrongs, reteach, pre, teacher='', big=None):
        """right=(option, note); wrongs=[(option, code, what the learner thinks)] x3; the unit's code table gives codeText."""
        ct = CODES[code].rstrip('.')
        ct = ct[0].lower() + ct[1:]
        w = [(o, k, t + '.', '"%s" (%s).' % (t.replace('thinks ', '').strip(), k)) for o, k, t in wrongs]
        return C(n, tag, when, nxt, big or right[1], code, ct, q, right, w, right[1].split(':')[0].rstrip('.') if False else right[1], reteach, pre, teacher)
    return K
