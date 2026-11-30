---
type: "Concept"
description: "Covers the loss of plant-derived sugar catabolism in host-associated Pseudomonas lineages relative to free-living/plant-associated ones, and the retention of amino acid and organic acid pathways; stops short of within-infection evolution beyond the cited comparisons."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/discoveries.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Host-adaptation pathway loss in Pseudomonas carbon catabolism

Host-adapted Pseudomonas lineages lost plant-derived sugar catabolism but kept amino acid and organic acid pathways. The genome-scale evidence comes from one report, pseudomonas_carbon_ecology, and a digest of it, and it supports this strongly. [src: discoveries, pseudomonas_carbon_ecology] The lung-genome results from cf_formulation_design point the same way. [src: cf_formulation_design] Most of the interpretation (host adaptation, release from selection) is the reports' explanation, not a direct test. [src: pseudomonas_carbon_ecology] The page covers [[entities/pseudomonas-aeruginosa]] and its relatives, using [[entities/gapmind]] pathway predictions.

## Literature Context

The candidate papers are only partly relevant to the hub's claim, which is a genus-wide comparison of predicted sugar pathway loss. Two of them address how *Pseudomonas aeruginosa* carbon metabolism changes in host settings. The other two concern *P. putida*, and neither bears on host adaptation.

A study of long-term cystic fibrosis (CF) airway colonization followed three *P. aeruginosa* lineages coevolving in the same environment. The authors report that central metabolic pathways were restructured at the cost of versatility. They describe a converged slow-growth phenotype, auxotrophy, tailored carbon source assimilation from CF sputum, reduced arginine and pyruvate fermentation, and increased oxygen requirements [PMID 29636437](https://pubmed.ncbi.nlm.nih.gov/29636437/). Comparative genomics showed diverse mutational patterns under this phenotypic convergence. The paper is an abstract-level source, so I cannot give its sample details. It supports the idea that host-associated metabolism narrows, but it describes within-host evolution, not ancestral lineage loss.

A transcriptome study grew strain UCBPP-PA14 in whole blood from eight trauma patients and seven healthy volunteers. Expression of 285 genes differed. Carbon metabolism genes rose, especially malonate utilization and mannitol uptake, and genes for amino acid uptake and metabolism fell [PMID 31086830](https://pubmed.ncbi.nlm.nih.gov/31086830/). This is a small in vitro expression study of one strain. It is relevant in two ways. Reduced amino acid gene expression in blood does not conflict with the hub's near-universal amino acid pathway retention, because retention of a pathway is a genomic property and expression is a different measure. Mannitol uptake induction in blood is also notable beside the hub's finding that the mannitol pathway is present in 25.9% of the *P. aeruginosa* group versus 77.5% of the *P. fluorescens* group. The hub's pathway predictions are not contradicted by this, because a minority of the group retains the pathway and the paper tests one strain.

The corpus's findings are therefore consistent with the literature in direction but extend it in scale and level. The hub reports GapMind predictions across 433 species (12,732 genomes), with 43 of 62 pathways significantly different between 7 *Pseudomonas* s.s. species and 189 *Pseudomonas_E* species. It suggests that much of the metabolic loss attributed to infection reflects ancestral streamlining. The CF work documents loss of versatility arising during colonization [PMID 29636437](https://pubmed.ncbi.nlm.nih.gov/29636437/). The two views could both hold, with ancestral sugar loss and further within-host specialization acting at different timescales. This combination is untested, and the hub's open direction of comparing early and late infection isolates with environmental isolates would address it. The *P. putida* papers [PMID 23409067](https://pubmed.ncbi.nlm.nih.gov/23409067/) and [PMID 39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) concern solvent tolerance and electrogenic glucose conversion. They offer no evidence on host adaptation or pathway loss, so I do not use them to support or challenge the hub.

## Sugar pathway loss in the P. aeruginosa group

The report compared 433 Pseudomonas species (12,732 genomes) using GapMind carbon pathway predictions. It found near-complete loss of plant-derived sugar catabolism in the P. aeruginosa group relative to the P. fluorescens/putida group. [src: discoveries, pseudomonas_carbon_ecology] Using species with at least 5 genomes (7 Pseudomonas s.s. and 189 Pseudomonas_E species), [[entities/mann-whitney-u-test|Mann-Whitney U tests]] with Benjamini-Hochberg false discovery rate (FDR) correction found 43 of 62 pathways significantly different (q < 0.05). [src: pseudomonas_carbon_ecology, discoveries] The report rates its hypothesis of pathway loss in host-associated clades "strongly supported". [src: pseudomonas_carbon_ecology]

All 7 pathways that differ by more than 50 percentage points (pp) involve plant-derived sugars or sugar alcohols. These are absent from P. aeruginosa but common in the P. fluorescens group. Differences exceed 50 pp for 7 pathways and 10 pp for 15 pathways. The principal component analysis (PCA) axis that explains most variation in species pathway profiles separates Pseudomonas s.s. from Pseudomonas_E, driven by this sugar loss. Mean carbon pathway richness is 56.1 in the P. fluorescens/putida group and about 50 in P. aeruginosa. [src: pseudomonas_carbon_ecology]

| Pathway | P. aeruginosa group | P. fluorescens group | Difference |
|---|---|---|---|
| Xylose | 0.0% | 74.4% | +74.4 pp [src: pseudomonas_carbon_ecology] |
| Ribose | 27.9% | 92.0% | +64.2 pp [src: pseudomonas_carbon_ecology] |
| Arabinose | 0.0% | 62.6% | +62.6 pp [src: pseudomonas_carbon_ecology] |
| Galacturonate | 28.6% | 88.4% | +59.8 pp [src: pseudomonas_carbon_ecology] |
| Myo-inositol | 0.0% | 58.8% | +58.8 pp [src: pseudomonas_carbon_ecology] |
| Mannitol | 25.9% | 77.5% | +51.6 pp [src: pseudomonas_carbon_ecology] |
| Sorbitol | 25.9% | 77.4% | +51.5 pp [src: pseudomonas_carbon_ecology] |

The digest of the same work lists the largest effects as xylose (+74 pp), ribose (+64 pp), arabinose (+63 pp), galacturonate (+60 pp) and myo-inositol (+59 pp). [src: discoveries] The report describes xylose, arabinose and myo-inositol as near-completely lost (0% vs. 59-74%). It describes ribose, galacturonate, mannitol and sorbitol as dramatically reduced. [src: pseudomonas_carbon_ecology]

## What is retained

Amino acid catabolism (arginine, histidine, serine, glutamate) and core organic acid pathways (citrate, succinate, pyruvate) stay near-universal (>99%) in both subgenera. [src: pseudomonas_carbon_ecology] The digest gives >99.5% for amino acid catabolism in both groups. [src: discoveries] Arginine, histidine, serine and glutamate pathways remain >99.5% complete in P. aeruginosa. Nineteen carbon pathways did not differ significantly between subgenera. A "shared core" of conserved central carbon pathways includes acetate, pyruvate, fructose, L-lactate, D-lactate, glycerol, alanine, sucrose, 2-oxoglutarate, propionate, phenylacetate, deoxyribonate and glucose-6-phosphate. [src: pseudomonas_carbon_ecology]

Rhamnose and fucose are a null result. They were more complete in P. aeruginosa than in the P. fluorescens group, but the difference was not significant after FDR correction. The report suggests this may reflect rhamnolipid use as virulence factors. [src: pseudomonas_carbon_ecology]

## Lung genomes

Among 1,796 lung P. aeruginosa genomes, amino acid catabolic pathways were 97.4% conserved in mean completeness. All 15 PROTECT strain groups kept the same core amino acid pathways at 97%+ conservation. Amino acid pathways did not differ between ExoU+ and ExoS+ strains: GapMind score differences were <0.03 on a 1–5 scale, with zero FDR-significant pathways. CF-derived and non-CF lung isolates differed in 6 pathways, all sugar-related, and in no amino acid pathway. The report also found that lung genomes lose sorbitol, mannitol and gluconate pathways while amino acid catabolism stays invariant. [src: cf_formulation_design] See [[concepts/pathogen-metabolic-adaptation-in-the-lung-and-stability-of-competition-targets]].

## Interpretation

The reports offer these explanations, which are not directly tested here.

- The lost pathways serve plant cell wall and rhizosphere carbon cycling. The report reads their loss as release from selection for plant-associated metabolism during the move to animal hosts. [src: pseudomonas_carbon_ecology]
- P. aeruginosa keeps amino acid catabolism for growth in hosts, such as on [[entities/cystic-fibrosis-sputum|cystic fibrosis (CF) sputum]] amino acids, and loses plant-carbon degradation it no longer needs. [src: pseudomonas_carbon_ecology]
- The lung-genome report calls this metabolic streamlining under relaxed selection in amino acid-rich sputum. [src: cf_formulation_design]
- The sugar losses are conserved at the species level, not strain-specific. [src: pseudomonas_carbon_ecology]
- Much of the "loss" seen in infection therefore likely reflects ancestral streamlining of the lineage. The pathways were already absent across thousands of isolates. [src: pseudomonas_carbon_ecology]

The genome-scale results quantify the pattern across the genus, not adaptation within one species during infection. [src: pseudomonas_carbon_ecology]

A related, separate result from other reports bears on the contrast. Carbon utilization pathways were 24.3% latent versus 6.5% for amino acid biosynthesis, which the report interprets as distinct selective pressures. It predicts that organisms in nutrient-rich environments lose carbon-pathway genes disproportionately, while amino acid biosynthesis genes stay under stronger purifying selection. [src: metabolic_capability_dependency] This is a prediction, not a test of Pseudomonas. A different report suggests carbon pathways show smaller core-versus-all completeness gaps, perhaps because their genes are universally present or absent. [src: pathway_capability_dependency]

## Open Directions

- Test the ancestral-streamlining claim by mapping sugar pathway loss onto a Pseudomonas phylogeny. This would show whether losses occur once at the base of the P. aeruginosa group or repeatedly.
- Compare clinical and environmental P. aeruginosa isolates for the pathways at 25–29% completeness (ribose, galacturonate, mannitol, sorbitol). This would show whether the partial retention reflects within-species variation.
- Check whether rhamnose and fucose completeness differs with a larger sample or finer pathway scoring. This would settle the non-significant rhamnolipid-linked trend.
- Run the same subgenus comparison on other host-associated and free-living genera. This would test the nutrient-rich-environment prediction beyond Pseudomonas.
