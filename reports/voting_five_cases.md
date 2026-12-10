# Voting test cases

I used the first five test records from the split with seed 0. For each record, I selected up to five rules from a shared pool using the proposed score. Row numbers start at zero.

Each rule votes for its source class with a weight equal to its training precision. TP counts supporting records and FP counts counterexamples. FN and TN count the uncovered records of the same and opposite classes, respectively.

## Row 1 · Republican predicted as Republican

**Weighted vote**  Democrat 0.0000 / Republican 4.9526 (1.0000 of the total for Republican).

All five rules supported Republican. The number of rules with no training counterexamples was 3.

**Input**  vote_01=n, vote_02=y, vote_03=n, vote_04=y, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_10=n, vote_11=n, vote_12=y, vote_13=y, vote_14=y, vote_15=n, vote_16=?

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Republican | 47 | 0 | 54 | 160 | 1.0000 | 0.4653 | 2.5842 | 0.8000 |
| R2 | Republican | 68 | 2 | 33 | 158 | 0.9714 | 0.6733 | 2.5103 | 0.4000 |
| R3 | Republican | 56 | 0 | 45 | 160 | 1.0000 | 0.5545 | 2.5842 | 0.4667 |
| R4 | Republican | 52 | 1 | 49 | 159 | 0.9811 | 0.5149 | 2.5354 | 0.5333 |
| R5 | Republican | 46 | 0 | 55 | 160 | 1.0000 | 0.4554 | 2.5842 | 0.7333 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 359 | 0.103251 | 0.103251 |
| R2 | 167 | 0.097044 | 0.064465 |
| R3 | 274 | 0.091480 | 0.062373 |
| R4 | 351 | 0.088712 | 0.059141 |
| R5 | 282 | 0.096416 | 0.056816 |

### Retained conditions

- **R1**  vote_01=n, vote_03=n, vote_04=y, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_12=y, vote_13=y, vote_14=y, vote_15=n
- **R2**  vote_04=y, vote_05=y, vote_06=y, vote_09=n, vote_12=y, vote_14=y
- **R3**  vote_03=n, vote_04=y, vote_05=y, vote_08=n, vote_09=n, vote_11=n, vote_14=y
- **R4**  vote_01=n, vote_04=y, vote_05=y, vote_06=y, vote_11=n, vote_12=y, vote_13=y, vote_14=y
- **R5**  vote_03=n, vote_04=y, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_11=n, vote_13=y, vote_14=y, vote_15=n

## Row 2 · Democrat predicted as Republican

**Weighted vote**  Democrat 0.9375 / Republican 3.4284 (0.7853 of the total for Republican).

R2 supported Democrat. Its training precision was 0.9375 (120 of 128 matching records).

**Input**  vote_01=?, vote_02=y, vote_03=y, vote_04=?, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_10=n, vote_11=y, vote_12=n, vote_13=y, vote_14=y, vote_15=n, vote_16=n

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Republican | 55 | 8 | 46 | 152 | 0.8730 | 0.5446 | 2.2560 | 0.5714 |
| R2 | Democrat | 120 | 8 | 40 | 93 | 0.9375 | 0.7500 | 1.5293 | 0.1429 |
| R3 | Republican | 70 | 14 | 31 | 146 | 0.8333 | 0.6931 | 2.1535 | 0.3571 |
| R4 | Republican | 64 | 10 | 37 | 150 | 0.8649 | 0.6337 | 2.2349 | 0.4286 |
| R5 | Republican | 60 | 10 | 41 | 150 | 0.8571 | 0.5941 | 2.2150 | 0.5000 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 111 | 0.082239 | 0.082239 |
| R2 | 110 | 0.051868 | 0.051454 |
| R3 | 345 | 0.073578 | 0.045986 |
| R4 | 427 | 0.080017 | 0.045956 |
| R5 | 120 | 0.080543 | 0.044299 |

### Retained conditions

- **R1**  vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_13=y, vote_14=y, vote_15=n
- **R2**  vote_03=y, vote_12=n
- **R3**  vote_05=y, vote_06=y, vote_08=n, vote_09=n, vote_14=y
- **R4**  vote_05=y, vote_06=y, vote_09=n, vote_13=y, vote_14=y, vote_15=n
- **R5**  vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_13=y, vote_14=y

## Row 6 · Democrat predicted as Republican

**Weighted vote**  Democrat 0.9659 / Republican 3.9688 (0.8043 of the total for Republican).

R5 supported Democrat. Its training precision was 0.9659 (85 of 88 matching records).

**Input**  vote_01=n, vote_02=y, vote_03=n, vote_04=y, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_10=n, vote_11=n, vote_12=n, vote_13=?, vote_14=y, vote_15=y, vote_16=y

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Republican | 50 | 0 | 51 | 160 | 1.0000 | 0.4950 | 2.5842 | 0.6000 |
| R2 | Republican | 47 | 0 | 54 | 160 | 1.0000 | 0.4653 | 2.5842 | 0.6667 |
| R3 | Republican | 29 | 0 | 72 | 160 | 1.0000 | 0.2871 | 2.5842 | 0.5333 |
| R4 | Republican | 31 | 1 | 70 | 159 | 0.9688 | 0.3069 | 2.5034 | 0.6000 |
| R5 | Democrat | 85 | 3 | 75 | 98 | 0.9659 | 0.5312 | 1.5756 | 0.1333 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 282 | 0.093929 | 0.093929 |
| R2 | 84 | 0.093538 | 0.049575 |
| R3 | 353 | 0.051045 | 0.044239 |
| R4 | 339 | 0.055267 | 0.041711 |
| R5 | 389 | 0.037293 | 0.037293 |

