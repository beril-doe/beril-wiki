---
type: "Concept"
description: "How many non-pathway genes (cofactor, respiration, iron, regulators) a substrate-specific catabolism requires, and how co-fitness assigns them to subsystems; stops at the aromatic case in one organism."
sources: ["summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/amr_cofitness_networks__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/discoveries.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/pitfalls.md", "summaries/respiratory_chain_wiring__REPORT.md"]
---
# Support-gene networks around catabolic pathways

In the best-studied case, quinate catabolism in [[entities/acinetobacter-baylyi-adp1]] (ADP1), aromatic catabolism needs many genes beyond the pathway enzymes. The 51 quinate-specific genes form a metabolic dependency network around the [[entities/ketoadipate-pathway]]. Co-fitness, which groups genes by correlated growth phenotypes, assigns most of them to subsystems. The evidence comes from one organism and an 8-condition growth matrix. Some Complex I assignments may reflect indirect connections. [src: aromatic_catabolism_network]

## Literature Context

The candidate papers establish the pathway core that the hub's support network surrounds, but they do not address the support genes themselves. The β-ketoadipate pathway is described as a route that funnels protocatechuate and catechol into succinyl-CoA and acetyl-CoA, and it is well characterized in bacteria but less so in fungi [PMID 37399977](https://pubmed.ncbi.nlm.nih.gov/37399977/). A genomic survey of 13 lignin-oxidising bacteria found that ten of the eleven genomes with aromatic degradation clusters contain the central β-ketoadipate pathway, which makes it the most common route for aromatic metabolism in lignin-degrading bacteria [PMID 32088760](https://pubmed.ncbi.nlm.nih.gov/32088760/). In Sinorhizobium meliloti, protocatechuate catabolism genes sit in two transcriptional units, pcaDCHGB and pcaIJF. They are controlled by the LysR-type regulator PcaQ and the IclR-type regulator PcaR [PMID 16885292](https://pubmed.ncbi.nlm.nih.gov/16885292/). In Rhodococcus opacus, knockouts confirmed two degradation routes of the pathway for five aromatic compounds [PMID 30059786](https://pubmed.ncbi.nlm.nih.gov/30059786/).

