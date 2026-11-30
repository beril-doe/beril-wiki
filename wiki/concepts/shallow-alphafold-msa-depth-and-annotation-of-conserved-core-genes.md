---
type: "Concept"
description: "Covers how AlphaFold multiple-sequence-alignment (MSA) depth relates to annotation richness (InterPro hits and families) across pangenome classes, including universally conserved but unannotated core genes with shallow MSAs; stops short of experimental characterisation of function."
sources: ["summaries/alphafold_msa_annotation__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/pitfalls.md"]
---
# Shallow AlphaFold MSA depth and annotation of conserved core genes

This page covers how AlphaFold multiple sequence alignment (MSA) depth relates to annotation richness across bacterial pangenome classes. It also covers universally conserved core genes that have shallow MSAs and little annotation. The evidence comes mostly from one report, [[summaries/alphafold_msa_annotation__REPORT]], with computed associations at large scale. It does not include experimental characterisation of function. [src: alphafold_msa_annotation] Related reports also find conserved but incompletely annotated genes: motility-related dark genes and 149 metal-biology candidates. [src: functional_dark_matter, metal_fitness_atlas]

## MSA depth tracks annotation richness

MSA depth and InterProScan domain hits are strongly correlated, and the relationship rises steadily across depth bins. Across 38,051,842 gene cluster–UniProt pairs the Spearman rho is 0.756 (reported as 0.7563). The report reads this as showing that the two measures are nearly interchangeable gauges of how deeply a protein is embedded in existing knowledge. It explains the link this way: MSA depth reflects detectable relatives in sequence databases, and characterising those relatives produced the Pfam, Gene3D, SUPERFAMILY and PANTHER domain profiles. Conventionally, MSA depth is presented as a structural confidence metric, where higher depth gives higher pLDDT. [src: alphafold_msa_annotation] A pitfalls digest agrees on the confidence reading. In kescience_alphafold, about 9% of entries have MSA depth < 30 and are described as low-confidence predictions. It recommends filtering by msa_depth for structure-based analyses. [src: pitfalls] See also [[entities/spearman-rank-correlation]] and [[entities/interproscan-domain-annotation]].

Core clusters by depth bin (bacteria); columns are cluster count, mean domain hits, mean distinct IPR:

| MSA depth bin | Values | Tags |
|---|---|---|
| < 10 | 415,733 / 0.59 / 0.059 | [src: alphafold_msa_annotation] |
| 10–99 | 1,143,785 / 0.96 / 0.242 | [src: alphafold_msa_annotation] |
| 100–999 | 2,301,137 / 1.95 / 0.852 | [src: alphafold_msa_annotation] |
| 1,000–4,999 | 3,126,558 / 3.72 / 1.843 | [src: alphafold_msa_annotation] |
| 5,000–9,999 | 2,591,011 / 5.62 / 2.664 | [src: alphafold_msa_annotation] |
| ≥ 10,000 | 15,993,075 / 10.83 / 4.601 | [src: alphafold_msa_annotation] |

The report describes an 18× span in mean domain hits between the lowest and highest bin. It concludes that MSA depth is a reliable proxy for annotation richness. The monotone trend holds within core, auxiliary non-singleton and auxiliary+singleton clusters. Core genes show slightly higher domain richness at equivalent depth. [src: alphafold_msa_annotation]

Overall, 111,035,431 clusters (83.8%) have at least one domain annotation. Those clusters average 7.5 hits and 3.3 distinct IPR families. The report reads this coverage as higher than the AlphaFold bridge coverage (29.3%). It takes this to mean that sequence-profile domain annotation reaches further into sequence space than structural homology. [src: alphafold_msa_annotation]

## Core versus accessory classes

Core clusters sit at much greater depth than accessory clusters. The core median MSA depth is 15,308. That is 2.89× the auxiliary+singleton median of 5,299 and 2.77× the auxiliary non-singleton median of 5,527. The report reads this as the expected result of long-term purifying selection, which gives core genes more relatives and better database representation. [src: alphafold_msa_annotation]

Columns are cluster count, median depth, p10, p90, very low (< 10), hypothetical:

| Class | Values | Tags |
|---|---|---|
| Core | 25,571,299 / 15,308 / 334 / 19,500 / 415,733 (1.6%) / 979,912 (3.8%) | [src: alphafold_msa_annotation] |
| Aux non-singleton | 5,384,900 / 5,527 / 32 / 19,192 / 245,002 (4.6%) / 622,748 (11.6%) | [src: alphafold_msa_annotation] |
| Aux + singleton | 7,095,643 / 5,299 / 25 / 19,203 / 392,959 (5.5%) / 979,300 (13.8%) | [src: alphafold_msa_annotation] |

The separation is largest at the low end. The 10th-percentile depth is 334 for core genes and 25–32 for accessory genes. [src: alphafold_msa_annotation]

The report separates two drivers of the annotation gap. The MSA-depth-driven gap applies to all classes and explains the 18× span. The pangenome-class gap means accessory and singleton genes carry more hypothetical proteins independent of depth. The report tentatively attributes the second gap to horizontal transfer, rapid evolution and narrow taxonomic distribution. Within core genes, the depth-driven gap is strong in the paradox subset but absent from most core genes, which have high depth and rich annotation. [src: alphafold_msa_annotation] For related partitioning see [[concepts/core-versus-accessory-partitioning-of-gene-functions-and-trait-genes]].

## Paradox proteins: conserved but shallow

