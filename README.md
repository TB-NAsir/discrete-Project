# Discrete's Project

Group Members:
Talha Bin Nasir - 23i-0830
Muhammad Aqib Qureshi - 23i-0654
Section B

## Parameters

R = 1484 (830 + 654)
Pair index = 1484 % 190 = 154 -> (11, 12) in top-20 list
Department A = 13 (26 nodes, 279 edges)
Department B = 16 (25 nodes, 236 edges)
Random networks = 20 + (1484 % 31) = 47
Swap multiplier = 5 + (1484 mod 6) = 7 (1953 attempts for dept 13, 1652 for dept 16)
Seed = 1484

## How to run

We need to install matplotlib (`pip install matplotlib`), put our dataset files in `data/`, and run `python main.py`.
Outputs will be printed in the terminal and the chart is saved as `motif_zscores_R1484.png`.

## T3 Hand-Worked Example

Take triad {a, b, c} with edges a -> c and b -> c.
Bit weights: (0->1)=1, (0->2)=2, (1->0)=4, (1->2)=8, (2->0)=16, (2->1)=32.

All 6 orderings:
(a, b, c): edges (0->2) and (1->2) -> 2 + 8 = 10
(b, a, c): edges (1->2) and (0->2) -> 8 + 2 = 10
(a, c, b): edges (0->1) and (2->1) -> 1 + 32 = 33
(b, c, a): edges (0->1) and (2->1) -> 1 + 32 = 33
(c, a, b): edges (1->0) and (2->0) -> 4 + 16 = 20
(c, b, a): edges (1->0) and (2->0) -> 4 + 16 = 20

Minimum is 10, so canonical code = 10 -> Class 4.

## Results (T4 & T6)

| Class | Code | Dept 13 Count | Dept 13 Z | Dept 16 Count | Dept 16 Z |
| :---: | :--: | :-----------: | :-------: | :-----------: | :-------: |
|   1   |  3   |      36       |  -2.9608  |      88       |  -1.6190  |
|   2   |  6   |      14       |  -3.8340  |      16       |  -1.1466  |
|   3   |  7   |      213      |  -0.3007  |      237      |  1.1802   |
|   4   |  10  |       6       |  -2.1417  |      10       |  0.1456   |
|   5   |  11  |       8       |  -2.2556  |      19       |  -0.3922  |
|   6   |  15  |      30       |  -3.2589  |      60       |  -1.7030  |
|   7   |  21  |      42       |  -3.8353  |      26       |  -1.2351  |
|   8   |  23  |      207      |  4.9294   |      97       |  0.4695   |
|   9   |  25  |       0       |  -2.1150  |       0       |  -1.3357  |
|  10   |  27  |      18       |  -4.2264  |      33       |  -1.0036  |
|  11   |  30  |      17       |  -1.3273  |      15       |  0.6257   |
|  12   |  31  |      236      |  -2.3022  |      196      |  -0.2965  |
|  13   |  63  |      321      |  3.7429   |      221      |  1.2747   |

Chart is saved in `motif_zscores_R1484.png`.

## T8 Department Comparison

Department 13 and Department 16 have noticeably different internal communication structures when compared against the degree-preserving random networks. In Dept 13, only two classes are motifs (Z > 2): Class 8 (Z = 4.93, two mutual pairs sharing a central node with no edge between the outer two) and Class 13 (Z = 3.74, a fully mutual triangle where all three people email each other both ways). Meanwhile, nine classes are anti-motifs (Z < -2): Classes 1, 2, 4, 5, 6, 7, 9, 10, and 12, led by Class 10 (Z = -4.23) and Class 7 (Z = -3.84). This shows that communication in Dept 13 strongly favors reciprocal, two-way pairs—both around hub individuals and in tight three-way groups—while suppressing unreciprocated or partially one-way triads. By contrast, Dept 16 has no motifs or anti-motifs at all (every Z-score lies between -1.70 and 1.27), meaning its triad frequencies are consistent with what would be expected from its nodes' in- and out-degrees alone rather than any higher-order group structure.

## Contributions

Talha Bin Nasir - 23i-0830 - GitHub: TB-NAsir
Worked on the repository setup, dataset integration, T1, T2, T3 and T4. This included data loading, cleaning, department ranking, parameter calculation, induced subgraphs, triad classification and triad counting.

Muhammad Aqib Qureshi - 23i-0654 - GitHub: M-AQIB-QURESHI
Worked on the group parameters header and README. Also completed T5 (degree-preserving double-edge swaps and degree checks), T6 (Z-score calculation using 47 randomized networks), T7 (graph generation) and T8 (department comparison).
