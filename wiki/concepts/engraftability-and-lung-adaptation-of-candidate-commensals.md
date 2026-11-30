---
type: "Concept"
description: "Use of patient prevalence, transcriptional activity and pangenome isolation sources to judge whether commensals persist in the airway; stops at the metabolic design."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/discoveries.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Engraftability and lung adaptation of candidate commensals

This page covers how three kinds of evidence are used to judge whether candidate commensals persist in the airway: patient prevalence, transcriptional activity, and the isolation sources of pangenome genomes. In the cystic fibrosis (CF) formulation design report, the evidence favours [[entities/rothia-dentocariosa]] and [[entities/neisseria-mucosa]] as lung-adapted. Engraftability there is an inferred score, not a measured colonization outcome, and the lung metadata are sparse. [src: cf_formulation_design]

## Patient-derived engraftability score

The report wants formulation species that persist in the patient airway, and it calls this criterion engraftability. It used paired metagenomic (DNA abundance) and metatranscriptomic (RNA activity) data from 175 patient samples to find species that are both prevalent and metabolically active. It detected 134 species across those metagenomes. [src: cf_formulation_design]

The score is prevalence × log(activity ratio). The activity ratio is metaRS CPM / metaG CPM, which captures transcriptional engagement per unit DNA. Among inhibition-tested species, Neisseria mucosa has the highest score (1.595). Rothia dentocariosa (0.422) and Streptococcus salivarius (0.172) are also above the median. Patient prevalence is a proxy and not a direct measure of persistence after probiotic administration. [src: cf_formulation_design]

Patient metatranscriptomics also confirms commensal-specific PTS sugar transport expression in vivo in this study. [src: discoveries]

## Pangenome isolation sources as lung-adaptation evidence

The report queried NCBI environmental metadata for all pangenome genomes in its five formulation species. Of 21 lung/respiratory genomes identified, Rothia dentocariosa contributes 10 (38% of its species) and Neisseria mucosa contributes 5 (33%). The report therefore describes both as naturally lung-adapted, with 33–38% respiratory genomes. It also says they are naturally respiratory organisms and not gut commensals being repurposed. [src: cf_formulation_design] The cross-project digest restates the same figures for the KBase Data Lakehouse pangenome. [src: discoveries]

Core-species profiles (best inhibition; engraftability; pangenome genomes; amino acid pathway conservation; lung genomes):

- Neisseria mucosa: 88%; 1.595; 15 genomes (8 in PROTECT clade); 16/18 (18/18 in PROTECT clade); 5 (33%). [src: cf_formulation_design]
- Streptococcus salivarius: 98%; 0.172; 153 genomes; 18/18; 5 (4%). [src: cf_formulation_design]
- Rothia dentocariosa: 79%; 0.422; 29 genomes; 14/18; 10 (38%). [src: cf_formulation_design]

For the two anchor species, the patient-derived engraftability scores (N. mucosa 1.595, R. dentocariosa 0.422) and the pangenome respiratory shares (33% and 38%) both point toward lung association. [src: cf_formulation_design] The digest says they anchor the FDA-safe formulation because of highest inhibition, highest engraftability and lung tropism. [src: discoveries] The profiles above do not fully match "highest inhibition", since S. salivarius shows 98% best inhibition against 88% and 79%. [src: cf_formulation_design]

Lung-adapted [[entities/streptococcus-salivarius]] genomes show L-malate enrichment (+0.39 score) and sorbitol depletion (−0.82). The report suggests this is metabolic adaptation to the airway carbon landscape. S. salivarius BLIS K12 is described as having established respiratory probiotic credentials. [src: cf_formulation_design]

Literature is cited as context. Rigauts et al. (2022) showed Rothia mucilaginosa enrichment in healthy airways. Weyand (2017) reviewed Neisseria colonization models in the upper respiratory tract and noted N. mucosa's prevalence in oral tissue. The report treats these as ecological context for its N. mucosa engraftment assumptions. [src: cf_formulation_design]

## Counter-example: Micrococcus luteus

Micrococcus luteus was not detected in any patient metagenome, so its engraftability is zero. It has zero lung genomes in the pangenome, and its genomes are primarily skin/environmental. The report says it may face engraftment challenges despite its metabolic contribution. This produces a design tension: the species most important for metabolic coverage is the least likely to persist in the lung. [src: cf_formulation_design]

One response the report offers is a k=2 formulation of R. dentocariosa and N. mucosa. It reports combined 84% inhibition and 0.820 engraftability, which it describes as sacrificing niche coverage for colonization reliability. That engraftability is nearly 6× higher than the k=3 formulation's 0.140. [src: cf_formulation_design] See [[concepts/multi-criterion-design-of-protective-microbiome-formulations]] for the wider design trade-offs.

## Limits of the evidence

- Engraftability is inferred from prevalence and activity. It is not a direct measure of persistence after administration. [src: cf_formulation_design]
- Only 21 lung genomes across 5 species limit the lung-adaptation comparison. [src: cf_formulation_design]
- The 8-genome N. mucosa clade has only 1 respiratory genome. [src: cf_formulation_design]
- Isolation-source metadata are weak in general. In another project's bacterial genome dataset, isolation_source is missing for ~16% of genomes and ~30% map only to "other". [src: gc_ecotype_ecology]
- In a plant-microbiome project, pangenome isolation-source classification showed low concordance (11.7% Jaccard) with metagenomic rhizosphere detection. This shows the difficulty of inferring habitat from genomic metadata alone. [src: plant_microbiome_ecotypes]
- In the environment-embedding project, a coordinate-quality heuristic is called a rough first pass. The report recommends checking whether sources are homogeneous at real sites or diverse at institutions. [src: env_embedding_explorer]

## Related cases of isolation-source and engraftment evidence

In another project, Salmonella enterica metabolic clusters correlated strongly with clinical, food and environmental isolation sources (silhouette=0.89, k=6). [src: metabolic_capability_dependency] In the IBD phage-targeting work, a confound-free engraftment-pathobiont stopping criterion (≥ 3 of 6) was met at cohort level by 5/5 tested. Its Tier-B candidates lack direct engraftment or strain-adaptation evidence. Clostridium scindens is Crohn's disease (CD)-enriched there because it is more prevalent in the IBD-cohort source studies than in the healthy-cohort ones. [src: ibd_phage_targeting] Pseudomonas carbon-ecology work cites La Rosa et al. (2018), who found convergent loss of carbon catabolism with retained amino acid utilization in CF lungs. [src: pseudomonas_carbon_ecology]

## Open Directions

- Test engraftability directly. Compare post-administration airway sampling with the prevalence × log(activity ratio) score, which would close the proxy gap.
- Expand lung metadata. Add respiratory annotations to pangenome genomes beyond the 21 now found, so species comparisons are less sparse.
- Check respiratory isolation-source labels for institutional artifacts, using the homogeneous-versus-diverse source check the env-embedding report proposes.
- Look for lung-adapted species that cover Micrococcus luteus metabolic functions, to ease the coverage versus persistence tension.
