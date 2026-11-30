---
type: "Concept"
description: "Covers differences between sediment-attached and groundwater or filter-fraction communities and caveats about sampling offsets; stops at genome-level mechanisms."
sources: ["summaries/clay_confined_subsurface__REPORT.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/lab_field_ecology__REPORT.md"]
---
# Attached versus planktonic communities in groundwater and sediment

Sediment-attached and groundwater (planktonic or filter-fraction) communities differ in two independent datasets. In the Oak Ridge Reservation (ORR) SSO 16S data, same-well groundwater and sediment communities are substantially different. [src: enigma_sso_asv_ecology] In the clay subsurface report, a cultured-isolate cohort sits on the porewater side of the porewater versus rock-attached dichotomy. [src: clay_confined_subsurface] The SSO evidence comes from amplicon data with an 18-month sampling offset, so it is suggestive rather than clean. [src: enigma_sso_asv_ecology] See also [[concepts/cultivation-bias-toward-porewater-versus-rock-attached-subsurface-communities]] and [[concepts/temporal-stability-of-groundwater-communities]].

## Literature Context

The candidate papers agree that free-living and attached subsurface communities usually differ, though each comes with limits. A review of shallow terrestrial subsurface habitats says that significant differences in composition, structure and activity between planktonic and biofilm communities are commonly accepted. It also says sampling constraints and the difficulty of working with solid substrata leave the contribution of each phase largely unresolved [PMID 30265315](https://pubmed.ncbi.nlm.nih.gov/30265315/). In sand-packed columns perfused with groundwater, free-living populations showed a greater diversity of phylotypes than solid-phase populations. The attached community had higher enzyme activities per volume of porous medium. Per cell, attached bacteria had higher aminopeptidase activity and free-living bacteria had higher beta-glucosidase activity. This was a laboratory column study, not a field aquifer [PMID 11916670](https://pubmed.ncbi.nlm.nih.gov/11916670/).

Field and genomic work points the same way. In a pristine porous aquifer, in situ microcosms of sterile sediment were exposed to groundwater for almost 1 year. Null-model analysis of 16S amplicon data indicated selection of specific OTUs rather than random colonization. A small fraction of early-colonizing persistent OTUs dominated the final communities (68%-85%). The authors conclude that planktonic versus sediment-attached differences are not purely stochastic [PMID 30378251](https://pubmed.ncbi.nlm.nih.gov/30378251/). In a multi-omics study of groundwater, sediment-associated ultra-small Patescibacteria and DPANN archaea differed from their planktonic counterparts in species composition and transcriptional activity. They also showed metabolic adaptations that reflect a surface-associated lifestyle [PMID 36808147](https://pubmed.ncbi.nlm.nih.gov/36808147/). That study also found that water oxygen content largely shaped community composition and activity.

The corpus finding of distinct sediment and groundwater assemblages at SSO wells is consistent with this literature. The median within-well Bray-Curtis dissimilarity was 0.424, and the range across 5 paired wells was 0.364–0.450. The filter-size effect within groundwater (R² = 10.1%, p = 0.001) also fits the general expectation of separate free-living and particle-associated communities [PMID 30265315](https://pubmed.ncbi.nlm.nih.gov/30265315/). The corpus's reading of Anaeromyxobacter as a biofilm-forming, surface-attached organism, with 41× sediment enrichment of Anaeromyxobacter dehalogenans, is compatible with the idea that sediment surfaces select for particular taxa [PMID 30378251](https://pubmed.ncbi.nlm.nih.gov/30378251/). The same selection idea supports the report's rejection of simple detachment as the explanation for the depletion of Anaeromyxobacter, Arcobacter and Ca. Methanoperedens in groundwater. The corpus does not test this directly.

The corpus extends this literature in a few ways. It gives taxon-level percentages for a contaminated Oak Ridge system: for example, Rhodanobacter at 1.23% in sediment and 3.62% in groundwater. None of the candidate papers addresses plume-adapted denitrifiers or iron oxidizers, so the plume-transport interpretation is novel and untested in this evidence. The candidates also cannot resolve the 18-month sampling offset, with sediment taken in Feb-Mar 2023 and groundwater in Sep 2024. That offset confounds material type with time. The review's emphasis on temporal and spatial sampling challenges reinforces the caveat [PMID 30265315](https://pubmed.ncbi.nlm.nih.gov/30265315/). Nothing in the candidates contradicts the corpus.

## Groundwater versus sediment at SSO wells

Within-well Bray-Curtis (BC) dissimilarity across 5 wells with both materials was 0.364–0.450. The median was 0.424. In the groundwater stability analysis, filter size explained R² = 10.1% (p = 0.001), which the report reads as distinct free-living and particle-associated communities. [src: enigma_sso_asv_ecology]

Genus-level contrasts follow, with percentages of the community and enrichment as groundwater relative to sediment. [src: enigma_sso_asv_ecology]

| Genus | Process | Sediment % | Groundwater % | GW enrichment |
|---|---|---|---|---|
| Rhodanobacter | Denitrification | 1.23 | 3.62 | 2.9× [src: enigma_sso_asv_ecology] |
| Gallionella | Iron oxidation | 0.01 | 0.14 | 8.9× [src: enigma_sso_asv_ecology] |
| Sideroxydans | Iron oxidation | 0.01 | 0.06 | 7.0× [src: enigma_sso_asv_ecology] |
| Geobacter | Iron reduction | 0.00 | 0.01 | 5.5× [src: enigma_sso_asv_ecology] |
| Anaeromyxobacter | Iron/U reduction | 1.24 | 0.03 | 0.02× [src: enigma_sso_asv_ecology] |
| Arcobacter | Sulfur oxidation | 0.54 | 0.00 | 0× [src: enigma_sso_asv_ecology] |
| Ca. Methanoperedens | Methane oxidation | 0.42 | 0.00 | 0× [src: enigma_sso_asv_ecology] |

The report also gives Anaeromyxobacter dehalogenans as 41× higher in sediment than in groundwater. [src: enigma_sso_asv_ecology] See [[entities/rhodanobacter]] and [[entities/sideroxydans]].

## Interpretation

The report reads groundwater enrichment of Rhodanobacter, Gallionella and Sideroxydans as organisms that thrive in flowing, metal-rich contaminated plume water. Its plume model says flowing water carries plume-adapted denitrifiers and iron oxidizers, while sediment-attached anaerobes stay in biofilms. It reads Anaeromyxobacter enrichment in sediment as consistent with a biofilm-forming, surface-attached lifestyle. It reads the depletion of Anaeromyxobacter, Arcobacter and Ca. Methanoperedens in groundwater as distinct attached and planktonic communities rather than simple detachment. [src: enigma_sso_asv_ecology] These are the report's interpretations, not tested mechanisms. For the plume context, see [[concepts/geochemical-and-contamination-plume-control-of-subsurface-community-structure]].

The report notes that recent work generated 77 sediment and 33 groundwater ORR metagenomes (MRA 2025) to examine attached versus planktonic communities. It presents its 16S findings as complementary amplicon-level evidence for the same pattern of distinct assemblages. [src: enigma_sso_asv_ecology]

## Porewater versus rock-attached in clay

The clay report tests the dichotomy in cultured pangenome data. It describes this as the first quantitative test of the porewater versus rock-attached signature dichotomy in cultured pangenome data. It says Bagnoud and Mitzscherling describe the dichotomy at the in-situ community level. It reports the dichotomy is preserved at the genome-content level among cultured isolates, and that the KBase Data Lakehouse cohort sits unambiguously on the porewater side. It also says the result directly diverges from the Mitzscherling et al. (2023) rock-attached profile. That profile has SRB below 0.2% and IRB at 4.3–10.2%, dominated by Geobacter and Geothrix. Because the Lakehouse has no genomes from rock-attached MAGs (metagenome assembled genomes) at Mont Terri, the report calls the divergence mechanistic. It says the divergence shows what cultivation-accessible cohorts miss. [src: clay_confined_subsurface] See [[entities/mitzscherling-et-al-2023-rock-attached-community-profile]] and [[concepts/iron-and-sulfate-reduction-signatures-in-clay-subsurface-porewater-versus-rock-attached-communities]].

## Tensions and caveats

- Sediment cores (Feb-Mar 2023) and groundwater (Sep 2024) were collected 18 months apart. Seasonal or plume dynamics could therefore confound the comparison. [src: enigma_sso_asv_ecology] The offset confounds material type with time, so cross-material temporal comparisons need this caveat. [src: enigma_sso_asv_ecology]
- The Oak Ridge lab-field analysis aggregated multiple communities per sample, including different filter sizes and replicates. [src: lab_field_ecology]

## Open Directions

- Compare same-date sediment and groundwater from the same wells, for example with the ORR metagenomes, to separate material type from the 18-month offset.
- Test whether the Geobacter enrichment in groundwater (5.5× from very low abundances) holds with higher read depth.
- Run the SSO filter-size analysis separately for each filter fraction rather than aggregated, to check how much structure aggregation hides.
- Add rock-attached genomes or MAGs to the clay comparison to test whether the missing attached signal is cultivation bias.
