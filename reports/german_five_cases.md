# German Credit test cases

I used the first five test records from the split with seed 0. For each record, I selected up to five rules from a shared pool using the proposed score. Row numbers start at zero.

Each rule votes for its source class with a weight equal to its training precision. TP counts supporting records and FP counts counterexamples. FN and TN count the uncovered records of the same and opposite classes, respectively.

## Row 529 · Good risk predicted as Good risk

**Weighted vote**  Good risk 3.9286 / Bad risk 1.0000 (0.2029 of the total for Bad risk).

R4 supported Bad risk with perfect training precision, based on 2 matching records. The other class received more weight overall.

**Input**  A1=A11, A2=6, A3=A32, A4=A40, A5=662, A6=A61, A7=A72, A8=3, A9=A93, A10=A101, A11=4, A12=A121, A13=41, A14=A143, A15=A152, A16=1, A17=A172, A18=2, A19=A192, A20=A201

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Good risk | 13 | 1 | 407 | 179 | 0.9286 | 0.0310 | 1.3265 | 0.2626 |
| R2 | Good risk | 7 | 0 | 413 | 180 | 1.0000 | 0.0167 | 1.4286 | 0.3481 |
| R3 | Good risk | 7 | 0 | 413 | 180 | 1.0000 | 0.0167 | 1.4286 | 0.3341 |
| R4 | Bad risk | 2 | 0 | 178 | 420 | 1.0000 | 0.0111 | 3.3333 | 0.4890 |
| R5 | Good risk | 7 | 0 | 413 | 180 | 1.0000 | 0.0167 | 1.4286 | 0.3226 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 385 | 0.001717 | 0.001717 |
| R2 | 794 | 0.001551 | 0.001551 |
| R3 | 764 | 0.001488 | 0.001431 |
| R4 | 593 | 0.001358 | 0.001358 |
| R5 | 657 | 0.001437 | 0.001241 |

### Retained conditions

- **R1**  A2 ∈ [6, 18], A5 ∈ [662, 2238], A8 ∈ [2, 3], A11 ∈ [1, 4], A13 ∈ [25, 41], A16 ∈ [1, 2], A18 ∈ [1, 2], A10=A101, A14=A143, A15=A152, A20=A201, A6=A61
- **R2**  A2 ∈ [6, 24], A5 ∈ [662, 3062], A8 ∈ [3, 4], A11 ∈ [3, 4], A13 ∈ [32, 41], A16 ∈ [1, 1], A18 ∈ [1, 2], A10=A101, A14=A143, A19=A192, A20=A201, A3=A32, A9=A93
- **R3**  A2 ∈ [6, 24], A5 ∈ [662, 2463], A8 ∈ [3, 4], A11 ∈ [3, 4], A13 ∈ [27, 41], A16 ∈ [1, 2], A18 ∈ [1, 2], A10=A101, A14=A143, A15=A152, A19=A192, A20=A201, A4=A40
- **R4**  A2 ∈ [6, 24], A5 ∈ [662, 2718], A8 ∈ [3, 3], A11 ∈ [4, 4], A13 ∈ [20, 41], A16 ∈ [1, 1], A18 ∈ [1, 2], A10=A101, A14=A143, A17=A172, A19=A192, A20=A201, A3=A32, A4=A40, A6=A61
- **R5**  A2 ∈ [6, 48], A5 ∈ [662, 10222], A8 ∈ [3, 4], A11 ∈ [3, 4], A13 ∈ [37, 41], A16 ∈ [1, 1], A18 ∈ [1, 2], A10=A101, A15=A152, A19=A192, A20=A201, A3=A32, A9=A93

## Row 355 · Bad risk predicted as Good risk

**Weighted vote**  Good risk 3.6999 / Bad risk 0.6087 (0.1413 of the total for Bad risk).

R5 supported Bad risk. Its training precision was 0.6087 (14 of 23 matching records).

