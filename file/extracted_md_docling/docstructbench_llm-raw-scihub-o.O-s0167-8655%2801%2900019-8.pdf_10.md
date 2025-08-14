Table Summary Of datasets

| Dataset                          | Total                            | Training items                   | Testing   | Continuous   | Nominal    | Total      | Reduced attributes   | Reduced attributes   | Reduced attributes   |
|----------------------------------|----------------------------------|----------------------------------|-----------|--------------|------------|------------|----------------------|----------------------|----------------------|
|                                  | Size                             |                                  |           | attributes   | attributes | attributes | IFN                  | Reliel               | ABB                  |
| Breast                           | 699                              | 465                              | 234       |              |            |            | 3                    |                      |                      |
| Chess                            | 3196                             | 2155                             | 1041      |              | 36         | 36         |                      | 3                    | 5                    |
| Credit                           | 690                              | 451                              | 239       |              |            | 14         |                      | 2                    | 5                    |
| Diabetes                         | 768                              | 530                              | 238       | 8            | 0          | 8          | 4                    |                      | 2                    |
| Glass                            | 214                              | 143                              | 71        |              | 0          | 9          | 3                    |                      |                      |
| Heart                            | 297                              | 197                              | 100       | 6            | 7          | 13         | 3                    | 2                    |                      |
| Iris                             | 150                              | 100                              | 50        |              | 0          | 4          |                      | 2                    |                      |
| Liver                            | 345                              | 243                              | 102       |              | 0          | 6          | 5                    | 2                    | :                    |
| Lung-cancer                      |                                  | 23                               |           | 0            | 57         | 57         | 2                    | 3                    |                      |
| Wine                             | 178                              | 118                              | 60        | 13           |            | 13         |                      |                      |                      |
| Average                          |                                  |                                  |           |              |            | 16.9       | 3.70                 | 2.10                 | 3.10                 |
| Average dimensionality reduction | Average dimensionality reduction | Average dimensionality reduction |           |              |            |            |                      | 88%                  | 82%                  |

types, ranging from Purely continuous to purely nominal attribute domains In the last three col We Show the number of attributes selected by the information-theoretic algorithm (IFN) and by the alternative feature selection methods (Relief and ABB). tWO

To evaluate the effect of each method On the performance of a standard decision-tree classifier (C4.5), we have randomly partitioned the datasets into  training and the standard 2/3:1/3 ratio\_ Only the training examples were used in the feature selection Process。 each dataset, the C4.5 algorithm (Quinlan, 1993,1996) has been trained on the following four subsets Of features: using For

We have also evaluated the performance of the classification model built  directly by IFN (see Section 2.3). This model based the features a5 after IFN' but the model structure may be different due to the IFN restriction of the same feature at al1 Of each The error rate of all models has been measured We have also calculated the lower and upper bounds of the 959 full set Of features and compared statistically the error rates after different feature selection methods this .base' error rate The comparison WaS based on the normal approximation of the binomial distribution. Splits using

- 1 Before feature selection (the set of all available attributes)
- 2 After IFN (the subset of features selected by the information-theoretic algorithm)
- 3 After Relief (the subset of features selected by Relief)。 As suggested by Kira and Rendell (1992), the distinction between relevant and 讧 relevant features Was performed manually, lief。
- 4 After ABB (the subset of features selected by ABB). Though ABB required discretization of every continuous feature, C4.5 WaS always trained On the original (continuous) values of the selected continuous features。

## 3.2 Analysis ofresults

The last row of Table 1 shows the average dimensionality  reduction due t0 each Of the 314 of the available features。 The best dimensioreducer is Relief, which considers as relevant only 129/ of features (on average) IFN the least number of features (average dimensiothe relevance of some features to the target may be revealed Which is able to evaluate subsets of features (like nality nality