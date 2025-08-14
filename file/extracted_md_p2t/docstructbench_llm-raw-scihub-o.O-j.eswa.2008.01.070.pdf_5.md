| RAW MATERIAL FAMILY  | INPUTS | NUMBER OF TOOLS  | OUTPUT MACHINE | NUMBER OF TINTS | RES (DPI) | FINISHING TYPE  |
| --- | --- | --- | --- | --- | --- | --- |
| FABRIC | 0 | N.E. | N.E. | 1 | 830 |
| FABRIC | 0 | 280 | N.E.. | 1 | 830 |
| FABRIC | 1 | 280 | N.E. | 1 | 830 |
| FABRIC | 2 | 360 | N.E. | 1 | 830 |
| FABRIC | 3 | 360 | N.E. | 1 | 830 |
| FABRIC | 3 | 400 | LAMINATED | 1 | 2200 |
| FABRIC | 3 | 400 | LAMINATED |  | NILPETER |
| FABRIC | 3 | 400 | LAMINATED |  | NILPETER |
| FABRIC | 4 | 700 | NE | 2 | 2200 |
| FABRIC | 4 | 700 | N.E. | 2 | 2200 |
| FABRIC | 4 | 700 | NE | 2 | 2200 |
| FABRIC | 7 | ME 800 | IAMINATED | 2 | OO NIL PETFR |
| WE FABRIC | 7 | M 800 | NF 一一 | 2 | OGG NIL PETER |
| FABRIC | 7 | 800 | N.E. | 1 | NILPETER |
| VEU CARDROARD | U 0 | S 280 | U一 NF | 1 | 830 OOE |
| CARDBOARD | 1 | 360 | N.E.. | 1 | 830 |
| CARDBOARD | 3 | 360 | N.E.  | 1 | 830 A |
| CARDBOARD | 4 | 500 | LAMINATED | 1 | 2200 |
| CARDBOARD | 4 | 360 | N.E.. | 1 | 2200 |
| CARDBOARD | 5 | 600 | LAMINATED | 1 | 2200 |
| CARDBOARD | 6 | 700 | N.E. | 2 | NILPETER |
| CARDBOARD | 5 | 800 | N.E. | 3 | NILPETER |
| CARDBOARD | 6 | 700 | LAMINATED | 2 | NILPETER |
| UANDDCAND AADPDAADD | 0 5 | TUu onn | LAWINAICL IAAAIIATCD | ▲ 0 | IVILTETCN IDCTCD |
| CARDBOARD | 5 | 800 | LAMINATED | 2 | NILPETER |
| KIMDUKA NA白 | U A | 360 AAA | N.E. NA中一 | 1 | Z200 AAAA |
| KIMDURA 1汽汽 | 1 A | 400 AAA | LAMINAIED ACOA | 1 A | 2200 AAAA |
| KIMDUKA VNAGIDA | 1 A | 400 AAA | LAMINAIED 1AAAT一白 | L A | Z200 AoAA |
| KIMDURA | 1 | 400 | LAMINATED | 1 | 2200 |
| KIMDURA | 5 | 360 | N.E. | 1 | NILPETER |
| KIMDURA | 6 | 360 | M一 NE. | 1 | NILPETER |
| AIVDUIKA DADD  | 0 n | 00U 6o0 | IN.C. NC | 4 | NILFCICK 020  |
| BOPP AAA白 | 0 A | 280 AAA | N.E. AIA一一一 | 1 A | 830 AAA |
| BOPP 汽 | 1 | 360 AAA | LAMINATED 一  | 1 | 830 AAAA |
| BOPP | 3 | 400 | N.E. | 1 | 2200 |
| C BOPP | V 3 | TU 400 | - LAMINATED | 1 | 45VV 2200 |
| DOFP DADD | 3 C | 4UU c00 | LAMINAICD N口  | 4 | L200 oon0 |
| DO DADD | 0 Q | ouu 700 | IN.C. C | I 4 | CZUU 6000 |
| BOFP DADD | 0 7 | rUU onn | N.C. IC | 6 | L20U NIDCTCD |
| BOPP | 7 | 800 | N.E. | 2 | NILPETER |
| PAPER | 0 | 280 | N.E. | 1 | 830 |
| PAPER | 0 | 一 280 | N.E. | 1 | 830 |
| PAPER | 1 | 360 | N.E. | 1 | 830 |
| PAPER | 2 | 360 | N.E. | 1 | 830 |
| PAPER | 3 | 500 | N.E. | 1 | 2200 |
| PAPER | 3 | 600 | SULFATED | 1 | 2200 |
| PAPER | 3 | 700 | LAMINATED | 2 | 2200 |
| PAPER | 3 | 600 | LAMINATED | 2 | 2200 |
| PAPER | 6 | 360 | LAMINATED | 1 | NILPETER |
| PAPER | 5 | 700 | N.E. | 2 | NILPETER |
| PAPER | 6 | 800 | N.E. | 3 | NILPETER |
| OTHER | 0 | N.E.. | N.E. | 1 | 2200 |
| OTHER | 4 | 500 | N.E. | 3 | NILPETER |

i.,. .Th train nari.

西安品生全区业上区海区d业rd公区
units are built. However, the actual value is represented by a string, which is not a suitable input type for the FANN. Thus, such values are converted to a stream of 0's and 1's. Table 1 illustrates the codification for the raw material family.

Table 1
Codification of the raw material family set

| Input stream | Raw material family Paper  | 0 | 0 | 0 | 0 | 0 | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 1 | 0 | Fabric |
| 0 | 0 | 0 | 1 | 0 | 0 | Kimdura |
| 0 | 0 | 1 | 0 | 0 | 0 | Cardboard |
| 0 | 1 | 0 | 0 | 0 | 0 | BOPP |
| 1 | 0 | 0 | 0 | 0 | 0 | Other |

The prior codification is necessary because FANNs only handle values within the closed interval [O,1]. Therefore, the actual input and output values that the net receives and obtains are 0's and 1's. This codification-decodifica-tion is done by the encoder class attached to the machine Ssesestresrsnan as ocan units in the input layer, which
exclusively with the raw material family. The totality of discrete values contained in the input and output sets were

codified in a similar way. Tables 2 6 show the resultant codification.

mesd区e srer wnc conte
the number
layer the number of codified input values. For this case, 25 processing units in the input