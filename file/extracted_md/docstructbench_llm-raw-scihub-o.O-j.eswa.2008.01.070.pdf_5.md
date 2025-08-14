![](images/0da2f0c86532b116a779bc20380c0f906002c7fc326e9135bfd03bb4462bbf2d.jpg)  
Fig.2.The training matrix.

as input 1 of the training matrix has six different values, six processing units are built. However, the actual value is represented by a string,which is not a suitable input type for the FANN.Thus,such values are converted to a stream of O's and 1's.Table 1 illustrates the codification for the raw material family.

The prior codification is necessary because FANNs only handle values within the closed interval [O,1].Therefore, the actual input and output values that the net receives and obtains are O's and 1's.This codifcation-decodification is done by the encoder class attached to the machine agent (see Fig. 5). Therefore, the FANN has six processing units in the input layer,which are in charge of dealing exclusively with the raw material family.The totality of discrete values contained in the input and output sets were codified in a similar way.Tables 2-6 show the resultant codification.

Table 1 Codification of the raw material family set   

<table><tr><td colspan="6">Input stream</td><td>Rawmaterial family</td></tr><tr><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td><td>Paper</td></tr><tr><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td><td>0</td><td>Fabric</td></tr><tr><td>0</td><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td><td>Kimdura</td></tr><tr><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td><td>0</td><td>Cardboard</td></tr><tr><td>0</td><td>1</td><td>0</td><td>0</td><td>0</td><td>0</td><td>BOPP</td></tr><tr><td>1</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>Other</td></tr></table>

Consequently,the number of processing units in the input layer of the FANN equals the number of codified input values.For this case,25 processing units in the input