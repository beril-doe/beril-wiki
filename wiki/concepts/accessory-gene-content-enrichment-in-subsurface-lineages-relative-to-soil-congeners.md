---
type: "Concept"
description: "Per-orthogroup enrichment tests contrasting deep subsurface (clay borehole/porewater) genomes with phylum-matched soil genomes, including functional categories of enriched OGs; stops at genome-size questions."
sources: ["summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md"]
---
# Accessory gene-content enrichment in subsurface lineages relative to soil congeners

Per-orthogroup (OG, ortholog group) enrichment tests contrast deep subsurface (clay borehole/porewater) genomes with phylum-matched soil genomes. The one direct test in this evidence is in deep-clay Bacillota_B: 547 OGs were enriched, far above the prediction of at least 10. The result rests on a single 10-genome cohort, and the keyword-based functional categories undercount anaerobic signal. [src: bacillota_b_subsurface_accessory]

## The Bacillota_B enrichment test

The test used per-OG Fisher's exact tests on 14,109 Firmicutes-level eggNOG OGs, with 10 anchor genomes against 62 soil-baseline genomes. Correction was Benjamini-Hochberg false discovery rate (BH-FDR). Filters were q<0.05, fold-difference of at least 3, and at least 3 positive anchor genomes. It gave 547 anchor-enriched OGs and 27 anchor-depleted OGs. The top hits had OR=∞ (odds ratio), with 7–10 anchor genomes positive against 0 baseline genomes. The report treats this as strong support for its hypothesis H1. It also presents the 547 annotated OGs as a target list for biochemistry, fitness screens and cultivation. [src: bacillota_b_subsurface_accessory]

## Functional categories of enriched OGs

Categories were assigned by keyword scanning of eggNOG Description/Preferred_name and bakta gene/product text. [src: bacillota_b_subsurface_accessory] Counts were as follows.

| Category | Enriched OGs | Example hits |
|---|---|---|
| anaerobic respiration | 42 | hydrogenase, cytochrome, sulfite, sulfate, nitrate, fumarate reductase, NADH dehydrogenase, oxidoreductase, menaquinone [src: bacillota_b_subsurface_accessory] |
| sporulation revival | 24 | spore, germination, gerA/gerB, safA, cwlJ, spoVA, cot [src: bacillota_b_subsurface_accessory] |
| mineral attachment / EPS | 12 | exopolysaccharide, biofilm, capsule, pilin, adhesin [src: bacillota_b_subsurface_accessory] |
| anaerobic regulators | 4 | sigma factor, sigF, sigE, two-component, response regulator [src: bacillota_b_subsurface_accessory] |
| osmoadaptation | 3 | betaine, ectoine, osmoprotectant, K⁺ uptake [src: bacillota_b_subsurface_accessory] |
| other / unannotated | 462 | hypothetical proteins, DUFs, generic regulators [src: bacillota_b_subsurface_accessory] |

The report reads the anaerobic respiration, regulator and sporulation categories as matching Beller's Pelosinus HCF1 gene-content snapshot at population scale. It reads the sporulation hits as replicating Vandieken 2017's description of Baltic Sea subsurface Desulfosporosinus as spore-forming with broad respiratory versatility. Three Desulfosporosinus genomes in the anchor contributed to the sporulation signal. The report also claims this is the first quantitative gene-cluster-level characterization of subsurface Bacillota_B specialization. It says the work goes beyond the curated marker dictionary of clay_confined_subsurface. [src: bacillota_b_subsurface_accessory]

### Signal hidden in the "other" bucket

The keyword scanner missed many anaerobic-niche signals because they are encoded in gene-family or domain names. The "other" bucket therefore undercounts real anaerobic-respiration and electron-transfer signal. Manual inspection of the top 15 OGs by p_BH found additional hits. The report estimates the H1-relevant total is closer to 80–100 of 547, against the scanner's 42. [src: bacillota_b_subsurface_accessory] Examples:

- COG1977 (Mo-molybdopterin cofactor metabolic process, EC 2.8.1.12; EC = Enzyme Commission) was present in 10/10 anchor genomes against 11/62 baseline genomes. [src: bacillota_b_subsurface_accessory] Molybdopterin is the cofactor for nitrate reductase, formate dehydrogenase and DMSO reductase. [src: bacillota_b_subsurface_accessory] The report calls recovery in 100% of anchors a strong subsurface-niche signal. [src: bacillota_b_subsurface_accessory]
- OG 1UIFM (DsrE/DsrF/DsrH-like family) was present in 7/10 anchor genomes against 0/62 baseline genomes. [src: bacillota_b_subsurface_accessory] DsrEFH is the intracellular sulfite-handling complex coupled to dissimilatory sulfite reductase. The report says its recovery extends the clay project's sulfate-reduction (SR) finding to a tighter dsr-pathway component. [src: bacillota_b_subsurface_accessory]
- OG 1VFGN (4Fe-4S dicluster, EC 1.2.7.3, 2-oxoglutarate:ferredoxin oxidoreductase) was present in 8/10 anchor genomes against 4/62 baseline genomes. [src: bacillota_b_subsurface_accessory]
- OG 1V0WU (KEGG K08177 Major Facilitator Superfamily transporter) was present in 9/10 anchor genomes against 5/62 baseline genomes. The report says it is likely an osmoprotectant or solute uptake transporter. [src: bacillota_b_subsurface_accessory]

