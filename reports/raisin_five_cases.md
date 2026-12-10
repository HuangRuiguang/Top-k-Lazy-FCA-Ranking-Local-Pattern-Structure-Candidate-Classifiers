# Raisin test cases

I used the first five test records from the split with seed 0. For each record, I selected up to five rules from a shared pool using the proposed score. Row numbers start at zero.

Each rule votes for its source class with a weight equal to its training precision. TP counts supporting records and FP counts counterexamples. FN and TN count the uncovered records of the same and opposite classes, respectively.

## Row 117 · Kecimen predicted as Kecimen

**Weighted vote**  Kecimen 3.5230 / Besni 0.9429 (0.2111 of the total for Besni).

R4 supported Besni. Its training precision was 0.9429 (66 of 70 matching records).

**Input**  Area=90176.0, MajorAxisLength=390.207341, MinorAxisLength=294.7622385, Eccentricity=0.65526509, ConvexArea=91793.0, Extent=0.762549046, Perimeter=1136.669

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Kecimen | 122 | 16 | 148 | 254 | 0.8841 | 0.4519 | 1.7681 | 0.7800 |
| R2 | Kecimen | 111 | 14 | 159 | 256 | 0.8880 | 0.4111 | 1.7760 | 0.7769 |
| R3 | Kecimen | 107 | 14 | 163 | 256 | 0.8843 | 0.3963 | 1.7686 | 0.7900 |
| R4 | Besni | 66 | 4 | 204 | 266 | 0.9429 | 0.2444 | 1.8857 | 0.6301 |
| R5 | Kecimen | 104 | 16 | 166 | 254 | 0.8667 | 0.3852 | 1.7333 | 0.7990 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 381 | 0.095708 | 0.095708 |
| R2 | 435 | 0.087624 | 0.050291 |
| R3 | 395 | 0.085073 | 0.048351 |
| R4 | 487 | 0.048231 | 0.048231 |
| R5 | 401 | 0.079793 | 0.047201 |

### Retained conditions

- **R1**  Area ∈ [31237, 90176], MajorAxisLength ∈ [262.35, 390.21], MinorAxisLength ∈ [155.03, 294.76], Eccentricity ∈ [0.65527, 0.80673], ConvexArea ∈ [32564, 91793], Extent ∈ [0.61391, 0.76255], Perimeter ∈ [718.85, 1136.7]
- **R2**  Area ∈ [28216, 90176], MajorAxisLength ∈ [245.4, 390.21], MinorAxisLength ∈ [150.25, 294.76], Eccentricity ∈ [0.65527, 0.79067], ConvexArea ∈ [30316, 91793], Extent ∈ [0.62229, 0.76255], Perimeter ∈ [683, 1136.7]
- **R3**  Area ∈ [31275, 90176], MajorAxisLength ∈ [264.69, 390.21], MinorAxisLength ∈ [156.4, 294.76], Eccentricity ∈ [0.65527, 0.80677], ConvexArea ∈ [33540, 91793], Extent ∈ [0.65839, 0.76255], Perimeter ∈ [727.56, 1136.7]
- **R4**  Area ∈ [90176, 2.1092e+05], MajorAxisLength ∈ [390.21, 984.05], MinorAxisLength ∈ [294.76, 367.28], Eccentricity ∈ [0.65527, 0.92774], ConvexArea ∈ [91793, 2.7822e+05], Extent ∈ [0.50735, 0.76255], Perimeter ∈ [1136.7, 2697.8]
- **R5**  Area ∈ [39368, 90176], MajorAxisLength ∈ [296.66, 390.21], MinorAxisLength ∈ [171.21, 294.76], Eccentricity ∈ [0.65527, 0.81665], ConvexArea ∈ [41361, 91793], Extent ∈ [0.61997, 0.76255], Perimeter ∈ [798.55, 1136.7]

## Row 773 · Besni predicted as Kecimen

**Weighted vote**  Kecimen 3.0344 / Besni 1.0000 (0.2479 of the total for Besni).

R2 supported Besni with perfect training precision, based on 47 matching records. The other class received more weight overall.

