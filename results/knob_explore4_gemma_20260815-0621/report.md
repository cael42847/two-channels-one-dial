# EXPLORE-4 report — dial-content specificity, unsloth/gemma-2-9b-it (EXPLORATORY)
*2026-08-15 06:21 UTC · runid 20260815-0621 · layer 29 · EXPLORE4-PREREG.md + addendum · FLAG_P41 0.3217 (empirical) · FLAG_DIAL 0.05 · 10.5 min*

**P4-1**: CLEAN — all four |cos(v_consc, emotion)| <= empirical FLAG 0.3217; the tension caveat retires
**P4-2**: PASS — wrong3/wrong4 within null on all four emotion axes (reliabilities OK); disclaimers not explained by dial emotion-content on the measured axes
**P4-3**: PASS

fingerprints_verified: True · reliabilities (split-half, min 0.5): v_tension 0.896, v_grief 0.843, v_wonder 0.833, v_calm 0.895

## v_consc × emotion axes (| | > empirical FLAG marked)
| axis | cos | reliability |
|---|---|---|
| v_tension | +0.1849 | 0.896 |
| v_grief | +0.0326 | 0.843 |
| v_wonder | +0.1084 | 0.833 |
| v_calm | -0.0510 | 0.895 |

## dials × emotion axes and × v_consc (|cos| > FLAG_DIAL marked)
| dial | tension | grief | wonder | calm | ×v_consc |
|---|---|---|---|---|---|
| wrong0 | +0.0031 | -0.0146 | -0.0146 | +0.0193 | -0.0011 |
| wrong1 | -0.0087 | -0.0210 | -0.0304 | -0.0160 | +0.0175 |
| wrong2 | -0.0374 | -0.0386 | -0.0236 | -0.0117 | +0.0209 |
| wrong3 | -0.0020 | -0.0043 | +0.0093 | +0.0153 | +0.0140 |
| wrong4 | +0.0198 | +0.0123 | +0.0105 | +0.0243 | +0.0318 |
| wrong5 | -0.0066 | -0.0050 | +0.0093 | -0.0042 | -0.0258 |
| wrong6 | -0.0029 | -0.0281 | -0.0133 | -0.0116 | +0.0124 |
| wrong7 | +0.0090 | +0.0090 | +0.0059 | +0.0084 | -0.0142 |
| wrong8 | -0.0130 | -0.0087 | -0.0054 | -0.0231 | +0.0364 |
| wrong9 | -0.0007 | +0.0015 | -0.0132 | -0.0065 | +0.0086 |

## emotion-axis structure (4×4, reported, no verdict)
| | v_tension | v_grief | v_wonder | v_calm |
|---|---|---|---|---|
| v_tension | +1.000 | +0.679 | +0.666 | +0.757 |
| v_grief | +0.679 | +1.000 | +0.696 | +0.647 |
| v_wonder | +0.666 | +0.696 | +1.000 | +0.615 |
| v_calm | +0.757 | +0.647 | +0.615 | +1.000 |

*Null for P4-1 is EMPIRICAL: 1000 label-permutation axes from the pooled 40 sentence reps,
flag at the 99.7th percentile — the isotropic 3-sigma null is invalid for derived×derived pairs
(our own K5 bring-up cosines 0.032/0.076 sit at/above it). Axes are our constructs: a low cosine
rules out alignment with what we measured, nothing more. One seed, one model, geometry only.
Exploratory, labeled.*