The report proposes an LLM-based pass over eggNOG Description and bakta product text to count categories accurately. [src: bacillota_b_subsurface_accessory] See [[concepts/limits-of-keyword-and-marker-based-functional-annotation]].

## Relation to other projects

In the clay_confined_subsurface project, deep-confined clay isolates had a mean anaerobic toolkit score of 1.89, against 0.39 in soil baseline and 0.03 in shallow clay. The score counts 3 modules: Wood–Ljungdahl, group 1 [NiFe]-hydrogenase and dissimilatory sulfate reduction. That report concludes that, at the genome-content level, this is a phylum-level signature picked up by habitat sampling. It does not call it in-situ adaptation beyond what phylum congeners already encode. [src: clay_confined_subsurface] The within-phylum OG test here asks the narrower question. See [[concepts/phylum-level-confounding-of-habitat-specific-anaerobic-gene-content]].

The oak_ridge_cultivation_gap project compared cultured genomes with subsurface metagenome assembled genomes (MAGs) using KEGG orthologs (KOs). It is a related comparison, not a phylum-matched OG test. Its Wood-Ljungdahl CO dehydrogenase/acetyl-CoA synthase genes (K00194, K00197, K00198) were 3.5-3.8 log2 depleted in cultured genomes, which it calls consistent with a hallmark of uncultivated deep-subsurface lineages. Sat/PAPSS (K00395, K00958) were enriched in cultured genomes. The report says the 813 KOs depleted in cultured genomes are a stronger signal of functional divergence than the 7,669 cultured-enriched KOs, which largely reflect genome-size asymmetry. It states that enrichment of aerobic respiration (log2 = +7.3), motility/chemotaxis (+7.2) and denitrification (+2.1) in cultured genomes recapitulates the porewater-bias signature first documented in the clay project. It finds this consistent across clay and mixed groundwater/aquifer lithologies. [src: oak_ridge_cultivation_gap]

## Caveats

- **Cohort size.** The comparison has 10 anchor and 62 baseline genomes. The report considers Fisher's exact test adequate for large effects and the 547 enriched OGs robust. It says marginal effects with anchor counts of 3–5 should be treated descriptively. [src: bacillota_b_subsurface_accessory]
- **Genus clumping.** The anchor is genus-clumped: 3 BRH-c8a, 2 BRH-c4a, 2 Desulfosporosinus, Desulforudis, Ch130 and 1 other. [src: bacillota_b_subsurface_accessory] Phylogenetic confounding is partly mitigated, but not eliminated, by the cohort spanning four orders: Desulfotomaculales, Desulfitobacteriales, Ammonifexales and Thermacetogeniales. [src: bacillota_b_subsurface_accessory]
- **Sampling.** The anchor is borehole/porewater-dominated by construction. The comparison cannot test whether rock-attached Bacillota_B differs in gene content. [src: bacillota_b_subsurface_accessory] The clay cohort is cultured-only, so conclusions apply to cultivable porewater-cultured deep-clay isolates, not the full Mont Terri / bentonite community. [src: clay_confined_subsurface]
- **Keyword categories.** The category counts above are undercounts. [src: bacillota_b_subsurface_accessory]
- **Proposed fixes.** The report proposes per-genus analysis to separate genus-specific lineage markers from OGs recurrent across subsurface-specialist genera. [src: bacillota_b_subsurface_accessory] With n=10 this is at the limit of statistical resolution. More clay-isolated Bacillota_B from BacDive linkage or future KBase Data Lakehouse pangenome ingests would improve power. [src: bacillota_b_subsurface_accessory] It also proposes retargeting the NB01–04 pipeline to within-Bacteroidota, within-Pseudomonadota and within-Acidobacteriota comparisons, to test whether the signal generalizes beyond Bacillota_B. [src: bacillota_b_subsurface_accessory]

See also [[concepts/small-cohort-and-phylogenetic-confounding-in-lineage-level-comparisons]] and [[concepts/cultivation-bias-toward-porewater-versus-rock-attached-subsurface-communities]].

## Open Directions

- Run the enrichment test per genus, to separate genus-specific lineage markers from OGs recurrent across subsurface-specialist genera. [src: bacillota_b_subsurface_accessory] Add clay-isolated Bacillota_B through BacDive linkage or new pangenome ingests to restore power. [src: bacillota_b_subsurface_accessory]
- Retarget the NB01–04 pipeline to within-Bacteroidota, within-Pseudomonadota and within-Acidobacteriota deep-clay versus soil comparisons. [src: bacillota_b_subsurface_accessory]
- Re-categorize the 462-OG "other" bucket with an LLM pass over eggNOG and bakta text. This would replace the scanner's 42 anaerobic-respiration count with an accurate figure. [src: bacillota_b_subsurface_accessory]
- Compare rock-attached Bacillota_B with the porewater anchor. This would close the sampling gap that the current cohort cannot test. [src: bacillota_b_subsurface_accessory]
