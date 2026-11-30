---
type: "Gene_Or_Pathway"
description: "The nitrogenase nifHDK operon (KEGG module M00175), including nifH as a marker, used as a plant-growth-promoting and nitrogen-fixation marker."
sources: ["summaries/discoveries.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
aliases: ["M00175", "nif operon", "nifH", "nitrogen fixation", "nitrogenase", "nitrogenase reductase"]
---
# Bacterial nitrogen fixation (nif genes)

This page covers the nitrogenase nifHDK operon (KEGG module M00175), including nifH as a marker used as a plant-growth-promoting (PGP) and nitrogen-fixation marker. Across the corpus, nifH forms a separate ecological guild that is depleted in soil relative to aquatic environments and negatively associated with pqqC and hcnC. [src: discoveries] The pgp_pangenome_ecology report describes nifH-bearing nitrogen fixers as a separate guild with different co-occurrence partners and environmental distribution. [src: pgp_pangenome_ecology] In the plant_microbiome_ecotypes report, the nif operon is one of three species-level plant-association markers. [src: plant_microbiome_ecotypes] Each result comes from its own report and analysis, so the numbers are stated separately.

## Key facts

- nifH is described as forming a separate ecological guild, negatively associated with pqqC and hcnC and depleted in soil relative to aquatic environments. [src: discoveries]
- The pgp_pangenome_ecology report states that nifH-bearing nitrogen fixers have different co-occurrence partners and environmental distribution. [src: pgp_pangenome_ecology]
- The report interprets diazotrophs as separate from pqqC/acdS-bearing rhizobacteria, and the classical PGPB suite as primarily non-diazotrophic. [src: pgp_pangenome_ecology] See [[entities/pyrroloquinoline-quinone-biosynthesis]], [[entities/acc-deaminase-acds]] and [[entities/hcnc]].
- The plant_microbiome_ecotypes report assigns high confidence to nitrogen fixation (nifHDK) as a mechanism hypothesis for the beneficial cohort. [src: plant_microbiome_ecotypes]

## Co-occurrence with other PGP genes

nifH is negatively associated with other PGP markers, with one null result. It was negatively associated with hcnC (OR = 0.23, q = 5.8e-29) and with pqqC (OR = 0.57, q = 2.9e-19). It showed no significant association with ipdC (OR = 1.13, q = 0.54). Despite the overall negative association, nifH + pqqC is a multi-trait genotype (n = 225), seen in some generalist lineages. [src: pgp_pangenome_ecology] See [[concepts/co-occurrence-of-plant-growth-promoting-genes-and-trait-guilds]].

## Environmental distribution

Diazotrophs are depleted in soil-classified genomes relative to aquatic and host-associated environments. In soil/rhizosphere species nifH prevalence was 12.9% versus 19.7% in other environments (OR 0.60, q = 5.5e-08). The report attributes this to most nitrogen fixers in the database being aquatic/marine (cyanobacteria, Azotobacter) or host-associated (rhizobia). It also reads the result as consistent with nitrogen fixation being energetically expensive and most relevant in oligotrophic aquatic environments and specific symbioses rather than bulk soil. The report calls the result consistent with Wardell et al. (2022), who note that nif gene mobility on symbiosis islands matters mainly in legume-associated Rhizobiales rather than free-living soil diazotrophs. The report asks for a deeper nifH guild analysis comparing marine/aquatic diazotrophs (cyanobacteria, Azotobacter) with legume-symbiotic rhizobia and free-living soil diazotrophs in genome structure and PGP trait co-occurrence. [src: pgp_pangenome_ecology]

One exception limits this depletion. In the phylum-stratified analysis, Bacillota_A showed nifH soil enrichment (OR = ∞, q = 2.5e-4), attributed to soil-specific anaerobic diazotrophs such as clostridia. [src: pgp_pangenome_ecology] See [[concepts/environmental-enrichment-of-plant-growth-promoting-genes-in-soil-and-rhizosphere]] and [[concepts/phylum-level-confounding-of-habitat-specific-anaerobic-gene-content]].

In a separate comparison of ENIGMA cultured isolates with subsurface MAGs, N-fixation (3 KOs) had a mean log2 ratio of +1.56, mixed enrichment and 2/3 significant KOs, described as variable as predicted. [src: oak_ridge_cultivation_gap] See [[summaries/oak_ridge_cultivation_gap__REPORT]].

## Plant association

Nitrogen fixation is one of only three species-level plant-association markers (with ACC deaminase and the hrp/hrc type III secretion system (T3SS) cluster) carried by specific plant-associated species within genera where non-plant species do not reliably have them. In the genus-cluster-robust generalized linear model (GLM), nitrogen_fixation had coef 1.00, OR 2.71, 95% CI [1.54, 4.78], Benjamini-Hochberg false discovery rate q 1.3×10⁻³. It survived the within-genus plant-label shuffle (perm p < 0.001). In the original NB04 Fisher-test framework, root species showed nitrogen fixation enrichment with OR = 14.5. The report gives this Fisher-test value and the GLM value of 2.71 from two different frameworks, so they are stated separately. [src: plant_microbiome_ecotypes] See [[concepts/compartment-specific-functional-differentiation-of-plant-associated-bacteria]].

## Pangenome partitioning

In pgp_pangenome_ecology, nifH clusters were 63.8% core, 15.1% auxiliary and 21.0% singleton (q vs baseline 4.3e-71). The RESEARCH_PLAN had estimated ~1,913 nifH clusters; the actual count was 2,756 (43% higher), attributed to incremental growth of the GTDB r214 pangenome. The report says this does not affect any analysis. [src: pgp_pangenome_ecology]

In plant_microbiome_ecotypes, nitrogen-fixation clusters had a 72.3% core fraction. Nitrogen fixation was among the most common PGP functions in NB02, with 6,139 clusters. The Pfam recovery found nitrogenase NifH PF00142 with 6,632 hits across 4,040 species and 32.4% core. The report considers this higher core fraction than cell wall degrading enzymes (21–26%) consistent with its H2 pattern. [src: plant_microbiome_ecotypes] The two projects use different analyses, so the core percentages are stated separately. See [[concepts/core-versus-accessory-partitioning-of-gene-functions-and-trait-genes]].

## Detection and mobility

Pfam LIKE recovery added nitrogen-fixation markers to 2,872 species, cases where bakta and InterProScan annotations diverge. The refined marker panel gated module M00175 at ≥2 genes, which reduced nif-positive species by 346 (14% reduction). See [[concepts/domain-based-marker-detection-and-annotation-method-bias]]. In the per-marker horizontal gene transfer (HGT) analysis, nitrogen-fixation markers had a transposase co-occurrence OR of 3.76. [src: plant_microbiome_ecotypes] See [[concepts/mobile-elements-and-horizontal-transfer-of-plant-interaction-genes]].

## Open Directions

- Compare marine/aquatic diazotrophs, legume-symbiotic rhizobia and free-living soil diazotrophs in genome structure and PGP trait co-occurrence, to close the guild-stratification gap the report names.
- Re-test the nifH soil depletion with phylum-stratified models beyond Bacillota_A to see how far taxonomy drives it.
- Compare core fractions of nifH across the two projects using one shared core definition.
