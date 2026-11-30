---
type: "Concept"
description: "The contribution of mercury and arsenic resistance and other stress-response genes to AMR catalogs and the implications for interpreting AMR counts."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md"]
---
# Metal resistance genes within AMR catalogs

Metal resistance genes make up a large share of what AMR (antimicrobial resistance) catalogs count, so AMR totals are not purely antibiotic resistance. The atlas evidence is direct counting of annotation hits, and the environment comparison shows the metal share varies strongly with habitat. [src: amr_pangenome_atlas, amr_environmental_resistome] Whether these genes behave like other AMR genes in fitness and association tests is less settled. [src: comprehensive_metal_ecology]

## Literature Context

The candidate papers mostly address co-selection: the idea that metals maintain antibiotic resistance genes in the environment. A review of environmental co-selection says metal resistance genes are known to be genetically linked to antibiotic resistance genes, with plasmids, transposons and integrons involved in their assembly and transfer [PMID 38897736](https://pubmed.ncbi.nlm.nih.gov/38897736/). The same review warns that co-resistance is often suggested as the dominant mechanism but that interpretations are beset with correlational bias. It also says the molecular aspects are often not defined or quantified. Other reviews describe co-localization of antibiotic and metal resistance genes on shared mobile genetic elements in wastewater and aquatic settings [PMID 36805463](https://pubmed.ncbi.nlm.nih.gov/36805463/) [PMID 42162448](https://pubmed.ncbi.nlm.nih.gov/42162448/).

Empirical studies point the same way, but they are correlational or system-specific. In terrestrial subsurface soils, metagenomics showed widespread co-occurrence of ARGs and MRGs. Heavy metals shaped ARG profiles in soils with high metal contents but had no significant effect in soils with low contents [PMID 33858075](https://pubmed.ncbi.nlm.nih.gov/33858075/). In urban rivers in the UK and India, MRG, ARG and integron abundances tended to rise in high-metal environments, and network analysis linked MRGs and ARGs (r > 0.80, p < 0.05) [PMID 35491000](https://pubmed.ncbi.nlm.nih.gov/35491000/). In poultry farms, metals had a bigger effect on the ARG profile than detected antibiotics. Even so, bacterial composition and mobile elements explained more variance (21.9% and 12.4%) than metals (5.7%) [PMID 33049532](https://pubmed.ncbi.nlm.nih.gov/33049532/). A copper shock-loading experiment on drinking-water biofilter bacteria showed rapid co-selection within 6 h [PMID 29059628](https://pubmed.ncbi.nlm.nih.gov/29059628/). In manure composting, reducing metal bioavailability lowered ARGs and MGEs [PMID 41297266](https://pubmed.ncbi.nlm.nih.gov/41297266/). A review of biochar reaches a similar conclusion [PMID 35663734](https://pubmed.ncbi.nlm.nih.gov/35663734/). Not every selective pressure co-selects. Chlorination of wastewater effluent reduced ARGs and MGEs, and only six ARGs were potentially enriched [PMID 27192478](https://pubmed.ncbi.nlm.nih.gov/27192478/).

The corpus findings are consistent with this literature but differ in kind. The pangenome atlas reports that mercury genes account for about 15,000 hits (18% of AMR annotations) and arsenic genes add about 6,000. It also reports a 1.93x enrichment of COG category P. Those counts reflect the broad AMRFinderPlus definition of AMR, which includes stress-response genes. The environmental resistome project finds the metal share is 45% of aquatic AMR, 44% of soil AMR and 6% of human gut AMR. This fits the soil and river studies, where metal pressure is tied to resistance profiles [PMID 33858075](https://pubmed.ncbi.nlm.nih.gov/33858075/) [PMID 35491000](https://pubmed.ncbi.nlm.nih.gov/35491000/). The corpus measures catalog composition across genomes. It does not measure selection, so it extends the field by quantifying how much of an AMR count is metal-related. Its reading that metal and antibiotic resistance are co-located on mobile elements is a hypothesis, not an established result. The literature suggests caution about that reading [PMID 38897736](https://pubmed.ncbi.nlm.nih.gov/38897736/). The proposed co-localization analysis with IS elements and integrons would test it directly. The corpus has no counterpart to the experimental cross-resistance and co-regulation work, so that link remains untested here.

## Why catalogs contain metal genes

The 83K AMRFinderPlus hits in the pangenome atlas are not all antibiotic resistance, because the scope includes mercury and arsenic stress-response genes. The Reference Gene Catalog behind [[entities/amrfinderplus]] includes stress response genes. Heavy-metal genes of the mer and ars families are prominent in the atlas for this reason. [src: amr_pangenome_atlas] See also [[concepts/functional-annotation-of-amr-genes-and-mechanism-classification]].

## How much they contribute

Mercury and arsenic genes dominate the top AMR families. The top families include merA (mercury reductase, 4,506 hits), arsD (arsenic metallochaperone, 2,611) and merP (mercury binding protein, 2,222). Mercury genes (merA, merP, merC, merE, merF, merR, merD, merB, merT) together account for ~15,000 hits, or 18% of all AMR annotations. Arsenic genes (arsD, arsN1, arsN2, arsC) add ~6,000 hits. COG (clusters of orthologous groups) P, inorganic ion transport, is 1.93x enriched in AMR genes (10.7% versus 5.6%), which the report ties to these mer and ars families. [src: amr_pangenome_atlas] In a separate assembled set from the fitness-cost project, the AMR class distribution lists mercury (27) and arsenic (22). [src: amr_fitness_cost] See [[entities/mercury-resistance-mer-genes]] and [[entities/arsenic-resistance-ars-genes]].

## Dependence on environment

The metal share of AMR differs sharply between habitats. Metal resistance is 45% of aquatic AMR and 44% of soil AMR, but 6% of human gut AMR, the largest environment effect (η² = 0.107). The full set of fractions is 19.7% clinical, 6.1% human gut, 12.7% host-associated, 44.0% soil, 45.0% aquatic and 24.9% other environmental. The report interprets the soil and aquatic values as reflecting natural heavy-metal exposure. [src: amr_environmental_resistome] See [[concepts/environment-dependent-resistance-mechanism-composition]].

## Link to antibiotic resistance and mobility

The atlas report interprets the COG P enrichment as showing that heavy-metal and antibiotic resistance are genomically intertwined, often co-located on mobile elements. This is an interpretation of an enrichment, not a direct co-location test. The report proposes co-localization analysis to ask whether AMR genes cluster in genomic islands or sit near mobile element markers such as IS elements and integrons. [src: amr_pangenome_atlas] Related pages: [[concepts/metal-resistance-co-occurrence-with-mobile-gene-transfer-hubs]], [[concepts/resistance-islands-and-co-occurrence-of-amr-genes]].

## Fitness and association results

Specialized resistance genes are not the main survival determinants under metal stress. The metal fitness report interprets survival as depending on cell envelope integrity, DNA repair, protein quality control and central metabolism rather than efflux pumps or metal-binding proteins. [src: metal_fitness_atlas] For mercury, 35/107 metal-important gene records are metal-specific (32.7%). Metal-specific genes are 1.64x enriched for metal-resistance annotations (p=2.4e-8), which the report reads as genuine tolerance determinants. It finds partial support for a two-tier model: general stress is more core than specific resistance, but both tiers are strongly core-enriched and the accessory contribution is small. [src: metal_specificity] See [[concepts/metal-tolerance-determinants-and-shared-stress-confounding]].

In AMR cofitness networks, metal resistance genes show stronger chemotaxis enrichment in 4 organisms. [src: amr_cofitness_networks] In niche-ecology work, metal resistance genes are a near-null category (β ≈ 0), sharing the character of the true-negative functional categories. The report reads the resistance-null versus constitutive-significant split as specific to metal genes, needing constitutive metabolic coupling that inducible resistance sets lack. In an exploratory comparison, AMR has Δβ = 0.012, smaller than the metal gene set Δβ = 0.035. [src: comprehensive_metal_ecology] See [[concepts/constitutive-versus-inducible-gene-classes-in-niche-breadth-associations]].

## Annotation caveats

A dark gene in Marinobacter receives a MerF mercury resistance transport annotation from Bakta's AMRFinderPlus. [src: functional_dark_matter] In the metal ecology work, the "other" metal category covers 17% of annotated clusters and captures metal-associated genes outside the 7 primary types. It may include weaker hits. Excluding it would give a 6-metal analysis, which the report lists as Hg, As, Cu, Zn, Cd, Cr, Ni. [src: microbeatlas_metal_ecology]

## Tensions

- Metal genes are abundant in AMR catalogs and enriched in COG P [src: amr_pangenome_atlas], yet in the niche-ecology work they are a near-null category (β ≈ 0). [src: comprehensive_metal_ecology]
- The BV-BRC cross-category comparison (154 rows, n_bvbrc_total ≥ 50) does not significantly support resistance exceeding all non-resistance plasmid fractions (p=0.118). The report attributes this likely to resistance-classified metal efflux genes inflating the transport category. [src: comprehensive_metal_ecology]

## Open Directions

- Recompute AMR prevalence by environment with mer and ars families separated from classical antibiotic classes, to see how much of the habitat contrast survives.
- Run the proposed co-localization analysis of metal and antibiotic resistance genes against IS elements and integrons, to test the mobile-element interpretation of the COG P enrichment.
- Repeat the metal ecology tests with the "other" category excluded, to see whether weaker hits affect the results.
- Test whether reclassifying metal efflux genes out of the transport category changes the BV-BRC resistance comparison.
