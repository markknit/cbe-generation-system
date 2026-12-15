#!/usr/bin/env python3
"""Build Biology_Plant_Transport_v2 from v1 by in-place text edits (method of prepost_v2_phys_2_1.py; helpers in prepost_v2_common.py).
One line swapped: Lesson 2 (the need for a transport system) had no coded line; the line that carried the 11th M3 option is replaced.
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_bio_2_2.py   (from repo root; venv for python-docx)"""
import sys; sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from prepost_v2_common import *
EDITS = {"QuestionBooklet": [
  ("ii.  The phloem carries the red dye down from the leaves to the roots.",
   "ii.  A plant uses the water where it enters at the roots, so it needs no tubes to carry water to the leaves."),
  # BIO-N-14 (r2, Mark 2026-12-14): the stem-only line now also asks about the root (compared in Lesson 4). Same line, same key (T), same code (M4).
  ("iv.  In a bean stem the vascular bundles lie in a ring, but in a maize stem they are scattered.",
   "iv.  In a bean stem the vascular bundles lie in a ring, but in a maize stem they are scattered; in a bean root the xylem forms a star in the centre."),
], "TeacherGuide": [
  ("DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW"),
]}
def extra_guide(d):
    edit_key(d, "3a", 2, "i: M3   ii: M3   iii: M4   iv: M4", "i: M3   ii: M4   iii: M4   iv: M4")
    edit_row(d, "Question", "3  Red Dye", 1, "a) relate structures of the plant transport system to their functions (need for a transport system, line 3a ii; where xylem and phloem are found); b) illustrate the arrangement of vascular tissues in monocotyledonous and dicotyledonous plants")
    edit_row(d, "Question", "3  Red Dye", 2, "L2, L3, L4, L5, L6")
    sub(d, "and that vascular bundles form a ring in a bean stem but are scattered in a maize stem.",
        "and that vascular bundles form a ring in a bean stem but are scattered in a maize stem, while in a bean root the xylem forms a central star (line 3a iv; the monocot and dicot roots are compared in Lesson 4).")
    sub(d, "Whether learners can say which tissue carries water (the dye result), that the phloem does not carry the dye, that xylem and phloem are found in root, stem and leaf,",
        "Whether learners can say which tissue carries water (the dye result), that the phloem does not carry the dye, that a plant needs tubes because water enters at the roots but is needed in the leaves (line 3a ii, Lesson 2), that xylem and phloem are found in root, stem and leaf,")
    sub(d, "picture the stem as one solid block through which liquids spread (M4), or think vascular tissue is found only in the stem (M4).",
        "picture the stem as one solid block through which liquids spread (M4), think a plant needs no tubes because it uses water where it enters (M4), or think vascular tissue is found only in the stem (M4).")
    sub(d, "Lesson 5 (stem sections of bean and maize; the celery is set up) and Lesson 6 (the dye result), with Lesson 3 (the whole-plant diagram).",
        "Lesson 5 (stem sections of bean and maize; the celery is set up) and Lesson 6 (the dye result), with Lesson 3 (the whole-plant diagram) and Lesson 2 (where water enters and where it is needed).")
    edit_row(d, "Code", "M4", 1, "A stem has no special tubes (liquids spread through every cell), a plant needs no transport system because it uses water where it enters, vascular tissue is only in the stem, or the bundles are arranged the same way in every plant.", head1="What")
    edit_row(d, "Code", "M4", 2, "Why a plant needs a transport system: water enters at the roots and is needed in the leaves (L2); xylem and phloem in root, stem and leaf (L3, L4, L6); ring of bundles in a bean stem, scattered bundles in a maize stem (L5); a central star of xylem in a bean root, a ring of xylem and phloem round a pith in a maize root (L4).", head1="What")
    edit_row(d, "Code", "M4", 1, "No special tubes, no transport system needed, or same bundle arrangement everywhere", head1="Short")
    sub(d, "and Lesson 2 (where water enters and where it is needed).", "and Lesson 2 (where water enters and where it is needed); for the root part of 3a iv, Lesson 4 (the bean and maize root diagrams).")
def extra_log(d):
    sub(d, "Build Log: Plant Transport Pre/Post Assessment (v1)", "Build Log: Plant Transport Pre/Post Assessment (v2)")
    sub(d, "Nine misconception codes (M1 to M9) plus SF.",
        "Nine misconception codes (M1 to M9) plus SF. v2 code change (no code added or renumbered, so v1 and v2 tallies stay comparable): M4 widened to include 'a plant needs no transport system because it uses water where it enters' (L2). M3 drops from 11 options to 10.")
    add_para_after(d, "Six questions:",
        "v2 changes (one line swapped; the count stays 31 lines and 34 points): 3a ii (was: the phloem carries the red dye down from the leaves to the roots, False, M3) is now 'a plant uses the water where it enters at the roots, so it needs no tubes to carry water to the leaves' (False; a wrong answer is M4; Lesson 2). The key for 3a is still i T, ii F, iii F, iv T; the codes are now i: M3, ii: M4, iii: M4, iv: M4. The old line repeated what 3b B and 3c A already test (M3), so M3 loses one of its eleven options and the dye-down idea stays in 3b B and 3c A. Lesson coverage in v2 (by lessonId): L1 ARES-L-JHPXG7FB Q1; L2 ARES-L-QJVP5FDX line 3a ii (new); L3 ARES-L-13Y1XT2J Q3, Q5; L4 ARES-L-HHV4PK3G Q2; L5 ARES-L-35SMBCZQ Q3 (3a iv); L6 ARES-L-MHM7DETV Q3, Q4; L7 ARES-L-FA7SQAQ1 Q6; L8 ARES-L-A9SSX6S3 Q4, Q6; L9 ARES-L-2Z1EPENJ Q5; L10 ARES-L-E9E9CRQ0 is the capstone (SF, Q1). Every lesson now has at least one coded line.")
    add_para_after(d, "v2 changes (one line swapped",
        "v2 edit of 14 December 2026 (BIO-N-14, teachers and Mark): line 3a iv now also says that in a bean root the xylem forms a star in the centre, because KICD asks for monocot and dicot roots as well as stems and Lesson 4 now compares them. No line or point was added; the key (T) and the code (M4) are unchanged. Lesson 4 (ARES-L-HHV4PK3G) is now also tested by 3a iv.")
    edit_row(d, "KICD item", "Content: transport system", 3, "Yes: Q2, Q3 (including the need for a transport system, line 3a ii, v2), Q4", "Yes: Q2, Q3, Q4")
    add_para_after(d, "•  Time check:",
        "•  v2: Line 3a ii (a plant needs no tubes because it uses the water where it enters) is new and tests Lesson 2 in words only; the resource-mapping activity of Lesson 2 is practical. Is the idea central enough to keep, given that it replaces a line on the xylem and phloem jobs that Q3b and Q3c still test?")
build("Biology_Plant_Transport_v1", "Biology_Plant_Transport_v2", EDITS, {"TeacherGuide": extra_guide, "BuildLog": extra_log})