The report calls universally conserved core genes with very shallow MSAs "paradox proteins". The census has 415,603 distinct core clusters with msa_depth < 10, spanning 14,768 species clades. Their mean/median MSA depth is 4.57 / 4.0. The report calls this its most actionable finding. [src: alphafold_msa_annotation]

Their annotation is sparse. 286,439 (68.9%) are hypothetical, against 3.8% for core genes overall. Only 137 (0.033%) are EC-annotated (Enzyme Commission) and 346 (0.083%) are KEGG-mapped. The report reads this as no function assigned by any standard informatic route. [src: alphafold_msa_annotation]

The report's interpretation is as follows:
- Conservation in the majority of genomes of each clade implies strong purifying selection and likely important function. [src: alphafold_msa_annotation]
- Fewer than 10 homologs in the AlphaFold training set means a genuinely unprecedented fold in available databases. [src: alphafold_msa_annotation]
- Unlike typical dark proteins, even deep homology searches find essentially nothing. [src: alphafold_msa_annotation]
- The proteins are structurally isolated from all characterised protein space. [src: alphafold_msa_annotation]
- They are conserved across thousands of lineages, yet almost nothing is known about them at sequence, structure or biochemical level. [src: alphafold_msa_annotation]

Top msa_depth = 1 entries come mainly from poorly characterised marine and soil bacteria (Oceanicoccus, Dwaynesavagella, CAILRJ01). Non-hypothetical entries at depth 1 include an RNA polymerase ω-subunit family protein and an FXSXX-COOH domain protein. The report calls both conserved structural components with no solved structure for these lineages. [src: alphafold_msa_annotation]

The report prioritises these proteins for experimental structure work. It argues that deep conservation makes them functionally important, unlike random hypotheticals that may be spurious ORFs or species-specific. A file, data/paradox_top1000.csv, ranks core genes with msa_depth = 1–9 for structural genomics consortia such as SGC and JCSG. The top candidates are cryo-EM or AlphaFold-guided targets. The report also proposes using MSA depth to separate tractable high-depth proteins from novel low-depth ones. [src: alphafold_msa_annotation]

Related reports reach similar priorities. Widespread dark gene families are called the highest-priority unknowns because they are conserved yet unannotated. Motility-related dark genes show the strongest cross-organism concordance, consistent with conserved but incompletely annotated chemotaxis machinery. [src: functional_dark_matter] The metal fitness atlas identifies 149 novel metal-biology candidates: gene families with conserved metal fitness phenotypes across ≥2 organisms but lacking full functional annotation. [src: metal_fitness_atlas] Essential-core genes are the best annotated, with 87% having known function. [src: conservation_vs_fitness] Costly+dispensable genes are 20% shorter (r=0.170) and 24pp less likely to have SEED annotations. [src: costly_dispensable_genes] See [[concepts/phylogenetic-breadth-and-pangenome-conservation-of-dark-genes]].

## Caveats and proposed tests

- The rho of 0.756 comes from the full 38M-pair dataset with no subgroup stratification. The report expects the correlation to differ between core and accessory genes and between organisms with narrow and broad annotation gaps. [src: alphafold_msa_annotation]
- In the dark-gene report, full confirmation of specific dark-gene-to-pathway-step assignments requires AlphaFold structure prediction or experimental enzymology. [src: functional_dark_matter]
- In kescience_alphafold, entries with MSA depth < 30 (about 9%) are low-confidence predictions, so structure-based analyses should filter by msa_depth. [src: pitfalls]
- In a related dark-gene report, the eggNOG breadth classification is non-discriminative. 99.9% of dark gene clusters map to universal root-level ortholog groups (OG) and get identical conservation scores. [src: functional_dark_matter]
- In another report, SEED/KEGG annotations cover only 56-79% of genes, and the unannotated fraction may have different functional profiles. [src: costly_dispensable_genes]
- The depth < 10 count is 415,733 in the bin table and 415,603 in the paradox census. The report gives both figures. [src: alphafold_msa_annotation]
- The report proposes running the depth–domain test separately for core, auxiliary and singleton clusters to see whether the gradient is steeper in one class. [src: alphafold_msa_annotation]
- The report notes that ESMFold does not use MSA depth, so it gives an orthogonal novelty signal. It proposes comparing ESM pLDDT with MSA depth to find proteins novel in sequence space but possibly foldable without homologs. [src: alphafold_msa_annotation]
- The report proposes mapping the 415K paradox clusters onto the GTDB phylogeny to find phyla and families with the most conserved-yet-novel proteins. [src: alphafold_msa_annotation]
- The report proposes joining the paradox list to kescience_fitnessbrowser fitness scores to find proteins essential in at least one condition. That would be experimental evidence of function without annotation. [src: alphafold_msa_annotation]

## Open Directions

- Stratify the depth–domain correlation by core, auxiliary and singleton class, to see whether the gradient is steeper in one class.
- Compare [[entities/esmfold]] pLDDT with AlphaFold MSA depth for the same clusters, to find proteins novel in sequence space but potentially foldable without homologs.
- Map the 415K paradox clusters onto the GTDB phylogeny, to find the phyla and families with the highest densities of conserved-yet-novel proteins.
- Join the paradox list to fitness scores, to give paradox proteins experimental evidence of function. See [[concepts/structure-fitness-integration-of-mutant-fitness-data-with-predicted-protein-structures]].
- Predict AlphaFold structures for the motility-related dark genes and check their MSA depth, to test the pathway-step assignments that lack confirmation.