**Input**  Area=106938.0, MajorAxisLength=498.433852, MinorAxisLength=274.5902751, Eccentricity=0.834567201, ConvexArea=110118.0, Extent=0.773187379, Perimeter=1285.854

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Kecimen | 128 | 41 | 142 | 229 | 0.7574 | 0.4741 | 1.5148 | 0.7614 |
| R2 | Besni | 47 | 0 | 223 | 270 | 1.0000 | 0.1741 | 2.0000 | 0.6634 |
| R3 | Kecimen | 76 | 19 | 194 | 251 | 0.8000 | 0.2815 | 1.6000 | 0.7786 |
| R4 | Kecimen | 94 | 33 | 176 | 237 | 0.7402 | 0.3481 | 1.4803 | 0.7974 |
| R5 | Kecimen | 84 | 30 | 186 | 240 | 0.7368 | 0.3111 | 1.4737 | 0.8015 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 253 | 0.065701 | 0.065701 |
| R2 | 487 | 0.040832 | 0.040832 |
| R3 | 178 | 0.046490 | 0.034867 |
| R4 | 278 | 0.047142 | 0.034184 |
| R5 | 239 | 0.041759 | 0.029964 |

### Retained conditions

- **R1**  Area ∈ [39439, 1.0694e+05], MajorAxisLength ∈ [246.76, 498.43], MinorAxisLength ∈ [212.64, 274.59], Eccentricity ∈ [0.50742, 0.83457], ConvexArea ∈ [42795, 1.1012e+05], Extent ∈ [0.64683, 0.77319], Perimeter ∈ [793, 1285.9]
- **R2**  Area ∈ [1.0694e+05, 2.1092e+05], MajorAxisLength ∈ [498.43, 984.05], MinorAxisLength ∈ [274.59, 367.28], Eccentricity ∈ [0.83457, 0.92774], ConvexArea ∈ [1.1012e+05, 2.7822e+05], Extent ∈ [0.50735, 0.77319], Perimeter ∈ [1285.9, 2697.8]
- **R3**  Area ∈ [39941, 1.0694e+05], MajorAxisLength ∈ [251.85, 498.43], MinorAxisLength ∈ [208.47, 274.59], Eccentricity ∈ [0.56109, 0.83457], ConvexArea ∈ [41594, 1.1012e+05], Extent ∈ [0.70757, 0.77319], Perimeter ∈ [777.66, 1285.9]
- **R4**  Area ∈ [42609, 1.0694e+05], MajorAxisLength ∈ [280.15, 498.43], MinorAxisLength ∈ [200.27, 274.59], Eccentricity ∈ [0.69925, 0.83457], ConvexArea ∈ [44944, 1.1012e+05], Extent ∈ [0.67313, 0.77319], Perimeter ∈ [840.17, 1285.9]
- **R5**  Area ∈ [44460, 1.0694e+05], MajorAxisLength ∈ [294.62, 498.43], MinorAxisLength ∈ [197.56, 274.59], Eccentricity ∈ [0.74188, 0.83457], ConvexArea ∈ [47486, 1.1012e+05], Extent ∈ [0.64743, 0.77319], Perimeter ∈ [849.23, 1285.9]

## Row 400 · Kecimen predicted as Besni

**Weighted vote**  Kecimen 1.5714 / Besni 2.3977 (0.6041 of the total for Besni).

R1 supported Kecimen. Its training precision was 0.7857 (66 of 84 matching records).

**Input**  Area=49336.0, MajorAxisLength=338.4814606, MinorAxisLength=193.0052021, Eccentricity=0.821499608, ConvexArea=52619.0, Extent=0.656552752, Perimeter=909.681

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Kecimen | 66 | 18 | 204 | 252 | 0.7857 | 0.2444 | 1.5714 | 0.8185 |
| R2 | Besni | 68 | 21 | 202 | 249 | 0.7640 | 0.2519 | 1.5281 | 0.7193 |
| R3 | Besni | 44 | 8 | 226 | 262 | 0.8462 | 0.1630 | 1.6923 | 0.6082 |
| R4 | Kecimen | 55 | 15 | 215 | 255 | 0.7857 | 0.2037 | 1.5714 | 0.8180 |
| R5 | Besni | 63 | 17 | 207 | 253 | 0.7875 | 0.2333 | 1.5750 | 0.6994 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 373 | 0.040421 | 0.040421 |
| R2 | 634 | 0.033822 | 0.033822 |
| R3 | 487 | 0.024258 | 0.024258 |
| R4 | 40 | 0.033662 | 0.022010 |
| R5 | 657 | 0.033177 | 0.022009 |

