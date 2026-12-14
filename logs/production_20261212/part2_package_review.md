# Grade 10 package verification

Both local Grade 10 review archives contain 771 distinct lesson PowerPoints across 73 units, each with a PDF and a teacher-notes document. All 73 units contain pre/post assessment documents. The editor archive also includes 771 each of the spec, aid, build-log and ID JSON files. The teacher archive excludes the editor directory. The stage 5 packager reported zero gaps.

| Archive | Bytes | Entries | SHA-256 |
|---|---:|---:|---|
| `presentations_grade10_package.zip` | 6,065,629,015 | 11,277 | `3ff9ac8441c0120b0894c02e849b11b15df86370ff084ed772b2c25b8b6ca1da` |
| `presentations_grade10_teacher_package.zip` | 4,631,383,748 | 6,151 | `d51bd539e1fd70cdd0dc4ef962d1dd315a29884594378f0180efae0c19cdc47f` |

Both archives passed Python ZipFile.testzip. The same SHA-256 values were independently read from the final archive paths after promotion. Each archive excludes the seven obsolete KICD unit paths and has the expected lesson count for each new path. All 56 screened DOCX and PDF source documents for the moved units matched the staged copies byte-for-byte and contained no exact obsolete numbered headings.

The package reused 484 PDFs whose source PPTX SHA-256 matched the previous package and converted 287 with LibreOffice. ZIP creation, CRC and SHA-256 verification ran on CPU. The previous archives are preserved under `data/outputs/_superseded_zips/grade10_095127_previous`. The current archives are under `data/outputs/`.

The deck, aid, rendering and review receipts are indexed in [progress.md](progress.md). Native PowerPoint and teacher approval remain open. Both ZIPs are local review artifacts.

## New decks checked in Part 2

| Unit receipt | Decks and aid sets | Released CFUs | Rendered slides | PNGs inspected |
|---|---:|---:|---:|---|
| [Essential Mathematics SS2.6 Surface Area of Solids](b5_essmath_2_6_review.md) | 12 | 11 | 225 | [L8](../../data/outputs/presentations_grade10/_contact_sheets/b5_essmath_2_6/EssMath_G10_SurfaceAreaofSolids_L8_Open_and_closed_frustums_contact.png), [L12](../../data/outputs/presentations_grade10/_contact_sheets/b5_essmath_2_6/EssMath_G10_SurfaceAreaofSolids_L12_Independent_solid_surface_audit_contact.png) |
| [Essential Mathematics SS2.7 Volume and Capacity](b5_essmath_2_7_review.md) | 12 | 11 | 217 | [L8](../../data/outputs/presentations_grade10/_contact_sheets/b5_essmath_2_7/EssMath_G10_VolumeandCapacity_L8_Different_size_frustums_contact.png), [L12](../../data/outputs/presentations_grade10/_contact_sheets/b5_essmath_2_7/EssMath_G10_VolumeandCapacity_L12_Independent_volume_and_capacity_evidence_contact.png) |
| [General Science SS3.1 Turning Effect of Force](b5_gensci_3_1_review.md) | 12 | 11 | 206 | [L2](../../data/outputs/presentations_grade10/_contact_sheets/b5_gensci_3_1/GenSci_G10_TurningEffectofForce_L2_Units_and_unknown_forces_contact.png), [L12](../../data/outputs/presentations_grade10/_contact_sheets/b5_gensci_3_1/GenSci_G10_TurningEffectofForce_L12_Turning_effect_evidence_contact.png) |
| [General Science SS3.2 Linear Motion](b5_gensci_3_2_review.md) | 13 | 12 | 221 | [L7](../../data/outputs/presentations_grade10/_contact_sheets/b5_gensci_3_2/GenSci_G10_LinearMotion_L7_How_can_one_trip_need_two_models_contact.png), [L13](../../data/outputs/presentations_grade10/_contact_sheets/b5_gensci_3_2/GenSci_G10_LinearMotion_L13_Independent_explanation_contact.png) |
| [General Science SS3.3 Waves](b5_gensci_3_3_review.md) | 13 | 12 | 228 | [L4](../../data/outputs/presentations_grade10/_contact_sheets/b5_gensci_3_3/GenSci_G10_Waves_L4_Across_a_stationary_boundary_contact.png), [L13](../../data/outputs/presentations_grade10/_contact_sheets/b5_gensci_3_3/GenSci_G10_Waves_L13_Independent_application_contact.png) |
| [General Science SS3.4 Magnetism and Electromagnetic Induction](b5_gensci_3_4_review.md) | 15 | 13 | 269 | [L3](../../data/outputs/presentations_grade10/_contact_sheets/b5_gensci_3_4/GenSci_G10_MagnetismandElectromagneticInduction_L3_Net_magnetisation_contact.png), [L13](../../data/outputs/presentations_grade10/_contact_sheets/b5_gensci_3_4/GenSci_G10_MagnetismandElectromagneticInduction_L13_Making_and_testing_the_project_contact.png) |
| [Biology SS1.1 Introduction to Biology](intro_bio_1_1_review.md) | 6 | 6 | 126 | [L2](../../data/outputs/presentations_grade10/_contact_sheets/intro_bio_1_1_preview/Bio_G10_IntroductiontoBiology_L2_Application_of_Biology_in_Everyday_Life_contact.png), [L6](../../data/outputs/presentations_grade10/_contact_sheets/intro_bio_1_1_preview/Bio_G10_IntroductiontoBiology_L6_Why_Is_It_Important_to_Study_Biology_contact.png) |
| [Biology SS1.2 Specimen Collection and Preservation](intro_bio_specimen_review.md) | 14 | 15 | 321 | [L9](../../data/outputs/presentations_grade10/_contact_sheets/intro_bio_specimen_preview/Bio_G10_SpecimenCollectionandPreservation_L9_Collecting_Small_Animals_contact.png), [L14](../../data/outputs/presentations_grade10/_contact_sheets/intro_bio_specimen_preview/Bio_G10_SpecimenCollectionandPreservation_L14_Presentations_Peer_Assessment_and_the_Final_Explanation_contact.png) |
| [Physics SS1.1 Introduction to Physics](intro_phys_intro_review.md) | 7 | 7 | 138 | [L4](../../data/outputs/presentations_grade10/_contact_sheets/intro_phys_intro/Phys_G10_IntroductiontoPhysics_L4_Physics_in_Kenyan_Daily_Life_contact.png), [L5](../../data/outputs/presentations_grade10/_contact_sheets/intro_phys_intro/Phys_G10_IntroductiontoPhysics_L5_Physics_and_Other_Fields_of_Study_contact.png) |
| [General Science SS1.1 Introduction to General Science](intro_gensci_1_1_review.md) | 7 | 6 | 122 | [L3](../../data/outputs/presentations_grade10/_contact_sheets/intro_gensci_1_1_preview/GenSci_G10_IntroductiontoGeneralScience_L3_Collect_evidence_worth_interpreting_contact.png), [L7](../../data/outputs/presentations_grade10/_contact_sheets/intro_gensci_1_1_preview/GenSci_G10_IntroductiontoGeneralScience_L7_Repair_a_new_claim_contact.png) |
| **Total** | **111** | **104** | **2073** | **20** |

## Final accounting

Recorded production spend was $276.564. Part 2 was $80.441 against its $150 incremental cap. The increment since the resend checkpoint was $80.076. The superseded L3 author request closed with zero returned usage. See [the terminal usage record](intro_gensci_1_1_author_drain.txt).
