<!-- tension-hash: ed42b3801c0f5b06 -->
# Mobile Acquisition Versus Conservation in Resistance Gene Readings

Reports disagree on how to read resistance genes, as framed in [[concepts/intrinsic-versus-acquired-resistance-gene-conservation]]. One report reads resistance genes with the highest D values as most likely horizontally acquired. [src: comprehensive_metal_ecology] Another places DvH lab-antibiotic-important genes among the least conserved, at 73.4%, below the 76.3% baseline. [src: field_vs_lab_fitness] These readings use different measures, and the beta-lactam result is a null. It matters because the label "acquired" or "intrinsic" depends on which measure is used.

## Evidence Sides

**Side A: comprehensive_metal_ecology reads resistance as mobile and acquired**

- Resistance genes with the highest D values are read as most likely horizontally acquired. [src: comprehensive_metal_ecology]
- Beta-lactam AMR is reported as a true negative in the NB18 functional landscape: 112 KOs, β = −0.004, q_BH = 0.505. It is characterised as HGT-mobile and condition-acquired. KO means KEGG ortholog. [src: comprehensive_metal_ecology]
- The β estimate is a true negative at q_BH = 0.505, so the "acquired" character is an interpretation, not a detected effect. [src: comprehensive_metal_ecology]

**Side B: field_vs_lab_fitness reads resistance as less conserved in DvH**

- DvH lab-antibiotic-important genes are among the least conserved at 73.4%, below the 76.3% baseline. [src: field_vs_lab_fitness]
- The concept context describes this as a reading of disproportionately accessory resistance functions in Desulfovibrio vulgaris (DvH). [src: field_vs_lab_fitness]

## Possible Reconciliations

- **Hypothesis: different quantities.** D values, a KO-level beta-lactam landscape and DvH fitness-by-conservation measure different things, so they need not conflict.
- **Hypothesis: mechanism-dependent.** Mechanism may separate intrinsic from acquired resistance genes, so each reading could hold for a different class.
- **Hypothesis: organism-specific.** The DvH result may reflect that organism's pangenome and may not carry over to the genera in the landscape.

## Resolving Work

- Data: the DvH lab-antibiotic gene set with its pangenome links. Method: test the same genes against the D-value ranking. Question: are the least conserved genes also those with the highest D values?
- Data: the beta-lactam KO set from NB18. Method: compare its core or accessory status with a pangenome classification. Question: does the null β sit alongside accessory placement?
- Data: fitness-important resistance genes from several organisms. Method: repeat the conservation-by-condition comparison outside DvH. Question: does a result below baseline recur?
- Data: resistance genes grouped by mechanism. Method: stratify conservation and D values by mechanism. Question: does mechanism separate the intrinsic and acquired readings?
