---
type: "Organism"
description: "Acinetobacter baylyi strain ADP1, a naturally competent soil bacterium with TnSeq, fitness, proteomics and metabolic-model data in a dedicated database."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/discoveries.md", "summaries/respiratory_chain_wiring__REPORT.md"]
aliases: ["ADP1", "Acinetobacter baylyi", "Acinetobacter sp. ADP1"]
---
# Acinetobacter baylyi ADP1

Acinetobacter baylyi ADP1 (also ADP1, Acinetobacter sp. ADP1) has a dedicated SQLite database of 15 tables with 461,522 total rows and 135 MB of data for ADP1 and 13 related genomes. The database covers only A. baylyi, so cross-species comparisons would need similar databases for other organisms. [src: acinetobacter_adp1_explorer] Respiratory-chain work reports that ADP1 uses condition-dependent respiratory configurations across carbon sources. [src: respiratory_chain_wiring]

## Key facts

- The central genome_features table has 5,852 genes and 51 annotation columns spanning six data modalities. [src: acinetobacter_adp1_explorer] See [[entities/adp1-sqlite-database-berdl-tables-db]].
- All 13 KBase Data Lakehouse-format genomes belong to s__Acinetobacter_baylyi. Its pangenome has 3,207 core and 1,684 accessory gene clusters. [src: acinetobacter_adp1_explorer]
- ADP1 is absent from the Fitness Browser. The report therefore calls its mutant growth data a unique resource in the KBase Data Lakehouse. [src: acinetobacter_adp1_explorer] See [[entities/fitness-browser]].
- The report describes ADP1 as renowned for aromatic compound metabolism, with the beta-ketoadipate pathway as a signature feature. [src: adp1_triple_essentiality] It describes aromatic degradation genes as central to ADP1's well-characterized aromatic catabolism. [src: adp1_triple_essentiality] See [[entities/ketoadipate-pathway]].

## Proteomics and strains

Seven engineered strains are documented, all with proteomics. They are wild-type ADP1 and six derivatives with aromatic amino acid pathway modifications (ΔaroF, ΔaroG, dgoA variants). Protein abundance was measured for 2,383 genes across the 7 strains. Cross-strain correlation is high, which the report reads as targeted rather than global proteome effects of the modifications. [src: acinetobacter_adp1_explorer]

## Essentiality and growth data

Several studies compare essentiality methods. One report evaluates concordance of flux balance analysis (FBA), random barcode transposon sequencing (RB-TnSeq), knockout phenotypes, mutant growth rates and proteomics. The original study (Dehal, 2026-02-18) asked whether FBA predicts growth defects among TnSeq-dispensable genes. It also asked whether growth data resolve FBA–TnSeq disagreements. The refined study (Henry, 2026-02-19) compares FBA, RB-TnSeq at multiple thresholds, knockout experiments and proteomics across rich and minimal media. The original covered only TnSeq-dispensable genes (n=478). The refined study covered all genes (n=5,852) at thresholds 0.01, 0.025, 0.05, 0.10 and 0.20. [src: adp1_triple_essentiality]

Knockout data cover two media. In rich LB medium, 2,953 genes were tested (346 essential, 2,607 dispensable). In minimal medium, 3,092 genes were tested (499 essential). [src: adp1_triple_essentiality]

### Deletion collection growth phenotypes

Growth ratios are mutant/wild-type. Values below 1.0 indicate defects. Values above 1.0 indicate no defect or a slight advantage from normalization. The complete growth matrix has 2,034 genes measured on all 8 carbon sources. It excludes essential genes (499) and genes with incomplete data (316), so it is biased toward dispensable genes with successful deletion mutants. [src: adp1_deletion_phenotypes] See [[entities/de-berardinis-et-al-2008-adp1-deletion-mutant-collection]].

The 8 carbon sources fall into demanding, moderate and robust tiers, consistent across several thresholds. Urea is the most demanding, with 97.9% of genes showing severe defects at ratio < 0.5. Quinate is the most robust, with only 1.6% defective. A total of 625 genes (31%) have a condition specificity score ≥ 1.0, meaning importance concentrated on one carbon source. [src: adp1_deletion_phenotypes] The discoveries digest repeats that these genes map to expected metabolic pathways. [src: discoveries]

Clustering the 2,034 genes by 8-condition profiles gives an optimal K=3 with silhouette=0.24, so no discrete functional modules. The landscape is a gradient except for 24 genes forming a tight quinate-specific aromatic-degradation module. Essentiality varies continuously across conditions, which the digest says supports the Guzman et al. (2018) adaptive-flexibility framework. [src: discoveries] See [[concepts/continuous-versus-discrete-structure-of-condition-dependent-gene-essentiality]].

Coverage is incomplete. Of 2,593 TnSeq-dispensable genes, 272 (10.5%) lack deletion-collection growth data, while 2,321 have data. [src: adp1_deletion_phenotypes, discoveries] The collection is biased toward well-characterized, conserved genes. [src: discoveries] See [[concepts/coverage-gaps-in-deletion-collections-and-their-link-to-pangenome-conservation]].