Several papers hint at wider dependencies beyond the core enzymes. In Aspergillus niger, deletion of NRRL3_00837 abolished growth on protocatechuic acid, yet the recombinant protein did not affect the in vitro conversion to β-ketoadipate, so its function is unknown [PMID 37399977](https://pubmed.ncbi.nlm.nih.gov/37399977/). This is a fungal precedent for a required non-pathway gene. In adaptively evolved R. opacus, mutations in several redox-related genes were shared across mutants. One mutant had 56% lower superoxide dismutase activity than wild type, which suggests that redox reactions matter for aromatic utilization [PMID 30059786](https://pubmed.ncbi.nlm.nih.gov/30059786/). In Pseudomonas putida KT2440 grown on vanillin, 662 proteins changed in abundance versus glucose. These included enzymes of the β-ketoadipate pathway and central energy metabolism, which is proteome-level evidence of broad rewiring [PMID 25026441](https://pubmed.ncbi.nlm.nih.gov/25026441/). Benzoate-grown P. aeruginosa also showed metabolic reconfiguration relative to glucose [PMID 35276454](https://pubmed.ncbi.nlm.nih.gov/35276454/). These are abundance or expression measurements, not fitness measurements.

Against this background, the corpus's central finding is that 51 quinate-specific genes surround the 8 core pathway genes in Acinetobacter baylyi ADP1. Co-fitness assigns 44 of the 51 to Complex I, the aromatic pathway, iron acquisition, PQQ biosynthesis and regulators. This **extends** the literature. The regulator category is consistent with the pca regulators in S. meliloti [PMID 16885292](https://pubmed.ncbi.nlm.nih.gov/16885292/). The redox and energy-metabolism emphasis, with Complex I as the largest group at 21 genes, is consistent in direction with the redox signals in R. opacus [PMID 30059786](https://pubmed.ncbi.nlm.nih.gov/30059786/) and the energy-metabolism changes in P. putida [PMID 25026441](https://pubmed.ncbi.nlm.nih.gov/25026441/). The corpus's genome-wide, fitness-based quantification of the support genes, including the 7:1 support-to-pathway ratio, has no counterpart among these candidates, so it is novel here. The candidates give no evidence on the PQQ or iron dependencies, and none tests the proposed high-NADH-flux interpretation.

The corpus's own limits remain. The evidence comes from one organism, one substrate and a matrix of only 8 conditions. The 7:1 ratio therefore cannot be called general on the basis of these papers, which span other species and use different methods.

## The size of the support requirement

The report finds that ADP1 aromatic catabolism requires 51 genes, over 8× the core pathway, organized into 4 biochemically rational subsystems. It also states that the support requirement exceeds the pathway itself by 7:1. [src: aromatic_catabolism_network] The discoveries digest gives the same ratio: the pathway has 8 core genes, 51 genes in total show quinate-specific growth defects, and it calls this a 7:1 support-to-pathway ratio. [src: discoveries] The "over 8×" and "7:1" figures are not the same ratio. The first compares 51 genes with the core pathway. [src: aromatic_catabolism_network] The second is described as a support-to-pathway ratio. [src: aromatic_catabolism_network, discoveries] The claims do not reconcile them. See the Tensions section. The report claims the first whole-genome quantification of the PQQ and iron dependencies. [src: aromatic_catabolism_network]

## Subsystems assigned by co-fitness

Co-fitness assigns 44 of the 51 genes (86%) to four functional subsystems plus transcriptional regulators. Seven genes stay unassigned because they have low co-fitness with every subsystem. [src: aromatic_catabolism_network]

| Subsystem | Genes | Role |
|---|---|---|
| Aromatic pathway | 8 | quinate → protocatechuate → β-ketoadipate → TCA (tricarboxylic acid) cycle [src: aromatic_catabolism_network] |
| Complex I | 21 | NADH (reduced nicotinamide adenine dinucleotide) reoxidation, because the TCA cycle generates excess NADH from aromatic catabolism [src: aromatic_catabolism_network, discoveries] |
| Iron acquisition | 7 | Fe²⁺ supply for ring cleavage by protocatechuate 3,4-dioxygenase [src: aromatic_catabolism_network, discoveries] |
| PQQ biosynthesis | 2 | PQQ (pyrroloquinoline quinone) cofactor for quinoprotein quinate dehydrogenase [src: aromatic_catabolism_network, discoveries] |
| Regulation | 6 | transcriptional control of aromatic degradation operons [src: aromatic_catabolism_network] |

The cofactor needs follow from the enzymes. Quinate dehydrogenase (quiA) is a PQQ-dependent quinoprotein, which explains the pqqC and pqqD genes. See [[entities/pyrroloquinoline-quinone-biosynthesis]]. Protocatechuate 3,4-dioxygenase (pcaGH) is a non-heme Fe²⁺-dependent ring-cleavage enzyme. Its iron requirement explains 7 genes for siderophore biosynthesis, ExbD/TolR transport, a ferrichrome receptor and a TonB-dependent receptor. See [[entities/protocatechuate-3-4-dioxygenase]]. The report also finds that PQQ genes have quinate-specific growth phenotypes, which extends an earlier transcriptomic observation to function. [src: aromatic_catabolism_network]

### Complex I dominates

Complex I accounts for 21 of the 51 genes (41%). This makes it the dominant support requirement and NADH reoxidation the largest dependency. [src: aromatic_catabolism_network] The report reads the network as a "high-NADH-flux bottleneck network" rather than one specific to aromatic chemistry. [src: discoveries] This is an interpretation. The report proposes testing it directly with more conditions. [src: aromatic_catabolism_network] See [[entities/respiratory-complex-i-nadh-ubiquinone-oxidoreductase]].

## How well co-fitness works here

Within-category co-fitness is dramatically higher than between-category co-fitness. The Complex I mean r is 0.992 and the aromatic pathway r is 0.961. The report reads r = 0.992 as essentially identical phenotypic profiles, consistent with single-operon co-regulation. [src: aromatic_catabolism_network]

Co-fitness assigned 16 of 23 genes initially categorized as Other or Unknown to support subsystems, at medium or high confidence. It recovered pcaC, which keyword matching had miscategorized. [src: aromatic_catabolism_network] The pitfalls digest gives r=0.978 with the aromatic pathway for pcaC. [src: pitfalls] Two DUF-domain proteins, ACIAD3137 and ACIAD2176, correlate at r > 0.98 with Complex I genes. They are candidate accessory factors. See [[entities/aciad3137-and-aciad2176]]. The report proposes protein-protein interaction studies or Complex I co-purification to test whether they are physical accessory factors or indirect regulatory connections. [src: aromatic_catabolism_network]

## Caveats

- The analysis uses only 8 conditions, giving 8-dimensional growth vectors, which limits the resolution of gene-gene correlations. [src: aromatic_catabolism_network] The matrix has about 5 independent dimensions. [src: aromatic_catabolism_network] More conditions would sharpen the subsystem boundaries. [src: aromatic_catabolism_network]
- The 11 Complex I co-fitness assignments beyond the core nuo operon rest on phenotypic correlation alone. Some may be indirect connections rather than physical association. [src: aromatic_catabolism_network]
- A related caution comes from the antimicrobial resistance (AMR) networks. At |r| > 0.3 they average 233 genes and include many weak associations, so confirmation at |r| > 0.4 is needed. [src: amr_cofitness_networks]
- This is a single-organism result. The report says its P. putida aromatic fitness data align with published knowledge of Pseudomonas aromatic catabolism. [src: respiratory_chain_wiring]

## Tensions

- The report states that 51 genes are over 8× the core pathway. [src: aromatic_catabolism_network] It also states that the support requirement exceeds the pathway by 7:1. [src: aromatic_catabolism_network] The discoveries digest describes 8 core genes and 51 total genes as a 7:1 support-to-pathway ratio. [src: discoveries] The claims do not explain how these two ratios relate.

## Related observations

Not every broadly significant gene is a catabolic support gene. In FW300-N2E3, the top 18 fitness genes are significant across all 21 metabolite conditions. They encode amino acid biosynthesis rather than substrate-specific catabolism. [src: fw300_metabolic_consistency] In an ENIGMA model, condition-specific catabolic genes (ribose transporter, protocatechuate cycloisomerase, AraC regulators) are the key predictors of substrate utilization. [src: genotype_to_phenotype_enigma] For butanediol in ADP1, the top specific genes encode 2,3-butanediol dehydrogenase and E2 acetyltransferase. [src: adp1_deletion_phenotypes] The ADP1 triple-essentiality report finds aromatic degradation the main source of flux balance analysis (FBA) discordance, with an odds ratio (OR) of 9.7 for aromatic catabolism genes. The report attributes this to environmental assumptions in the model, such as the lack of aromatic substrates, rather than to network topology. [src: adp1_triple_essentiality] ACIAD3522's acetate-lethality and FMN cofactor suggest a role in acetate catabolism that deserves further investigation. [src: respiratory_chain_wiring]

## Open Directions

- Grow ADP1 on benzoate, catechol and vanillate, with iron limitation and respiratory inhibitors. This would sharpen the subsystem boundaries and test the NADH-flux hypothesis directly. [src: aromatic_catabolism_network]
- Test ACIAD3137 and ACIAD2176 by protein-protein interaction or Complex I co-purification. This would separate physical accessory factors from indirect regulatory connections. [src: aromatic_catabolism_network]
- Repeat the support-gene census in other aromatic degraders, such as [[entities/pseudomonas-putida]], to check whether the support-gene counts and the Complex I share generalise beyond one organism.
- Apply a stricter correlation threshold (|r| > 0.4) to the assignments, as the AMR networks require. [src: amr_cofitness_networks]
- Recompute the support-to-pathway ratio from the gene lists to settle which of the two stated ratios applies.
