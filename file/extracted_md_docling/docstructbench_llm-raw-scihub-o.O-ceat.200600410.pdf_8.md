<!-- image -->

Case

in the historical dataset

method。 The results that indicate the time consumed are Shown Tab. 3. From Tab. 3, i is seen that the proposed method is competitive with kernel FDA. The computation PCs。 Although the entire time consumed owith PCA Plus KFDA is longer than PCA, it is much less than that for the kernel FDA the appropriate number of PCs; then the proposed method is IOre preferable for real-time process monitoring and fault diagnosis。

In order to evaluate the ability Of the proposed approach to identify disturbance; the detection results were classified as levels (A, B,C, and D) and listed as follows:

- A: The method can detect the occurrence of the disturbance and the Iesult is excellent。
- B: The method can detect the occurrence of the disturbance
- C: The method can detect the occurrence of the disturbance and the result is not very clear。

Table 3. Comparison ofthe time consumed for fault detection and diagnosis between PCA, KFDA and PCA + KFDA.

| Fault Number   | Time consumed           | Time consumed           | Time consumed            | Time consumed            | Time consumed            | Time consumed            |      |
|----------------|-------------------------|-------------------------|--------------------------|--------------------------|--------------------------|--------------------------|------|
|                | PCs = 8 (60 % variance) | PCs = 8 (60 % variance) | PCs = 15 (95 % variance) | PCs = 15 (95 % variance) | PCs = 19 (99 % variance) | PCs = 19 (99 % variance) |      |
|                | PCA                     | PCA + KFDA              | PCA                      | PCA + KFDA               | PCA                      | PCA + KFDA               | KFDA |
|                | 5.2                     | 14.1                    | 5.4                      | 23.7                     | 5.5                      | 36.2                     | 56.3 |
| 2              | 4.7                     | 13.9                    | 4.8                      | 21.2                     | 4.8                      | 32.1                     | 51.7 |
| 3              | 5.0                     | 13.4                    | 5.1                      | 22.1                     | 5.0                      | 34.4                     | 53.6 |
| 5              | 6.0                     | 16.8                    | 6.3                      | 27.1                     | 6.1                      | 45.2                     | 64.3 |
|                | 5.5                     | 14.7                    | 5.7                      | 24.6                     | 5.5                      | 36.8                     | 59.5 |
| 6              | 5.1                     | 14.1                    | 5.2                      | 23.9                     | 5.1                      | 35.1                     | 57.4 |
| 7              | 5.1                     | 14.9                    | 5.3                      | 24.2                     | 5.2                      | 35.8                     | 58.9 |
|                | 5.8                     | 16.2                    | 6.1                      | 26.5                     | 6.0                      | 43.9                     | 61.5 |

Table 4. Comparison of fault detection ability among PCA, KFDA and PCA KFDA.

| Fault Number   | Detection Results       | Detection Results       | Detection Results                                 | Detection Results                                 | Detection Results                                 | Detection Results   | Detection Results   |
|----------------|-------------------------|-------------------------|---------------------------------------------------|---------------------------------------------------|---------------------------------------------------|---------------------|---------------------|
|                | PCs = 8 (60 % variance) | PCs = 8 (60 % variance) | PCs = 15 (95 % variance) PCs = 19 (99 % variance) | PCs = 15 (95 % variance) PCs = 19 (99 % variance) | PCs = 15 (95 % variance) PCs = 19 (99 % variance) |                     |                     |
|                | PCA                     | PCA KEDA                | PCA                                               | PCA + KEDA                                        | PCA                                               | PCA + KFDA          | KFDA                |
| 2              | D                       |                         | C                                                 |                                                   | D                                                 | A                   | A                   |
| 3              |                         | B                       | C                                                 | A                                                 |                                                   | B                   |                     |
| 4              | 。                       |                         | B                                                 | "                                                 |                                                   | A                   |                     |
|                |                         | ^                       | "                                                 |                                                   |                                                   |                     |                     |
| 7              | 。                       |                         |                                                   | A                                                 | :                                                 | B                   |                     |
| 8              |                         | B                       |                                                   | A                                                 |                                                   | A                   |                     |