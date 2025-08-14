ELSEVIER

# ldentifying noise sources governing cell-to-cell variability

Simon Mitchell and Alexander Hoffmann

# Abstract

Phenotypicdifferences often occureven inclonalcell populations.Manypotential sourcesofsuchvariation havebeen identified,frombiophysical ratevariance intrinsictoall chemicalprocessestoasymmetricdivisionofmolecularcomponentsextrinsic toany particular signalingpathway.ldentifying thesources of phenotypic variation and quantifying theircontributions tocell fatevariationisnot possiblewithoutaccurate singlecell data.Bycombiningsuchdatawithmathematical modelsof potential noise sources itispossible tocharacterize theimpact of varying levels of each noisesourceand identify whichsources of variation best explain theexperimental observations.Themathematical framework of information theory providesmetrics of the impact of noise on thereliability ofacell tosense itsenvironment.While thepresence ofnoise ina singlecellular systemreduces thereliability of signal transduction its impact onapopulationof variedsinglecellsremains unclear.

# Addresses

InstituteforQuantitativeand Computational Biosciences,Department ofMicrobiology,Immunology,andMolecularGenetics,Universityof California,LosAngeles,CA90095,USA

Correspondingauthor:Hoffmann,Alexander (ahoffmann@ucla.edu)

expression[1],or cell fate decisions such as differentiation [2],division and death $[ 3 ^ { \bullet } ]$ .Mechanistic computational models of signaling networks are valuable tools to explain how a cell can respond to environmental cues with stimulus specific gene expression [4],differentiation[5,6],division[7]and death[3,8].

However,single cell studies haverevealeda high degree ofvariability in the responses of genetically identical cellsgrown and treated in identical conditions. Numerous theoretical and experimental studies have addressed the sources and physiological consequence of thisvariability[9-11].Auseful distinction iswhether the source of the variability is intrinsic or extrinsic to the regulatory systemand timescale beingconsidered.That distinction has indeed important implications to both thebiology and our study of it.As intrinsic molecular variability reflectsthermodynamic noise of molecular interactionswithin the regulatory network,modeling,it requires stochastic mathematical representation (e.g. Gillespie formalisms),and may limit thepredictability ofbiological phenotypes,or reliability of signal transduction (Figure 1A).In contrast,extrinsic noise reflects distinct starting conditions (initial concentrations and/ orkinetic rate constants）of the molecular networks of individual cellswithin thepopulation,ordistinct timedependent inputs (changes in the environment） to the system [12,13].In principle,biological outcomes that are only subject to extrinsic noise can be predicted and modeled with deterministic mathematical formalisms (e.g.ordinary differential equations）so long as the starting conditions and inputs to the system are known. Further, information loss through extrinsic noise can be mitigated through a Dynamical Signaling Code [14,15]. Byleveraging information contained in time trajectories, thereliability of signaling isnot diminished by extrinsic noise(Figure 1B and C)[16,17].

Ina seminal study,an engineered bacterial system was developed to quantify the contribution of extrinsic and intrinsic noise sources to the expression of identical duplicate reporter genes [18].However,such elegant engineering of signaling systems is not possible in many biological contexts such as the immune system [19,20]. For natural biological systems computational models can provide a tool to elucidate how different sources of variability can result in distinct phenotypes.

Here we will describe how recent advances in single-cell imaging,combined with computational models enable