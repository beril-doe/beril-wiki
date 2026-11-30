---
type: "Organism"
description: "Opportunistic pathogen in which efflux-pump costs from PMF drain are compensated by metabolic rewiring."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
aliases: ["P. aeruginosa", "PA", "PS"]
---
# Pseudomonas aeruginosa

Pseudomonas aeruginosa (also written P. aeruginosa, PA, PS) is an opportunistic pathogen. Efflux-pump costs in it arise from proton motive force (PMF) drain and are rapidly compensated through metabolic rewiring, as the report cites Olivares Pacheco & Alvarez (2017). [src: amr_fitness_cost] Evidence comes from five project reports: [[summaries/amr_fitness_cost__REPORT]], [[summaries/cf_formulation_design__REPORT]], [[summaries/pseudomonas_carbon_ecology__REPORT]], [[summaries/amr_cofitness_networks__REPORT]] and [[summaries/essential_metabolome__REPORT]].

## Key facts

- Chronic infection with the species is the primary driver of lung function decline in cystic fibrosis (CF). [src: cf_formulation_design]
- It chronically colonizes the airways of most CF patients by early adulthood. [src: cf_formulation_design]
- Efflux-pump costs are metabolic and rapidly compensated through metabolic rewiring. [src: amr_fitness_cost] See [[entities/efflux-pumps]] and [[concepts/fitness-cost-of-antimicrobial-resistance-genes]].
- GapMind analysis found 18/18 amino acid pathways complete (100%) in Pseudomonas aeruginosa (PS). [src: essential_metabolome] PS, genome GCF_000006765.1, has 745 GapMind predictions and is present in the collection. [src: essential_metabolome]
- The P. aeruginosa genome is 6.58 Mb with 6,177 CDS, 2.5–3× larger than the commensal species in the formulation (2.1–2.7 Mb, 2,200–3,000 CDS). [src: cf_formulation_design]

## Metabolic adaptation to the lung

Established airway P. aeruginosa switches to amino acid catabolism as its primary carbon source, forms biofilms and becomes increasingly antibiotic-resistant. [src: cf_formulation_design] Genomes agree with this: sugar pathways are lost while amino acid pathways stay intact. [src: cf_formulation_design, pseudomonas_carbon_ecology] See [[concepts/pathogen-metabolic-adaptation-in-the-lung-and-stability-of-competition-targets]] and [[concepts/host-adaptation-pathway-loss-in-pseudomonas-carbon-catabolism]].

- Lung genomes lose sorbitol, mannitol and gluconate utilization, while amino acid catabolism stays invariant. [src: cf_formulation_design]
- Across 1,796 lung genomes, amino acid catabolic pathways are 97.4% conserved (mean completeness). [src: cf_formulation_design]
- The P. aeruginosa group shows near-complete loss of xylose, arabinose and myo-inositol catabolism (0% vs. 59-74% in the Pseudomonas fluorescens group). [src: pseudomonas_carbon_ecology]
- The same group has dramatic reductions in ribose, galacturonate, mannitol and sorbitol pathways. [src: pseudomonas_carbon_ecology]
- Arginine, histidine, serine and glutamate pathways remain >99.5% complete despite the loss of plant sugars. [src: pseudomonas_carbon_ecology]
- The report finds the sugar losses conserved at the species level, not strain-specific. This contrasts with the mosaic genome with strain-specific regions of plasticity described by Mathee et al. (2008). [src: pseudomonas_carbon_ecology]
- Literature cited in support: La Rosa et al. (2018) found convergent loss of carbon catabolism with retained amino acid utilization in CF lungs. [src: pseudomonas_carbon_ecology] Palmer et al. (2007) showed CF sputum is dominated by amino acids, especially aromatic ones. [src: pseudomonas_carbon_ecology] Flynn et al. (2016) showed reliance on amino acids and short-chain fatty acids from anaerobic mucin-fermenting bacteria. [src: pseudomonas_carbon_ecology] Rossi et al. (2021) documented progressive loss of metabolic versatility in chronic infection. [src: pseudomonas_carbon_ecology]
- Patient metatranscriptomics showed PA downregulating 170 of 207 measured pathways during acute exacerbation. [src: cf_formulation_design]

## Virulence genotypes (T3SS effectors)

The pangenome analysis covered 6,760 genomes, 5,199 with metadata, of which 1,796 were from lung/respiratory or CF sources. Effector typing of the type III secretion system (T3SS) covered 6,760 genomes, with environmental metadata for 4,769. ExoS carriage falls and ExoU carriage rises from CF patients to other sources. [src: cf_formulation_design]

| Source | ExoS+ | ExoU+ | Both | Genomes |
|---|---|---|---|---|
| CF patient | 94% | 5% | 0% | 291 [src: cf_formulation_design] |
| Lung/respiratory | 82% | 16% | 1% | 1,505 [src: cf_formulation_design] |
| Other clinical | 63% | 33% | 3% | 1,731 [src: cf_formulation_design] |
| Environmental | 62% | 35% | 1% | 370 [src: cf_formulation_design] |

The report detected hypervirulent exoS+/exoU+ co-expressing strains (described by Song et al. 2023) in 1.5% of genomes, concentrated in non-CF clinical settings. [src: cf_formulation_design]

## PROTECT isolates

The PROTECT collection includes 655 P. aeruginosa isolates. Among 651 PROTECT genomes, 47% carry exoS and 7% carry exoU. 45% are unannotated for T3SS effectors, an annotation coverage gap for GenomeDepot gene names. Genome sizes range from 6.1–7.4 Mb (24% gene content variation). The report suggests the extra genes are likely accessory functions that affect virulence and persistence, not amino acid growth rate. [src: cf_formulation_design] See [[entities/protect-genome-depot]].

## Caveats

- P. aeruginosa makes up 53% of all genomes (6,760/12,732) in the carbon-ecology dataset because of clinical importance. Many environmental species have <10 sequenced genomes, which affects the power of species-level comparisons. [src: pseudomonas_carbon_ecology] See [[concepts/clinical-and-human-associated-sampling-bias-in-genome-collections]].
- The 28 Fitness Browser organisms are lab-adapted, phylogenetically biased toward many Pseudomonas, and ecologically limited. [src: amr_cofitness_networks]
- In cofitness networks, a Pseudomonas efflux pump shares more cofitness partners with a beta-lactamase in the same Pseudomonas than with an efflux pump in Shewanella. [src: amr_cofitness_networks]
