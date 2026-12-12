"""Damm check digit for four-digit PRE/POST assessment IDs.

Copied verbatim (table and logic) from P3's reference implementation:
markknit/ares_audit, branch p3/prepost-design-v2, commit 654466da, scripts/prepost_assessment_id.py
(spec docs/PREPOST_ANSWER_SHEET_SPEC.md, "Assessment ID check digit"). Example: 042 -> 0427.
"""

from re import fullmatch

# Rows are the current state and columns are the next digit.
# Use this exact table for issuer and intake interoperability.
DAMM_TABLE = (
    (0, 3, 1, 7, 5, 9, 8, 6, 4, 2),
    (7, 0, 9, 2, 1, 5, 4, 8, 6, 3),
    (4, 2, 0, 6, 8, 7, 1, 3, 5, 9),
    (1, 7, 5, 0, 9, 8, 3, 4, 2, 6),
    (6, 1, 2, 3, 0, 4, 5, 9, 7, 8),
    (3, 6, 7, 4, 2, 0, 9, 5, 8, 1),
    (5, 8, 6, 9, 7, 2, 0, 1, 3, 4),
    (8, 9, 4, 5, 3, 6, 2, 0, 1, 7),
    (9, 4, 3, 8, 6, 1, 7, 2, 0, 5),
    (2, 5, 8, 1, 4, 3, 6, 7, 9, 0),
)


def _damm_state(digits: str) -> int:
    state = 0
    for digit in digits:
        state = DAMM_TABLE[state][int(digit)]
    return state


def make_assessment_id(sequence: str) -> str:
    """Append a Damm check digit to a three-character ASCII digit string."""
    if not isinstance(sequence, str) or not fullmatch(r"[0-9]{3}", sequence):
        raise ValueError("Assessment sequence must contain exactly three ASCII digits")
    return sequence + str(_damm_state(sequence))


def is_valid_assessment_id(code: str) -> bool:
    """Check the four-digit format and checksum. Roster checks happen separately."""
    if not isinstance(code, str) or not fullmatch(r"[0-9]{4}", code):
        return False
    return _damm_state(code) == 0


if __name__ == "__main__":   # self-test: documented example, one valid ID, one single-digit error
    assert make_assessment_id("042") == "0427"
    assert is_valid_assessment_id("0427")
    assert not is_valid_assessment_id("0424")
    print("ok: 042 -> 0427 valid; 0424 (single-digit error) rejected")
