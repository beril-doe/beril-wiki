---
type: "Concept"
description: "Whether the distribution of prophage functional modules across bacterial species tracks environment after host phylogeny and genome size are accounted for; stops at the lineage level, which is a separate concept."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/ecotype_analysis__REPORT.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Environmental structuring of prophage gene modules beyond host phylogeny

This page asks whether prophage functional modules vary with environment across bacterial species after host phylogeny and genome size are accounted for. The main evidence is one report, prophage_ecology, which finds environment effects beyond phylogeny and genome size for a subset of modules. [src: prophage_ecology] Other reports, on resistance, metal genes and storage polymers, ask the same confounder question about other traits and give context. Several caveats limit how the prophage result should be read.

## Literature Context

The candidate papers give indirect context for the hub's question. None of them tests module-level prophage composition against environment while controlling for host phylogeny. A host-centric analysis of 5821 complete bacterial genomes built a life-history space defined mainly by genome size, metabolic capacity and growth rate potential. Prophage burden formed a continuous gradient across that space, and virulent phage association correlated positively with prophage burden [PMID 42372072](https://pubmed.ncbi.nlm.nih.gov/42372072/). That abstract shows host traits are relevant to prophage carriage. It does not compare host traits with environment, and it does not test whether genome size confounds environmental effects. It also reports enrichment of resource-acquisition modules, a functional-trait view that is loosely parallel to the hub's module-level framing [PMID 42372072](https://pubmed.ncbi.nlm.nih.gov/42372072/).

Two habitat-specific studies point to environment-dependent prophage ecology. In the gut symbiont Lactobacillus reuteri, nearly all human- and rodent-derived strains carried active prophages, but fewer than half of the tested porcine strains did. The authors suggest host-specific lineages differ in the role phages play [PMID 31676478](https://pubmed.ncbi.nlm.nih.gov/31676478/). The same work found prophage carriage costly in conventional mice but advantageous in gnotobiotic mice, where it killed a sensitive competitor. This is a single-species model with strain 6475 as the main system [PMID 31676478](https://pubmed.ncbi.nlm.nih.gov/31676478/). In the North Pacific Subtropical Gyre, viral marker genes suggested lysogeny was more prevalent at mesopelagic depths than in surface waters. Mesopelagic phages also differed from surface phages in gene content and putative life histories [PMID 29184020](https://pubmed.ncbi.nlm.nih.gov/29184020/). That is a time-series survey at one ocean site.

The hub's finding that prophage modules track environment after accounting for host phylogeny and genome size is consistent in direction with this literature. Habitat and host context relate to prophage presence and lifestyle in the gut [PMID 31676478](https://pubmed.ncbi.nlm.nih.gov/31676478/) and in the ocean [PMID 29184020](https://pubmed.ncbi.nlm.nih.gov/29184020/). Host genome-scale traits also matter [PMID 42372072](https://pubmed.ncbi.nlm.nih.gov/42372072/). The ranking the report gives (genome size, then environment, then phylogeny) comes from its own PERMANOVA on an n=1,773 species subsample with 99 permutations. The candidate abstracts neither support nor contradict it.

The corpus extends the literature in three ways. First, it resolves prophage content into functional modules: head morphogenesis, tail and anti-defense. Second, it reports enrichment of these modules in human-associated and clinical environments in a constrained null model across 18,031 species. The cited papers do not address anti-defense modules, and they do not test human-associated enrichment at this scale, so these results are novel relative to the candidates. Third, the report's interpretation, that human-associated bacteria face stronger phage selection and retain complete machinery, is untested. The L. reuteri work shows prophage carriage can carry both costs and competitive benefits in the gut [PMID 31676478](https://pubmed.ncbi.nlm.nih.gov/31676478/). That fits a selection-based reading but does not establish it. Finally, the Open Directions calls for a full-species-set PERMANOVA and finer taxonomic strata. These checks remain needed, because no candidate paper addresses them.

## Prophage modules: environment beyond phylogeny

The prophage_ecology report claims the first systematic module-level analysis of prophage architecture across >27,000 bacterial species and 10 environment categories. It rejects the hypothesis that phylogeny alone explains prophage distribution. Environment affected module composition beyond phylogeny, with PERMANOVA (permutational multivariate analysis of variance) F=30.04 against F=6.17 for phylogeny, both p=0.01. See [[entities/permanova]]. The test used Bray-Curtis distances on a subsample of 1,773 species with 99 permutations. Environment had 10 groups and F=30.04. Host family had 294 groups and F=6.17. Genome size quartile had F=212.99 with 4 groups. The report ranks genome size as the dominant predictor, with rho=0.717 for prophage cluster count, followed by environment and then phylogeny. [src: prophage_ecology]

Within each genome size quartile, Kruskal-Wallis tests still found an environmental effect on prophage module count (all p < 6.5e-78). The report reads this as excluding a genome size artifact. In 2,008 species with at least 5 embedded genomes, niche breadth and prophage module count had a partial Spearman correlation of rho=0.468 (p=8.41e-110) after controlling for genome size. [src: prophage_ecology] See [[entities/alphaearth-environmental-embeddings]].

## Which modules carry the signal

The signal is concentrated in some modules. Ubiquitous modules A, D and F vary little with environment, while structurally variable modules B, C and G carry the environmental signal. Modules A, D and F were all at least 99% prevalent in the top 15 of 142 GTDB phyla. See [[entities/gtdb]]. Module B (head morphogenesis) occurs in 56.1% of species. Module C (tail) occurs in 55.6%. Module G (anti-defense) occurs in 64.3%. Chi-squared tests found significant environment associations for B_head (chi2=1,051, p=1.72e-220), C_tail (chi2=1,749, p≈0) and G_anti_defense (chi2=818, p=2.58e-170). [src: prophage_ecology]

Prevalence also varies with lineage and environment:
- Module B ranged from 10.2% in Thermoplasmatota to 81% in human_associated species. [src: prophage_ecology]
- Module C ranged from 6.5% in Thermoplasmatota to 82% in food-associated species. [src: prophage_ecology]
- Module G ranged from 3.1% in Patescibacteria to 97.8% in Campylobacterota. [src: prophage_ecology]

Anti-defense is the most environmentally responsive module, with the strongest enrichment in human-associated environments and depletion in freshwater and animal-associated ones. [src: prophage_ecology] See [[concepts/prophage-anti-defense-genes-and-host-phage-arms-races]].

### Constrained null models

Constrained permutation null models, with 500 permutations preserving host family × genome size quartile strata across 18,031 species, identified 8 significant module × environment enrichments at FDR (false discovery rate) < 0.05. [src: prophage_ecology] The values below are log2 odds ratio (OR) and Z-score.

| Module | Environment | log2(OR) | Z | Direction |
|---|---|---|---|---|
| Tail | human_associated | 2.21 | 10.86 | Enriched [src: prophage_ecology] |
| Head Morphogenesis | human_associated | 1.98 | 10.00 | Enriched [src: prophage_ecology] |
| Anti-Defense | human_associated | 1.70 | 8.76 | Enriched [src: prophage_ecology] |
| Anti-Defense | human_clinical | 0.14 | 5.14 | Enriched [src: prophage_ecology] |
| Tail | human_clinical | 0.77 | 3.90 | Enriched [src: prophage_ecology] |
| Head Morphogenesis | human_clinical | 0.70 | 3.59 | Enriched [src: prophage_ecology] |
| Anti-Defense | freshwater | -0.74 | -4.74 | Depleted [src: prophage_ecology] |
| Anti-Defense | animal_associated | -0.24 | -8.77 | Depleted [src: prophage_ecology] |

Together these show that human-associated and clinical environments have higher prevalence of tail, head morphogenesis and anti-defense modules than freshwater, marine and animal-associated environments. This holds after controlling for host family composition and genome size. B_head_morphogenesis, C_tail and G_anti_defense were also significant in the NMDC correlation analyses. The report calls this consistent with Low et al. (2024), who found prophage cargo genes enriched in human-impacted environments. It also says that more than lysogeny rises in host-associated environments: structural completeness and anti-defense repertoire do too. The Piggyback-the-Winner framework predicts only higher lysogeny at high microbial densities in host-associated environments. [src: prophage_ecology]

The report offers an explanation: human-associated bacteria may face more intense phage-mediated selective pressure, which retains complete lytic machinery and counter-defense genes. [src: prophage_ecology] This is a suggestion, not a tested result.

The report also states that module-level and lineage-level ecology are decoupled. Modules show environment effects beyond phylogeny and lineages do not, which suggests modular exchange rather than whole-phage adaptation. [src: prophage_ecology] The lineage level is covered separately in [[concepts/environmental-specificity-of-prophage-terminase-lineages]].

## Caveats on the prophage result

The module counts are imprecise. The prophage_ecology classifier over-counts by design, because integrase, holin and endolysin terms also match non-phage bacterial genes such as host integrases and cell-wall lysins. The phage_defense_arsenal report adds that n_prophage_modules saturates at 7 for 35% of species and is not a specific prophage count. [src: phage_defense_arsenal] See [[concepts/annotation-based-prophage-detection-prevalence-and-domesticated-remnants]]. The PERMANOVA used a 99-permutation subsample, so its p=0.01 is the smallest value those permutations can give. [src: prophage_ecology]

## The same question for other traits

Other reports apply the same logic to other traits and agree in part.

- **AMR (antimicrobial resistance):** 20 of 141 families show within-family environment effects, which the report reads as ecology acting independently of phylogeny. [src: amr_environmental_resistome] This is a minority of families. See [[concepts/phylogenetic-confounding-of-environment-amr-associations]].
- **Metal genes:** metal-gene density tracks niche breadth after genome size is accounted for. Genome size explains 46.7% of β, and the association survives correction (p = 0.006). [src: comprehensive_metal_ecology] At genus level, broader metal resistance repertoires associate with broader ecological ranges beyond phylogeny. The report finds this robust to genome size, species richness, prevalence filtering, OTU (operational taxonomic unit) abundance filtering and all 13 environment categories. [src: microbeatlas_metal_ecology] See [[concepts/metal-resistance-repertoire-breadth-and-ecological-niche-breadth]].
- **PHB (polyhydroxybutyrate):** enrichment in high-variability environments persists in all four genome-size quartiles (fold enrichment 1.4–4.6x, all p < 1e-11). [src: phb_granule_ecology] This **contrasts** with niche breadth. The PHB–niche breadth association is largely explained by genome size (partial rho = -0.047). [src: phb_granule_ecology] The report notes that phylogenetically controlled analyses would strengthen the enrichment result. [src: phb_granule_ecology]
- **Defense:** a residual partial ρ = 0.30 remains after log-genome-size and phylum control. The report compares it to phylogenetic-signal strength typical of labile microbial traits. [src: phage_defense_arsenal]
- **Plant-associated genes:** enrichment is real but partly confounded by phylogeny. Whether genes cause plant association or are retained in plant-associated clades is unresolved. [src: plant_microbiome_ecotypes]
- **GC content:** in 108 species, 40 (37%) show isolation-source-associated GC variation after controlling for intra-species ANI (average nucleotide identity) clusters at FDR < 0.05. [src: gc_ecotype_ecology] The report generalises this to at least ~40% of well-sampled species. [src: gc_ecotype_ecology] See [[concepts/genome-gc-content-as-an-ecological-signal]].

## Tensions

- **Environment effects against a null for free-living status.** The prophage and other trait analyses find environment effects beyond phylogeny. [src: prophage_ecology, amr_environmental_resistome] The ecotype_analysis report found no significant difference in environment effects between free-living environmental and host-associated bacteria (p=0.66). [src: ecotype_analysis] A genome-level harmonized reanalysis confirmed the null (p=0.83). [src: ecotype_env_reanalysis] The tests ask different questions, so they do not directly conflict. The null concerns the free-living versus host-associated split, not particular modules.
- **Environment signal against genome size.** Genome size is the dominant predictor of prophage composition. [src: prophage_ecology] The environment signal survives stratification. [src: prophage_ecology] For PHB niche breadth, genome size explains the association. [src: phb_granule_ecology]

## Open Directions

- Re-run the module × environment test with a cleaner prophage call, such as one that excludes host integrases and cell-wall lysins. This would show whether the 8 enrichments survive the classifier over-counting.
- Raise the PERMANOVA permutations well above 99 on the full species set, to give finer p-values and effect-size comparisons between environment and phylogeny.
- Fit a phylogenetic logistic regression for modules B, C and G against environment, as the PHB report suggests for its own result.
- Test whether the human-associated enrichment holds in sampling-balanced subsets, since clinical sampling may bias it. See [[concepts/clinical-sampling-bias-in-environment-embedding-analyses]].
- Test the free-living versus host-associated contrast on module-level outcomes. The null so far covers environment effects overall.