**Input**  A1=A12, A2=24, A3=A32, A4=A40, A5=1246, A6=A61, A7=A72, A8=4, A9=A93, A10=A101, A11=2, A12=A121, A13=23, A14=A142, A15=A152, A16=1, A17=A172, A18=1, A19=A191, A20=A201

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Good risk | 53 | 11 | 367 | 169 | 0.8281 | 0.1262 | 1.1830 | 0.1694 |
| R2 | Good risk | 17 | 0 | 403 | 180 | 1.0000 | 0.0405 | 1.4286 | 0.2178 |
| R3 | Good risk | 34 | 5 | 386 | 175 | 0.8718 | 0.0810 | 1.2454 | 0.1744 |
| R4 | Good risk | 11 | 0 | 409 | 180 | 1.0000 | 0.0262 | 1.4286 | 0.3000 |
| R5 | Bad risk | 14 | 9 | 166 | 411 | 0.6087 | 0.0778 | 2.0290 | 0.1556 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 870 | 0.002752 | 0.002752 |
| R2 | 330 | 0.002544 | 0.002345 |
| R3 | 326 | 0.002438 | 0.002264 |
| R4 | 879 | 0.002179 | 0.001942 |
| R5 | 374 | 0.001609 | 0.001516 |

### Retained conditions

- **R1**  A2 ∈ [24, 36], A5 ∈ [1246, 7678], A8 ∈ [2, 4], A11 ∈ [2, 4], A13 ∈ [23, 40], A16 ∈ [1, 2], A18 ∈ [1, 1], A10=A101, A15=A152, A20=A201
- **R2**  A2 ∈ [24, 24], A5 ∈ [1246, 6615], A8 ∈ [2, 4], A11 ∈ [2, 4], A13 ∈ [23, 75], A16 ∈ [1, 2], A18 ∈ [1, 1], A10=A101, A20=A201, A6=A61, A9=A93
- **R3**  A2 ∈ [12, 24], A5 ∈ [1246, 5801], A8 ∈ [2, 4], A11 ∈ [2, 4], A13 ∈ [23, 49], A16 ∈ [1, 1], A18 ∈ [1, 1], A10=A101, A20=A201, A9=A93
- **R4**  A2 ∈ [24, 30], A5 ∈ [1246, 6742], A8 ∈ [2, 4], A11 ∈ [2, 3], A13 ∈ [23, 36], A16 ∈ [1, 2], A18 ∈ [1, 1], A10=A101, A15=A152, A19=A191, A20=A201, A9=A93
- **R5**  A2 ∈ [24, 60], A5 ∈ [1246, 14782], A8 ∈ [3, 4], A11 ∈ [2, 4], A13 ∈ [23, 60], A16 ∈ [1, 2], A18 ∈ [1, 1], A10=A101, A1=A12, A20=A201

## Row 461 · Good risk predicted as Bad risk

**Weighted vote**  Good risk 2.0000 / Bad risk 2.8000 (0.5833 of the total for Bad risk).

R2 supported Good risk with perfect training precision, based on 6 matching records. The other class received more weight overall.

**Input**  A1=A11, A2=15, A3=A32, A4=A40, A5=1721, A6=A61, A7=A72, A8=2, A9=A93, A10=A101, A11=3, A12=A121, A13=36, A14=A143, A15=A152, A16=1, A17=A173, A18=1, A19=A191, A20=A201

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Bad risk | 4 | 1 | 176 | 419 | 0.8000 | 0.0222 | 2.6667 | 0.4934 |
| R2 | Good risk | 6 | 0 | 414 | 180 | 1.0000 | 0.0143 | 1.4286 | 0.4179 |
| R3 | Good risk | 7 | 0 | 413 | 180 | 1.0000 | 0.0167 | 1.4286 | 0.2993 |
| R4 | Bad risk | 2 | 0 | 178 | 420 | 1.0000 | 0.0111 | 3.3333 | 0.4503 |
| R5 | Bad risk | 2 | 0 | 178 | 420 | 1.0000 | 0.0111 | 3.3333 | 0.4217 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 188 | 0.001958 | 0.001958 |
| R2 | 753 | 0.001541 | 0.001541 |
| R3 | 450 | 0.001383 | 0.001383 |
| R4 | 29 | 0.001251 | 0.001251 |
| R5 | 9 | 0.001210 | 0.001210 |

