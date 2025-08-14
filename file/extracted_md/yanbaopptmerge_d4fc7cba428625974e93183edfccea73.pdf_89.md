Table 2.28   

<table><tr><td></td><td>DataFreq.</td><td>Deviations</td><td>Deviations2</td><td>(Freq.)(Deviations2)</td></tr><tr><td></td><td>f</td><td>（x-x）</td><td>(x-x）²</td><td>((x-x）²</td></tr><tr><td>9</td><td>1</td><td>9-10.525= -1.525</td><td></td><td>(-1.525)² = 2.3256251×2.325625= 2.325625</td></tr><tr><td>9.5</td><td>2</td><td></td><td></td><td>9.5-10.525=-1.025(-1.025)² = 1.0506252×1.050625= 2.101250</td></tr><tr><td>10</td><td>4</td><td></td><td></td><td>10-10.525=-0.525(-0.525)² = 0.2756254×0.275625=1.1025</td></tr><tr><td>10.5</td><td>4</td><td></td><td></td><td>10.5-10.525=-0.025(-0.025)² =0.0006254×0.000625=0.0025</td></tr><tr><td>11</td><td>6</td><td>11-10.525 = 0.475</td><td></td><td>(0.475)² = 0.2256256× 0.225625= 1.35375</td></tr><tr><td>11.5</td><td>3</td><td></td><td></td><td>11.5-10.525=0.975(0.975) = 0.9506253×0.950625= 2.851875</td></tr><tr><td></td><td></td><td></td><td></td><td>The totalis 9.7375</td></tr></table>

The sample variance, $s ^ { 2 }$ ,is equal to the sum of the last column (9.7375)divided by the total number of data values minus one $( 2 0 - 1 )$

$$
s ^ { 2 } = \frac { 9 . 7 3 7 5 } { 2 0 - 1 } = 0 . 5 1 2 5
$$

The sample standard deviation $s$ is equal to the square root of the sample variance:

$s = \sqrt { 0 . 5 1 2 5 } = 0 . 7 1 5 8 9 1$ ，which is rounded to twodecimal places, $s = 0 . 7 2$

# Explanation of the standard deviation calculation shown in the table

Thedeviations showhowspreadoutthedataareabout themean.Thedatavalue1.5isfartherfromthemeanthanis the datavalue11whichis indicatedbythedeviations0.97andO.47.Apositivedeviationoccurswhenthedatavalueis greater thanthemean,whereasanegative deviationoccurs when thedatavalue is less thanthemean.Thedeviation is $- 1 . 5 2 5$ for thedata value nine.If youadd the deviations,thesum isalways zero. (ForExample 2.29,there are $n = 2 0$ deviations.) Soyoucannotsimplyaddthedeviationstogetthespreadofthedata.Bysquaring thedeviations,youmakethempositive numbers,andthesumwillalsobepositive.Thevariance,then,istheveragesquareddviation.Bysquaringtheeviation weareplacinganextremepenaltyonobservations thatarefarfromthe mean;these observations get greater weight inthe calculationsofthevariance.Wewillseelateronthatthevariance(standarddeviation)playsthecriticalroleindetermining ourconclusions in inferential statistics.Wecanbeginnowbyusing the standard deviationasameasureof "unusualnes." "Howdidyoudoonthetest?""Terrfic!Twostandarddeviationsabove themean."This,wewillse,isanunusualygood exam grade.

The varianceisasquared measureand does nothave thesameunits as thedata.Takingthesquare root solves theproblem.   
The standard deviation measures the spread in the same units as the data.

Notice that instead of dividing by $n = 2 0$ ,the calculation divided by $n - 1 = 2 0 - 1 = 1 9$ because the data is a sample.For thesamplevariance,we divide by the sample size minus one $( n - 1 )$ .Whynot divideby $n ?$ Theanswer hasto do with the populationvariance.Thesamplevariance isanestimateof the population variance.This estimaterequires us to use anestimateofthepopulationmeanratherthantheactualpopulationmean.Basedonthe theoreticalmathematicsthat lies behind these calculations,dividing by $( n - 1 )$ gives a better estimate of the population variance.

The standard deviation,s or $\sigma _ { \cdot }$ ，iseither zero or larger than zero.Describing the data with reference to the spread is caled "variability".Thevariabilityindatadependsuponthemethodbywhichtheoutcomesareobtained;forexample,by measuring orbyrandomsampling.Whenthestandarddeviationiszero,thereisnospread;thatis,theallthedatavaluesare equaltoeachother.Thestandarddeviationissmallwhenthedataareallconcentratedclosetothemeanandislrgerwhen thedatavaluesshow morevariationfromthemean.Whenthestandarddeviationisalotlargerthanzero,thedatavalues are very spread out about the mean;outliers can make s or $\sigma$ verylarge.