## Aromatic catabolism

The 51 quinate-specific genes form a metabolic dependency network around the β-ketoadipate pathway. Quinate catabolism runs through protocatechuate and β-ketoadipate to succinyl-CoA and acetyl-CoA, which enter the tricarboxylic acid (TCA) cycle. [src: aromatic_catabolism_network] The pathway has 8 core genes, so the 51 genes are a 7:1 support-to-pathway ratio. [src: discoveries] The aromatic analysis states that catabolism requires 51 genes, over 8× the core pathway, in 4 biochemically rational subsystems. The subsystems sit at distinct locations: the Complex I operon at 714–729 kb, pca/qui at 1,709–1,724 kb, pyrroloquinoline quinone (PQQ) biosynthesis at 2,461 kb, and iron acquisition scattered across 4 loci. PQQ dependency is not exclusively aromatic, because PQQ biosynthesis genes also appear glucose-specific through PQQ-dependent glucose dehydrogenase. [src: aromatic_catabolism_network] See [[concepts/support-gene-networks-around-catabolic-pathways]] and [[entities/pyrroloquinoline-quinone-biosynthesis]].

## Respiratory chain wiring

ADP1's branched respiratory chain is wired in a condition-dependent manner, and the report describes qualitatively different respiratory configurations per substrate rather than a quantitative gradient. [src: respiratory_chain_wiring] Each of the 8 carbon sources requires a distinct set of respiratory-chain components. The report calls this qualitatively different wiring per substrate class, not a quantitative gradient. [src: discoveries] It claims the first systematic demonstration that a single bacterium uses qualitatively different respiratory configurations for different carbon sources, not only quantitative flux adjustments. [src: respiratory_chain_wiring]

The respiratory inventory comprises 62 genes across 8 subsystems: Complex I (13 genes), NDH-2 (1), NADH-flavin oxidoreductases (5), cytochrome bo3 (4), cytochrome bd (5), Complex II/SDH (5), ATP synthase (9), and other respiratory components (20). Of these, 36 have growth data and 26 do not, including NDH-2 and several ATP synthase subunits. [src: respiratory_chain_wiring]

- Quinate requires only Complex I. [src: discoveries]
- Acetate is the most demanding, needing Complex I, cytochrome bo3, ACIAD3522 and more. [src: discoveries]
- Glucose needs no specific component, owing to full redundancy. [src: discoveries]

Quinate yields fewer NADH per carbon (0.57) than glucose (1.50), yet Complex I is more essential on quinate. The report's explanation is that β-ketoadipate products enter the TCA cycle simultaneously, creating an NADH burst beyond NDH-2's reoxidation capacity. Complex I has 13 subunits, is proton-pumping, and is quinate-essential but glucose-dispensable. [src: discoveries] See [[concepts/substrate-dependent-complex-i-requirement-and-ndh-2-compensation]] and [[entities/respiratory-complex-i-nadh-ubiquinone-oxidoreductase]].

ADP1's three NADH dehydrogenases (Complex I, NDH-2, ACIAD3522) have non-overlapping condition requirements, which the report interprets as metabolic division of labor in electron transport. [src: respiratory_chain_wiring] Under standard conditions they are expressed at similar levels: Complex I mean 27.6 (66th percentile), NDH-2 27.0 (59th) and ACIAD3522 26.2 (48th). All lie within 1.4 units of each other around the genome median (26.4). The report concludes the cell does not switch configurations by regulating expression. All three run at once, and the limiting one depends on carbon-source NADH flux. [src: discoveries] See [[concepts/condition-dependent-respiratory-chain-configuration]].

[[entities/aciad3522]] is an NADH-FMN oxidoreductase. Its growth ratio is 0.013 on acetate (essentially lethal) and 1.39 on quinate and on glucose. This is the largest condition-specific effect of any single gene in the 2,034-gene matrix. ACIAD3137 (UPF0234/YitK) and ACIAD2176 (DUF2280) correlate at r > 0.98 with Complex I genes across 8 conditions. [src: discoveries] See [[entities/aciad3137-and-aciad2176]].

## FBA blind spots

Of the 51 quinate-specific genes, 30 (59%) have no FBA reaction mappings. They include PQQ biosynthesis, iron acquisition, regulators and respiratory-chain components. For Complex I, FBA predicts 1.76× higher flux on aromatics but 0% essentiality, since linear programming cannot represent losing one subunit of a multi-subunit complex. FBA predicts zero flux through ACIAD3522 in all conditions. [src: discoveries] See [[concepts/systematic-blind-spots-of-flux-balance-models-for-condition-specific-requirements]].

## Caveats

- No single gene has data across all six modalities, though pairwise overlaps are substantial, particularly between essentiality, pangenome and proteomics. [src: acinetobacter_adp1_explorer]
- The database covers only A. baylyi, so cross-species comparison needs similar databases for other organisms. [src: acinetobacter_adp1_explorer]
- Of the 62 respiratory genes, 26 lack growth data, including NDH-2 and several ATP synthase subunits. [src: respiratory_chain_wiring]