### Retained conditions

- **R1**  A2 ∈ [12, 15], A5 ∈ [674, 1721], A8 ∈ [2, 4], A11 ∈ [1, 3], A13 ∈ [20, 36], A16 ∈ [1, 1], A18 ∈ [1, 1], A10=A101, A14=A143, A15=A152, A17=A173, A19=A191, A1=A11, A20=A201, A3=A32
- **R2**  A2 ∈ [15, 30], A5 ∈ [1721, 5771], A8 ∈ [2, 4], A11 ∈ [2, 3], A13 ∈ [25, 36], A16 ∈ [1, 2], A18 ∈ [1, 1], A10=A101, A14=A143, A15=A152, A17=A173, A19=A191, A20=A201, A6=A61
- **R3**  A2 ∈ [15, 36], A5 ∈ [1721, 11054], A8 ∈ [2, 4], A11 ∈ [2, 3], A13 ∈ [30, 36], A16 ∈ [1, 1], A18 ∈ [1, 1], A10=A101, A14=A143, A15=A152, A20=A201, A9=A93
- **R4**  A2 ∈ [15, 60], A5 ∈ [1721, 6836], A8 ∈ [2, 3], A11 ∈ [3, 4], A13 ∈ [36, 63], A16 ∈ [1, 2], A18 ∈ [1, 1], A10=A101, A14=A143, A15=A152, A17=A173, A1=A11, A20=A201, A6=A61, A9=A93
- **R5**  A2 ∈ [15, 30], A5 ∈ [1721, 5234], A8 ∈ [2, 4], A11 ∈ [2, 3], A13 ∈ [28, 36], A16 ∈ [1, 2], A18 ∈ [1, 1], A10=A101, A14=A143, A15=A152, A19=A191, A20=A201, A4=A40, A6=A61

## Row 286 · Good risk predicted as Good risk

**Weighted vote**  Good risk 4.7571 / Bad risk 0.0000 (0.0000 of the total for Bad risk).

All five rules supported Good risk. The number of rules with no training counterexamples was 3.

**Input**  A1=A11, A2=48, A3=A32, A4=A41, A5=4788, A6=A61, A7=A74, A8=4, A9=A93, A10=A101, A11=3, A12=A122, A13=26, A14=A143, A15=A152, A16=1, A17=A173, A18=2, A19=A191, A20=A201

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Good risk | 18 | 0 | 402 | 180 | 1.0000 | 0.0429 | 1.4286 | 0.3012 |
| R2 | Good risk | 11 | 0 | 409 | 180 | 1.0000 | 0.0262 | 1.4286 | 0.3463 |
| R3 | Good risk | 24 | 4 | 396 | 176 | 0.8571 | 0.0571 | 1.2245 | 0.2770 |
| R4 | Good risk | 18 | 2 | 402 | 178 | 0.9000 | 0.0429 | 1.2857 | 0.2689 |
| R5 | Good risk | 7 | 0 | 413 | 180 | 1.0000 | 0.0167 | 1.4286 | 0.3989 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 348 | 0.003450 | 0.003450 |
| R2 | 807 | 0.002342 | 0.002342 |
| R3 | 135 | 0.002300 | 0.002127 |
| R4 | 448 | 0.002131 | 0.002017 |
| R5 | 680 | 0.001662 | 0.001549 |

### Retained conditions