### Retained conditions

- **R1**  Area ∈ [49336, 1.0084e+05], MajorAxisLength ∈ [338.48, 419.75], MinorAxisLength ∈ [193.01, 306.95], Eccentricity ∈ [0.68208, 0.8215], ConvexArea ∈ [52619, 1.0288e+05], Extent ∈ [0.65655, 0.75258], Perimeter ∈ [909.68, 1202.4]
- **R2**  Area ∈ [49336, 1.6964e+05], MajorAxisLength ∈ [338.48, 731.56], MinorAxisLength ∈ [193.01, 299.41], Eccentricity ∈ [0.8215, 0.91241], ConvexArea ∈ [52619, 1.7428e+05], Extent ∈ [0.65655, 0.75552], Perimeter ∈ [909.68, 1753]
- **R3**  Area ∈ [49336, 2.1092e+05], MajorAxisLength ∈ [338.48, 984.05], MinorAxisLength ∈ [193.01, 367.28], Eccentricity ∈ [0.8215, 0.92774], ConvexArea ∈ [52619, 2.7822e+05], Extent ∈ [0.50735, 0.65655], Perimeter ∈ [909.68, 2697.8]
- **R4**  Area ∈ [49336, 95245], MajorAxisLength ∈ [338.48, 397.09], MinorAxisLength ∈ [193.01, 307.27], Eccentricity ∈ [0.63342, 0.8215], ConvexArea ∈ [52619, 97988], Extent ∈ [0.65655, 0.75304], Perimeter ∈ [909.68, 1201.4]
- **R5**  Area ∈ [49336, 1.9282e+05], MajorAxisLength ∈ [338.48, 731.44], MinorAxisLength ∈ [193.01, 337.1], Eccentricity ∈ [0.8215, 0.88747], ConvexArea ∈ [52619, 1.9658e+05], Extent ∈ [0.65655, 0.7344], Perimeter ∈ [909.68, 1803.7]

## Row 192 · Kecimen predicted as Kecimen

**Weighted vote**  Kecimen 4.3055 / Besni 0.0000 (0.0000 of the total for Besni).

All five rules supported Kecimen. The number of rules with no training counterexamples was 0.

**Input**  Area=37569.0, MajorAxisLength=232.4278475, MinorAxisLength=208.1520065, Eccentricity=0.44495009, ConvexArea=38874.0, Extent=0.794371379, Perimeter=734.102

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Kecimen | 116 | 16 | 154 | 254 | 0.8788 | 0.4296 | 1.7576 | 0.7685 |
| R2 | Kecimen | 131 | 36 | 139 | 234 | 0.7844 | 0.4852 | 1.5689 | 0.7373 |
| R3 | Kecimen | 113 | 17 | 157 | 253 | 0.8692 | 0.4185 | 1.7385 | 0.7662 |
| R4 | Kecimen | 111 | 17 | 159 | 253 | 0.8672 | 0.4111 | 1.7344 | 0.7748 |
| R5 | Kecimen | 77 | 8 | 193 | 262 | 0.9059 | 0.2852 | 1.8118 | 0.7744 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 2 | 0.088439 | 0.088439 |
| R2 | 51 | 0.071944 | 0.051604 |
| R3 | 136 | 0.083724 | 0.051479 |
| R4 | 67 | 0.082707 | 0.049394 |
| R5 | 114 | 0.063387 | 0.045703 |

### Retained conditions

