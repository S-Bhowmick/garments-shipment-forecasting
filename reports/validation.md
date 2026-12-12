# Delay model sensitivity

Risk denotes calibrated logistic regression. Challenger denotes calibrated boosted trees. Both use the original split. These comparisons revisit a known test set. Keep thresholds fixed for any future blind evaluation.

| model      |   cutoff |   alerts |   hits |   missed |    auc |     ap |   brier |
|:-----------|---------:|---------:|-------:|---------:|-------:|-------:|--------:|
| risk       |   0.1000 |       56 |     15 |        1 | 0.6713 | 0.4960 |  0.1722 |
| risk       |   0.1500 |       35 |     11 |        5 | 0.6713 | 0.4960 |  0.1722 |
| risk       |   0.2500 |        8 |      4 |       12 | 0.6713 | 0.4960 |  0.1722 |
| risk       |   0.4000 |        4 |      3 |       13 | 0.6713 | 0.4960 |  0.1722 |
| challenger |   0.1000 |       39 |     12 |        4 | 0.6744 | 0.4663 |  0.1752 |
| challenger |   0.1500 |       35 |     11 |        5 | 0.6744 | 0.4663 |  0.1752 |
| challenger |   0.2500 |       11 |      4 |       12 | 0.6744 | 0.4663 |  0.1752 |
| challenger |   0.4000 |        2 |      2 |       14 | 0.6744 | 0.4663 |  0.1752 |

The 95% seller bootstrap interval for Brier change (challenger minus logistic) is [-0.0066, 0.0246]. Negative favors the challenger. Resampling 16 sellers preserves within-seller dependence but ignores common calendar shocks and model fitting uncertainty.

## Logistic and date results by approval month

| month   |   orders |   late |   mae |   coverage |   brier |
|:--------|---------:|-------:|------:|-----------:|--------:|
| 2018-01 |   14.000 |  3.000 | 1.582 |      0.929 |   0.155 |
| 2018-02 |   13.000 |  5.000 | 4.063 |      0.615 |   0.271 |
| 2018-03 |    8.000 |  2.000 | 2.102 |      0.750 |   0.220 |
| 2018-04 |    8.000 |  3.000 | 3.942 |      0.875 |   0.179 |
| 2018-05 |    6.000 |  0.000 | 1.019 |      1.000 |   0.023 |
| 2018-06 |   10.000 |  1.000 | 1.800 |      0.900 |   0.092 |
| 2018-07 |    7.000 |  2.000 | 4.027 |      0.714 |   0.202 |
