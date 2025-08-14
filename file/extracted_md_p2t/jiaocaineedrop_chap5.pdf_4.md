

|  | Parsing stack | Input | Action |
| --- | --- | --- | --- |
| 1 | $0 | int | x,y,zS | shift 3 |
| 2 | $Oint3 |  | x,y,zS | reduce 2 |
| 3 | SOT2 |  | x,y,z$ | shift 6 |
| 4 | SO T2id6 |  | ry,z$ | reduce 5 |
| 5 | SOT2 VS |  | ,y,zS | shift 7 |
| 6 | SOT2V5,7 |  | y,zS | shift 8 |
| 7 | $0T2V5,7id8 |  | ,z$ | reduce 4 |
| 8 | $0 T2 V5 |  | , z$ | shift 7 |
| 9 | $OT2 V5,7 |  | z$ | shift 8 |
| 10 | $0 T2 V5,7id8 |  | $ | reduce 4 |
| 11 | SOT2 V5 |  | $ | reduce 1 |
| 12 | SOD1 |  | S | accept |

![](figures/0-3-FIGURE.jpg)

The parsing tabl is the same as the table shown in $\mathrm{( c )}$ is parsing 1n

## ercise xercise

use languae o hat on page wih approrate oifati similar

The $S L R ( l )$ parsing algorithm. Let $s$ be the current state whose number is at the top of he parsin $\mathbf{g}$ . Then + are defined as follows:
stack actions

(1) If state $s$ contains any item of the form $A \to\alpha. X \beta,$ where $\mathit{X}$ is a terminal, and $\mathit{X}$ is the 上ed区dn市nmae区etceonmondo $A \to\alpha X . \beta.$ l push onto the stack the number of the state containing
