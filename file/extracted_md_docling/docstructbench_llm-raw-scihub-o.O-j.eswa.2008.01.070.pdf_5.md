The training matrix。

|                     | INPUTS          | INPUTS    |                     |                | OUTPUT            |
|---------------------|-----------------|-----------|---------------------|----------------|-------------------|
| RAW MATERIAL        | NUMBER OF TINTS | RES (DPI) | FINISHING TYPE      | NUMBEROF TOOLS | MACHINE           |
| FAMILY              |                 | NE        | NE                  |                | 830               |
| FABRIC FABRIC       |                 | 280       | NE                  |                | 830               |
| FABRIC              |                 | 280       | NE                  |                | 830               |
| FABRIC              | 2               | 360       | NE                  |                | 830               |
| FABRIC              |                 | 360       | NE。                 |                | 830               |
| FABRIC              | 3               | 400       | LAMINATED           |                | 2200              |
| FABRIC              |                 | 400       | LAMINATED           | 2              | NILPETER          |
| FABRIC              |                 | 400       | LAMINATED           | 2              | NILPETER          |
| FABRIC              |                 | 700       | NE。                 |                | 2200              |
| FABRIC              |                 | 700       | NE。                 |                | 2200              |
| FABRIC              |                 | 700       | NE。                 | 2              | 2200              |
| FABRIC              |                 | 800       | LAMINATED           | 2              | NILPETER          |
| FABRIC              |                 | 800       | NE。                 | 2              | NILPETER          |
| FABRIC              | 7               | 800       | NE                  |                | NILPETER          |
| CARDBOARD           |                 | 280       | NE                  |                | 830               |
| CARDBOARD           | 0               | 360       | NE                  |                | 830               |
| CARDBOARD           | 3               | 360       | NE                  |                | 830               |
| CARDBOARD           |                 | 500       | LAMINATED           |                | 2200              |
| CARDBOARD           |                 | 360       | NE                  |                | 2200              |
| CARDBOARD           | 5               | 600       | LAMINATED           |                | 2200              |
| CARDBOARD           | 6               | 700       |                     | 2              |                   |
| CARDBOARD           |                 | 800       | NE。                 |                | NILPETER NILPETER |
| CARDBOARD CARDBOARD |                 | 700       | LAMINATED LAMINATED | 2              | NILPETER NILPETER |
| KIMDURA             | 5               | 800 360   | NE。                 |                | 2200              |
| KIMDURA             |                 | 400       | LAMINATED           |                | 2200              |
| KIMDURA             |                 | 400       | LAMINATED           | 2              | 2200              |
| KIMDURA             |                 | 400       | LAMINATED           |                | 2200              |
| KIMDURA             | 5               | 360       | NE                  |                | NILPETER          |
| KIMDURA             |                 | 360       | NE                  |                | NILPETER          |
| BOPP                |                 | 280       | NE                  |                | 830               |
| BOPP                |                 | 360       | LAMINATED           |                | 830               |
| BOPP                | 3               | 400       | NE。                 |                | 2200              |
| BOPP                | 3               | 400       | LAMINATED           |                | 2200              |
| BOPP                |                 | 500       | NE                  |                | 2200              |
| BOPP                |                 | 700       | NE                  |                | 2200              |
| BOPP                |                 | 800       | NE                  |                | NILPETER          |
| PAPER               |                 | 280       | NE                  |                | 830               |
| PAPER               |                 | 280       | NE                  |                | 830               |
| PAPER               |                 | 360       | NE。                 |                | 830               |
| PAPER               | 2               | 360       | NE                  |                | 830               |
| PAPER               | 3               | 500       | NE                  |                | 2200              |
| PAPER               | 3               | 600       | SULFATED            |                | 2200              |
| PAPER               |                 | 700       | LAMINATED           |                | 2200              |
| PAPER               |                 | 600       | LAMINATED           | 2              | 2200              |
| PAPER               | 6               | 360       | LAMINATED           |                | NILPETER          |
| PAPER               | 5               | 700       | NE。                 | 2              |                   |
| PAPER OTHER         | 6               | 800       | NE。                 | 3              | NILPETER NILPETER |
|                     |                 | NE。       | NE                  |                | 2200 NILPETER     |
|                     |                 | 500       | NE。                 |                |                   |
| OTHER               |                 |           |                     |                |                   |

input 1of the training matrix has six different values, six Processing units are built. However, the actual value is represented by a string; Which is not a suitable input type for the FANN. Thus, such values are converted to a stream Of Table 1 illustrates the codification for the raw material family.

Table

The codification is necessary because FANNs only handle values within the closed interval [0,1]. Therefore; the actual input and output values that the net receives ton is done by the encoder class attached to the machine Which of dealing crete values contained i the input and output sets were Prior layer。 charge

| Input stream   | Input stream   | Raw material family   |
|----------------|----------------|-----------------------|
|                | 0              | Paper                 |
|                | 0              | Fabric                |
|                |                | Kimdura               |
|                | 0              | Cardboard             |
|                |                | BOPP                  |
|                |                | Other                 |

Similar way。 Tables 2-6 show the resultant codification.

Consequently, the number input of the FANN equals the number of codified input values For this case, 25 processing units i the input layer