- **R1**  A2 ∈ [6, 48], A5 ∈ [1743, 4788], A8 ∈ [1, 4], A11 ∈ [2, 3], A13 ∈ [26, 34], A16 ∈ [1, 2], A18 ∈ [1, 2], A10=A101, A14=A143, A15=A152, A19=A191, A20=A201, A9=A93
- **R2**  A2 ∈ [12, 48], A5 ∈ [930, 4788], A8 ∈ [4, 4], A11 ∈ [3, 4], A13 ∈ [26, 65], A16 ∈ [1, 4], A18 ∈ [1, 2], A10=A101, A14=A143, A15=A152, A17=A173, A19=A191, A20=A201, A9=A93
- **R3**  A2 ∈ [12, 48], A5 ∈ [1240, 4788], A8 ∈ [4, 4], A11 ∈ [2, 3], A13 ∈ [26, 38], A16 ∈ [1, 2], A18 ∈ [1, 2], A10=A101, A14=A143, A15=A152, A17=A173, A20=A201
- **R4**  A2 ∈ [12, 48], A5 ∈ [1424, 4788], A8 ∈ [3, 4], A11 ∈ [3, 4], A13 ∈ [26, 55], A16 ∈ [1, 1], A18 ∈ [1, 2], A10=A101, A14=A143, A15=A152, A20=A201, A3=A32
- **R5**  A2 ∈ [6, 48], A5 ∈ [1538, 4788], A8 ∈ [1, 4], A11 ∈ [2, 3], A13 ∈ [26, 56], A16 ∈ [1, 1], A18 ∈ [1, 2], A10=A101, A14=A143, A15=A152, A17=A173, A19=A191, A20=A201, A3=A32, A6=A61

## Row 938 · Bad risk predicted as Good risk

**Weighted vote**  Good risk 4.5511 / Bad risk 0.0000 (0.0000 of the total for Bad risk).

All five rules supported Good risk. The number of rules with no training counterexamples was 2.

**Input**  A1=A12, A2=60, A3=A32, A4=A46, A5=6288, A6=A61, A7=A73, A8=4, A9=A93, A10=A101, A11=4, A12=A124, A13=42, A14=A143, A15=A153, A16=1, A17=A173, A18=1, A19=A191, A20=A201

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Good risk | 20 | 0 | 400 | 180 | 1.0000 | 0.0476 | 1.4286 | 0.2854 |
| R2 | Good risk | 58 | 14 | 362 | 166 | 0.8056 | 0.1381 | 1.1508 | 0.2103 |
| R3 | Good risk | 16 | 1 | 404 | 179 | 0.9412 | 0.0381 | 1.3445 | 0.2987 |
| R4 | Good risk | 37 | 9 | 383 | 171 | 0.8043 | 0.0881 | 1.1491 | 0.2553 |
| R5 | Good risk | 13 | 0 | 407 | 180 | 1.0000 | 0.0310 | 1.4286 | 0.2825 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 686 | 0.003770 | 0.003770 |
| R2 | 47 | 0.002950 | 0.002749 |
| R3 | 196 | 0.002445 | 0.002337 |
| R4 | 817 | 0.002170 | 0.001914 |
| R5 | 872 | 0.002425 | 0.001732 |

### Retained conditions

- **R1**  A2 ∈ [10, 60], A5 ∈ [1347, 6288], A8 ∈ [4, 4], A11 ∈ [2, 4], A13 ∈ [27, 42], A16 ∈ [1, 2], A18 ∈ [1, 1], A10=A101, A14=A143, A17=A173, A20=A201, A9=A93
- **R2**  A2 ∈ [6, 60], A5 ∈ [1352, 6288], A8 ∈ [1, 4], A11 ∈ [2, 4], A13 ∈ [23, 42], A16 ∈ [1, 1], A18 ∈ [1, 1], A10=A101, A14=A143, A20=A201, A3=A32
- **R3**  A2 ∈ [6, 60], A5 ∈ [1382, 6288], A8 ∈ [1, 4], A11 ∈ [1, 4], A13 ∈ [28, 42], A16 ∈ [1, 2], A18 ∈ [1, 1], A10=A101, A14=A143, A17=A173, A20=A201, A6=A61, A7=A73
- **R4**  A2 ∈ [6, 60], A5 ∈ [1554, 6288], A8 ∈ [1, 4], A11 ∈ [2, 4], A13 ∈ [24, 42], A16 ∈ [1, 2], A18 ∈ [1, 1], A10=A101, A14=A143, A17=A173, A20=A201, A6=A61
- **R5**  A2 ∈ [24, 60], A5 ∈ [1382, 6288], A8 ∈ [4, 4], A11 ∈ [1, 4], A13 ∈ [26, 42], A16 ∈ [1, 2], A18 ∈ [1, 1], A10=A101, A14=A143, A17=A173, A20=A201, A9=A93