- **R1**  Area ∈ [37569, 90856], MajorAxisLength ∈ [232.43, 442.27], MinorAxisLength ∈ [208.15, 266.33], Eccentricity ∈ [0.44495, 0.79835], ConvexArea ∈ [38874, 93717], Extent ∈ [0.63761, 0.79437], Perimeter ∈ [734.1, 1208.6]
- **R2**  Area ∈ [37569, 1.1465e+05], MajorAxisLength ∈ [232.43, 508.13], MinorAxisLength ∈ [208.15, 288.95], Eccentricity ∈ [0.44495, 0.82257], ConvexArea ∈ [38874, 1.1831e+05], Extent ∈ [0.6819, 0.79437], Perimeter ∈ [734.1, 1340.9]
- **R3**  Area ∈ [37569, 97026], MajorAxisLength ∈ [232.43, 455.97], MinorAxisLength ∈ [208.15, 273.05], Eccentricity ∈ [0.44495, 0.80087], ConvexArea ∈ [38874, 99561], Extent ∈ [0.6712, 0.79437], Perimeter ∈ [734.1, 1212.7]
- **R4**  Area ∈ [37569, 89235], MajorAxisLength ∈ [232.43, 443.52], MinorAxisLength ∈ [208.15, 258.95], Eccentricity ∈ [0.44495, 0.81186], ConvexArea ∈ [38874, 91201], Extent ∈ [0.65519, 0.79437], Perimeter ∈ [734.1, 1179.7]
- **R5**  Area ∈ [37569, 94063], MajorAxisLength ∈ [232.43, 448.12], MinorAxisLength ∈ [208.15, 276.61], Eccentricity ∈ [0.44495, 0.78676], ConvexArea ∈ [38874, 99085], Extent ∈ [0.70929, 0.79437], Perimeter ∈ [734.1, 1259.5]

## Row 197 · Kecimen predicted as Kecimen

**Weighted vote**  Kecimen 4.6737 / Besni 0.0000 (0.0000 of the total for Besni).

All five rules supported Kecimen. The number of rules with no training counterexamples was 0.

**Input**  Area=86545.0, MajorAxisLength=350.1278744, MinorAxisLength=315.7195205, Eccentricity=0.432307345, ConvexArea=87512.0, Extent=0.785886818, Perimeter=1070.062

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Kecimen | 117 | 9 | 153 | 261 | 0.9286 | 0.4333 | 1.8571 | 0.7459 |
| R2 | Kecimen | 105 | 6 | 165 | 264 | 0.9459 | 0.3889 | 1.8919 | 0.7580 |
| R3 | Kecimen | 116 | 9 | 154 | 261 | 0.9280 | 0.4296 | 1.8560 | 0.7487 |
| R4 | Kecimen | 84 | 4 | 186 | 266 | 0.9545 | 0.3111 | 1.9091 | 0.7501 |
| R5 | Kecimen | 88 | 8 | 182 | 262 | 0.9167 | 0.3259 | 1.8333 | 0.7663 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 435 | 0.097950 | 0.097950 |
| R2 | 395 | 0.092950 | 0.056608 |
| R3 | 381 | 0.097354 | 0.054852 |
| R4 | 59 | 0.075008 | 0.049810 |
| R5 | 401 | 0.073581 | 0.046850 |

### Retained conditions

- **R1**  Area ∈ [28216, 86545], MajorAxisLength ∈ [245.4, 350.13], MinorAxisLength ∈ [150.25, 315.72], Eccentricity ∈ [0.43231, 0.79067], ConvexArea ∈ [30316, 87512], Extent ∈ [0.62229, 0.78589], Perimeter ∈ [683, 1070.1]
- **R2**  Area ∈ [31275, 86545], MajorAxisLength ∈ [264.69, 350.13], MinorAxisLength ∈ [156.4, 315.72], Eccentricity ∈ [0.43231, 0.80677], ConvexArea ∈ [33540, 87512], Extent ∈ [0.65839, 0.78589], Perimeter ∈ [727.56, 1070.1]
- **R3**  Area ∈ [31237, 86545], MajorAxisLength ∈ [262.35, 350.13], MinorAxisLength ∈ [155.03, 315.72], Eccentricity ∈ [0.43231, 0.80673], ConvexArea ∈ [32564, 87512], Extent ∈ [0.61391, 0.78589], Perimeter ∈ [718.85, 1070.1]
- **R4**  Area ∈ [25387, 86545], MajorAxisLength ∈ [225.63, 350.13], MinorAxisLength ∈ [144.62, 315.72], Eccentricity ∈ [0.43231, 0.76758], ConvexArea ∈ [26139, 87512], Extent ∈ [0.67814, 0.78589], Perimeter ∈ [619.07, 1070.1]
- **R5**  Area ∈ [39368, 86545], MajorAxisLength ∈ [296.66, 350.13], MinorAxisLength ∈ [171.21, 315.72], Eccentricity ∈ [0.43231, 0.81665], ConvexArea ∈ [41361, 87512], Extent ∈ [0.61997, 0.78589], Perimeter ∈ [798.55, 1070.1]
