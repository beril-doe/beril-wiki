---
type: "Concept"
description: "Whether costly or fitness-neutral non-conserved genes and pathways show signatures of adaptive Black Queen gene loss, at gene, pathway-conservation and pangenome-openness levels; stops at the genes' identity as selfish elements."
sources: ["summaries/amr_pangenome_atlas__REPORT.md", "summaries/conservation_fitness_synthesis__REPORT.md", "summaries/core_gene_tradeoffs__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Gene loss and Black Queen hypothesis tests

This page asks whether costly or fitness-neutral non-conserved genes and pathways show signatures of adaptive gene loss under the [[entities/black-queen-hypothesis|Black Queen Hypothesis]]. It looks at three levels: individual genes, pathway conservation, and pangenome openness. The evidence is mixed. Clade-level and community-level signals are positive but weak or correlational. Pathway-level conservation tests are null. Gene-level evidence is mostly a candidate list, not a demonstrated loss. The Black Queen Hypothesis of Morris et al. (2012) says costly genes can be lost when community members provide their functions as public goods. [src: costly_dispensable_genes]

## Literature Context

The one candidate paper bears on the adaptive-loss premise behind this page. It analysed 949 metabolic networks and concluded that auxotrophies are likely highly prevalent in both symbiotic and free-living bacteria [PMID 24910088](https://pubmed.ncbi.nlm.nih.gov/24910088/). It then tested whether selection can explain the loss of biosynthetic genes. It deleted conditionally essential biosynthetic genes from Escherichia coli and Acinetobacter baylyi, and it competed each of 20 auxotrophic mutants against the prototrophic wild type with the focal nutrient present. Virtually all mutants showed a concentration-dependent growth advantage of around 13% [PMID 24910088](https://pubmed.ncbi.nlm.nih.gov/24910088/). Different genes in the same pathway had gene-specific fitness consequences, and the same gene lost from the two species affected fitness differently. The authors suggest that adaptive benefits could drive the loss of conditionally essential biosynthetic genes [PMID 24910088](https://pubmed.ncbi.nlm.nih.gov/24910088/). These are laboratory competition experiments in two species, and only the abstract was available to me. They show that loss can be advantageous. They do not show that loss has occurred in natural communities, and they do not test whether neighbours supply the lost function.

The corpus's pangenome-level findings are consistent with this picture, but only loosely. The fraction of latent capabilities correlated positively with [[entities/pangenome-openness|pangenome openness]] (Spearman ρ = 0.69, p = 0.0004, n = 22 clades). The pan-bacterial result was a partial Spearman rho=0.530 across 2,810 species with 10+ genomes. Both are correlational. The pangenome result and the report's reading that amino acid biosynthesis depends on accessory genes fit a world where biosynthetic genes are often dispensable and lost. The candidate paper adds a mechanism that could explain such loss. That mechanism is a measured fitness gain when the nutrient is available. It is not a Black Queen mechanism in which community members provide a public good. The paper's selective advantage is also seen in monoculture-versus-wild-type competition, so it is an alternative or complementary explanation, not a confirmation of Black Queen dynamics.

The corpus's null pathway-conservation result (Mann-Whitney U p = 0.94, rank-biserial r = 0.052) is not contradicted by the paper. The paper found gene-specific fitness effects within a pathway, and the corpus measure is pathway-level. This agrees with the report's own caveat that it cannot see partial erosion. The corpus's gene-level finding concerns 5,526 costly and dispensable genes, which the report describes as predominantly selfish elements and not metabolic genes. That finding has no counterpart in the candidate paper, which studied biosynthetic genes. On that point the corpus is novel relative to this evidence. Per-gene tests of auxotroph loss across phylogenies, which the corpus proposes, would extend the paper's experimental results to natural populations.

## Gene level: costly and dispensable genes

Several reports flag 5,526 genes that are costly and not universally conserved as candidates for ongoing gene loss. [src: conservation_fitness_synthesis, core_gene_tradeoffs] What these genes are remains open, including whether they are mobile elements or recently acquired genes on their way out. [src: conservation_fitness_synthesis] One report proposes that they were acquired by HGT (horizontal gene transfer) and will likely be purged unless they give a selective advantage in specific environments. [src: costly_dispensable_genes]

These genes are not inert. Condition-specific phenotypes occur in 14.1% of costly+dispensable genes versus 16.7% of costly+conserved genes. Neutral+dispensable genes show them at 2.7%. The report suggests this may slow loss, and that a subset may persist if the relevant conditions recur often enough. [src: costly_dispensable_genes]

The Black Queen fit is weak at this level. The report calls these genes candidates for the Black Queen process. It notes they are predominantly selfish elements, not metabolic genes, and may represent an earlier stage before loss. It also suggests they may be early stages of genome degradation like that seen in symbiotic cyanobacteria, where Armitage et al. (2025) documented pseudogenization and gene loss with relaxed selection. [src: costly_dispensable_genes] For the mobile-element question see [[concepts/mobile-element-origin-of-costly-non-conserved-genes]].

[[entities/pseudomonas-stutzeri-rch2]] is an extreme outlier, with 21.5% costly+dispensable genes. The report suggests a recent mobile-element invasion or strain-specific genomic expansion. It cautions that this may reflect strain-specific features, not a general pattern. It proposes checking for recent phage invasion, IS element expansion or genomic island acquisition. [src: costly_dispensable_genes]

Related context: intrinsic AMR (antimicrobial resistance) genes are fitness-neutral. The report reads this as an exception to the finding that core genes are more burdensome overall, since core AMR genes appear less costly than other core genes. [src: amr_pangenome_atlas] A separate report proposes "genomic economy" as an explanation for apparent serine auxotrophy in Desulfovibrio vulgaris, meaning loss of costly genes when the product is freely available. This is a proposal. [src: essential_metabolome]

## Pathway-conservation level: null result

Pathway-level conservation did not distinguish latent capabilities (complete but fitness-neutral pathways) from active dependencies. Conservation here is the fraction of species genomes carrying a complete pathway. [src: metabolic_capability_dependency]

| Class | n | Mean conservation | Median |
|---|---|---|---|
| Intermediate | 508 | 0.907 | 1.000 [src: metabolic_capability_dependency] |
| Latent capability | 248 | 0.869 | 1.000 [src: metabolic_capability_dependency] |
| Active dependency | 755 | 0.829 | 1.000 [src: metabolic_capability_dependency] |

Latent pathways had slightly higher mean conservation than active ones, and the active > latent test did not support H2a (Mann-Whitney U, p = 0.94; rank-biserial r = 0.052). The report notes this fits Schakel et al. (2025). That work showed cross-feeding-based gene loss needs spatial structuring and is not simply predicted by the fitness cost of retaining genes. [src: metabolic_capability_dependency]

The report states several limits on this null:
- The measure is pathway-level, so it cannot detect partial erosion or progressive gene loss within a pathway. [src: metabolic_capability_dependency]
- Fitness experiments cover only 48 organisms, so untested relatives in a clade may inflate apparent conservation. [src: metabolic_capability_dependency]
- Evolutionary lag may hide ongoing loss, leaving latent capabilities mid-loss but apparently conserved. [src: metabolic_capability_dependency]
- A species-level analysis across many taxa may miss a signal strongest within single lineages or communities. [src: metabolic_capability_dependency]

## Pangenome-openness level: positive signal

The clade-level test is positive. The per-clade fraction of latent capabilities correlated with pangenome openness (Spearman ρ = 0.69, p = 0.0004, n = 22 clades). The 41 Fitness Browser organisms were aggregated to 22 clades for independence, because strains in a clade share one openness value. The report reads this as consistent with the Black Queen framework at the species level and with ongoing streamlining. [src: metabolic_capability_dependency] See [[entities/pangenome-openness]] and [[concepts/pangenome-openness-and-its-correlates]].

A pan-bacterial analysis agrees in direction. Across 2,810 species with 10+ genomes, species with more variable pathways had more open pangenomes (partial Spearman rho=0.530, p=2.83e-203, controlling for genome count). The report considers this consistent with Black Queen predictions. That report also finds amino acid biosynthesis completeness depends on accessory pangenome genes for a substantial fraction of bacteria. It calls this direct evidence for Black Queen dynamics. It reads strain differences in biosynthetic capability as a precondition for such dynamics. It reframes the hypothesis as a continuum of pathway dependency varying with environment, not a binary. [src: pathway_capability_dependency] See [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis]].

The report states that the divergence between the openness result and the pathway-conservation null suggests the signal sits at genome dynamics and community context, not per-pathway cross-genome ratios. This is an interpretation. The report also says the openness result aligns with Morris et al. (2012), who proposed that selection drives gene loss in Prochlorococcus and Pelagibacter. It contrasts with D'Souza et al. (2014) and Morris et al. (2012), who demonstrated gene loss in experimental and natural populations. [src: metabolic_capability_dependency]

## Community and host level

In NMDC soil microbiomes, 11 of 13 (85%) tested amino acid pathways had negative Spearman correlations between community pathway completeness and ambient amino acid metabolite intensity. This is the direction Black Queen predicts. A binomial sign test gave p = 0.011, which the report reads as weak but consistent support. The test is effectively soil-only, because all 33 Freshwater samples lacked paired metabolomics. Freshwater dynamics are untested. [src: nmdc_community_metabolic_ecology]

In Pseudomonas, the hypothesis of pathway loss in host-associated clades was called strongly supported. [src: pseudomonas_carbon_ecology]

## Tests the reports propose

The reports propose these tests, none yet run. Per-gene dN/dS or presence/absence across a phylogeny would test progressive loss directly. [src: metabolic_capability_dependency] Tracking costly+dispensable genes across strains and close relatives would show whether they are being lost. [src: costly_dispensable_genes] Lineages with recent loss events in latent pathways could be checked for real deletions. [src: metabolic_capability_dependency] ENIGMA CORAL community data could test whether organisms with more costly+dispensable genes co-occur with organisms that supply the lost functions. [src: costly_dispensable_genes] Higher latent fractions could also be tested against public-goods pathways or cross-feeding partners. [src: metabolic_capability_dependency]

## Open Directions

- Replace pathway-level conservation with per-gene dN/dS or gene presence/absence across a phylogeny. This would close the partial-erosion gap.
- Track costly+dispensable genes across multiple sequenced strains and close relatives to see whether they are being lost.
- Identify recent gene-loss lineages in latent pathways and verify real deletion events.
- Use ENIGMA CORAL community data to test co-occurrence of gene-poor organisms with potential suppliers, and test latent fractions against public-goods pathways.
- Investigate whether phage invasion, IS element expansion or genomic islands explain the psRCH2 outlier.
