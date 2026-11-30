---
type: "Concept"
description: "Whether strains within a species cluster into AMR-profile ecotypes and whether these track environment, host or isolation source, including metadata limits."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/ecotype_analysis__REPORT.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md"]
---
# AMR ecotypes and environmental association

This page asks whether strains within a species split into antimicrobial resistance (AMR) profile ecotypes, and whether those ecotypes track environment, host or isolation source. Evidence is mixed. Clustering finds ecotypes in a minority of species, and species-level environment contrasts are significant. Direct tests of ecotype versus environment are underpowered by sparse metadata. [src: amr_strain_variation]

## Literature Context

Several candidate papers bear on whether within-species lineages carry distinct genomic profiles tied to host, source or niche. The strongest is an ecological genomics study of *Escherichia coli* from diverse hosts and environments. It used comparative genomics and parallelised pangenome-wide association studies (900 experiments), and it challenges the "everything is everywhere" idea. It reports adaptive genomic signatures associated with host species, physiology and ecology, and it links these to the emergence of antimicrobial resistance [PMID 41408707](https://pubmed.ncbi.nlm.nih.gov/41408707/). In *Listeria monocytogenes*, hypervirulent clones such as CC1 were strongly associated with dairy products. Hypovirulent clones (CC9, CC121) were associated with meat products and showed a higher prevalence of stress resistance and benzalkonium chloride tolerance genes [PMID 31171794](https://pubmed.ncbi.nlm.nih.gov/31171794/). Smaller or descriptive studies point the same way. Elephant isolates of *Streptococcus agalactiae* (24 isolates from three German zoos) diverged from isolates of other hosts and clustered by zoo and MLST profile, with several genes found only in the elephant host [PMID 40906522](https://pubmed.ncbi.nlm.nih.gov/40906522/). A *Campylobacter lari* collection of 158 isolates from human, food, animal, waterbird and environmental sources showed high genetic diversity, but its abstract reports no source-specific AMR clustering [PMID 36354326](https://pubmed.ncbi.nlm.nih.gov/36354326/). In *Weissella* (347 genomes), most genomes lacked detectable AMR or virulence genes, so ecotype structure in AMR would be hard to resolve there [PMID 42439591](https://pubmed.ncbi.nlm.nih.gov/42439591/).

At the community level, antibiotic exposure selects for resistant bacteria and increases opportunities for horizontal gene transfer in the gut [PMID 25271726](https://pubmed.ncbi.nlm.nih.gov/25271726/). In coastal ecosystems, resistome assembly differs by niche: horizontal gene transfer dominated in water, and vertically inherited ARGs dominated in sediments [PMID 43014933](https://pubmed.ncbi.nlm.nih.gov/43014933/). In a lake food web, anthropogenic disturbance was generally associated with higher ARG and VFG abundance and diversity [PMID 42722277](https://pubmed.ncbi.nlm.nih.gov/42722277/). These are metagenomic studies of environmental niches, not strain-level ecotype tests.

The corpus finding that 190 of 974 eligible species (19.5%) form at least 2 AMR ecotypes is consistent with the general view that lineages within a species differ in accessory content in ways linked to niche. The *E. coli*, *Listeria* and *S. agalactiae* papers support that view [PMID 41408707](https://pubmed.ncbi.nlm.nih.gov/41408707/), [PMID 31171794](https://pubmed.ncbi.nlm.nih.gov/31171794/), [PMID 40906522](https://pubmed.ncbi.nlm.nih.gov/40906522/). The corpus's own environment test is underpowered. Only 2 species were testable, and 52.7% of genomes lack a classifiable isolation source. So the corpus does not confirm or contradict these studies on ecotype–environment linkage. The visual structuring in the *K. pneumoniae*, *S. aureus* and *S. enterica* UMAP plots is only suggestive. The species-level result is that host-associated species carry more AMR genes per genome. It fits the disturbance-linked and host-niche patterns in the environmental studies, though those use different data and scales [PMID 42722277](https://pubmed.ncbi.nlm.nih.gov/42722277/). The corpus's pan-species ecotype screen with UMAP and DBSCAN is not matched by any candidate paper, so that approach is novel relative to this evidence. Single-species pangenome-wide association, as in *E. coli*, suggests a route to testing associations once metadata are curated.

## AMR ecotypes within species

Of 974 species with at least 15 genomes, 190 (19.5%) form at least 2 distinct AMR ecotypes. The method was UMAP (uniform manifold approximation and projection) plus DBSCAN clustering of AMR Jaccard distances. The median silhouette score was 0.620, which the report reads as good cluster quality. The report calls this consistent with the clinical/community-associated split in Klebsiella pneumoniae, citing Holt et al. 2015, where lineages differed in AMR and virulence profiles across ecological niches. [src: amr_strain_variation]

Escherichia coli was left out of the case studies because it exceeds the 500-genome computational cap. [src: amr_strain_variation] In a separate project on metabolic clusters, Salmonella enterica showed the strongest ecotype structure (silhouette=0.89, k=6). Its clusters correlated strongly with clinical, food and environmental isolation sources. [src: metabolic_capability_dependency]

## Do ecotypes track environment?

At the species level, environment tracks AMR burden. Host-associated species carry more AMR genes per genome than terrestrial or aquatic species under two classifiers (Kruskal-Wallis, p < 0.05). Both classifiers agree that human-clinical isolates have the highest burden. [src: amr_strain_variation] Species dominated by clinical strains have 4.4× more AMR than species dominated by environmental strains. This is not simply phylogeny: species in different environments carry different AMR profiles even within one bacterial family. [src: amr_environmental_resistome]

Within species, the formal test is weak. Only 2 species had enough within-species environmental diversity for chi-squared testing, after strict expected-frequency criteria. The report warns that this does not show ecotypes are unrelated to environment. Case-study UMAP plots for K. pneumoniae, Staphylococcus aureus and S. enterica show visible environmental structuring. [src: amr_strain_variation]

Related work points the same way for other traits. In 108 species, 40 (37%) showed isolation-source-associated GC variation after controlling for intra-species ANI (average nucleotide identity) clusters at FDR (false discovery rate) < 0.05. [src: gc_ecotype_ecology] A different ecotype analysis found no significant difference in environment effects between free-living and host-associated bacteria (p=0.66). [src: ecotype_analysis] Of 224 species chosen for that ecotype analysis, 106 (47%) were majority human-associated by genome-level isolation_source, 47 (21%) majority environmental and 71 (32%) mixed/other. The reanalysis was the first test of whether genome-level classification, instead of species-level manual assignment, changes the conclusion. [src: ecotype_env_reanalysis]

## Metadata limits

Sparse metadata is the main limit. 52.7% of genomes lack a classifiable isolation_source. The NCBI keyword classifier assigns environments to 91% of species (1,190/1,307). The BacDive-approximating classifier covers 35% (459/1,307). Both are approximate, and the report says dedicated metadata curation would improve ecotype analyses. [src: amr_strain_variation] In the AMR atlas, the Other/Unknown bin holds 46.8% of species, reflecting sparse, inconsistent free-text isolation_source in NCBI BioSample. [src: amr_pangenome_atlas]

Majority-vote species classification also hides within-species variation. A species labeled "clinical" may include environmental strains. A sensitivity analysis at 60-90% thresholds mitigates this. [src: amr_environmental_resistome] Geographic coordinates in NCBI metadata are often missing or imprecise, which lowers the quality of environmental associations. [src: ecotype_analysis]

For marine organisms, non-significant cluster–environment associations might reflect insufficient resolution of NCBI isolation-source fields. They might also reflect clusters that track depth or nutrient zone instead of discrete source categories. Both are proposals, not tested results. [src: metabolic_capability_dependency]

## Proposed follow-up in the source report

The AMR strain-variation report proposes UMAP and heatmap figures with clinical metadata overlays for 6 case-study species: Klebsiella pneumoniae, Escherichia coli, Staphylococcus aureus, Pseudomonas aeruginosa, Salmonella enterica and Acinetobacter baumannii. It also proposes linking AMR ecotypes to virulence factor profiles and metabolic pathway variation from other KBase Data Lakehouse analyses. [src: amr_strain_variation]

## Open Directions

- Curate isolation_source for the 6 case-study species, then rerun the ecotype–environment tests. This would address the sparsity that left only 2 testable species.
- Handle E. coli by subsampling or a scalable clustering method so the largest clinical species is included.
- Link AMR ecotypes to virulence and metabolic pathway variation, as the report proposes.
- Test marine metabolic clusters against continuous depth or nutrient variables instead of categorical source labels.

See also [[concepts/within-species-variation-of-antimicrobial-resistance-gene-content]] and [[concepts/sampling-bias-and-metadata-sparsity-in-amr-resistome-surveys]].