### Retained conditions

- **R1**  vote_03=n, vote_04=y, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_11=n, vote_14=y
- **R2**  vote_01=n, vote_03=n, vote_04=y, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_11=n, vote_14=y
- **R3**  vote_01=n, vote_04=y, vote_05=y, vote_06=y, vote_08=n, vote_09=n, vote_14=y, vote_16=y
- **R4**  vote_03=n, vote_04=y, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_10=n, vote_14=y
- **R5**  vote_12=n, vote_15=y

## Row 8 · Republican predicted as Republican

**Weighted vote**  Democrat 0.0000 / Republican 5.0000 (1.0000 of the total for Republican).

All five rules supported Republican. The number of rules with no training counterexamples was 5.

**Input**  vote_01=n, vote_02=y, vote_03=n, vote_04=y, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_10=n, vote_11=n, vote_12=y, vote_13=y, vote_14=y, vote_15=n, vote_16=y

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Republican | 46 | 0 | 55 | 160 | 1.0000 | 0.4554 | 2.5842 | 0.6875 |
| R2 | Republican | 40 | 0 | 61 | 160 | 1.0000 | 0.3960 | 2.5842 | 0.8125 |
| R3 | Republican | 32 | 0 | 69 | 160 | 1.0000 | 0.3168 | 2.5842 | 0.4375 |
| R4 | Republican | 27 | 0 | 74 | 160 | 1.0000 | 0.2673 | 2.5842 | 0.7500 |
| R5 | Republican | 23 | 0 | 78 | 160 | 1.0000 | 0.2277 | 2.5842 | 0.5625 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 282 | 0.090390 | 0.090390 |
| R2 | 84 | 0.086000 | 0.048609 |
| R3 | 167 | 0.049007 | 0.043093 |
| R4 | 339 | 0.055607 | 0.042014 |
| R5 | 351 | 0.040507 | 0.030654 |

### Retained conditions

- **R1**  vote_03=n, vote_04=y, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_11=n, vote_13=y, vote_14=y, vote_15=n
- **R2**  vote_01=n, vote_03=n, vote_04=y, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_11=n, vote_12=y, vote_13=y, vote_14=y, vote_15=n
- **R3**  vote_04=y, vote_05=y, vote_06=y, vote_09=n, vote_12=y, vote_14=y, vote_16=y
- **R4**  vote_03=n, vote_04=y, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_10=n, vote_12=y, vote_13=y, vote_14=y, vote_15=n
- **R5**  vote_01=n, vote_04=y, vote_05=y, vote_06=y, vote_11=n, vote_12=y, vote_13=y, vote_14=y, vote_16=y

## Row 14 · Republican predicted as Republican

**Weighted vote**  Democrat 0.0000 / Republican 4.9547 (1.0000 of the total for Republican).

All five rules supported Republican. The number of rules with no training counterexamples was 3.

**Input**  vote_01=n, vote_02=y, vote_03=n, vote_04=y, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_10=n, vote_11=n, vote_12=y, vote_13=?, vote_14=?, vote_15=n, vote_16=?

| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | Republican | 50 | 0 | 51 | 160 | 1.0000 | 0.4950 | 2.5842 | 0.7692 |
| R2 | Republican | 70 | 2 | 31 | 158 | 0.9722 | 0.6931 | 2.5124 | 0.3846 |
| R3 | Republican | 57 | 0 | 44 | 160 | 1.0000 | 0.5644 | 2.5842 | 0.4615 |
| R4 | Republican | 56 | 1 | 45 | 159 | 0.9825 | 0.5545 | 2.5388 | 0.4615 |
| R5 | Republican | 48 | 0 | 53 | 160 | 1.0000 | 0.4752 | 2.5842 | 0.6923 |

| Rule | Source row | Base score | Score at selection |
|---|---:|---:|---:|
| R1 | 340 | 0.114818 | 0.114818 |
| R2 | 167 | 0.103894 | 0.067819 |
| R3 | 274 | 0.098449 | 0.066643 |
| R4 | 351 | 0.093954 | 0.062175 |
| R5 | 282 | 0.104044 | 0.060236 |

### Retained conditions

- **R1**  vote_01=n, vote_03=n, vote_04=y, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_12=y, vote_15=n
- **R2**  vote_04=y, vote_05=y, vote_06=y, vote_09=n, vote_12=y
- **R3**  vote_03=n, vote_04=y, vote_05=y, vote_08=n, vote_09=n, vote_11=n
- **R4**  vote_01=n, vote_04=y, vote_05=y, vote_06=y, vote_11=n, vote_12=y
- **R5**  vote_03=n, vote_04=y, vote_05=y, vote_06=y, vote_07=n, vote_08=n, vote_09=n, vote_11=n, vote_15=n
