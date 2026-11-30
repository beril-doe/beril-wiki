---
type: "Concept"
description: "How metal-important genes are split into metal-specific, metal+stress and general sick classes by their sick rate across non-metal experiments, per-metal differences, threshold robustness and validation; stops at conservation and candidate-level results."
sources: ["summaries/annotation_gap_discovery__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/counter_ion_effects__REPORT.md", "summaries/discoveries.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/soil_metal_functional_genomics__REPORT.md"]
---
# Metal-specific versus pleiotropic stress gene classification

Metal-important genes in the Fitness Browser data can be split by how often they are also sick in non-metal experiments. In the metal_specificity analysis, about 55% of metal-important gene records are metal-specific at a 5% sick-rate cutoff, and the rest are general sick or metal+stress. Other projects use different cut-offs and definitions, so their fractions differ and are not directly comparable. Evidence is from fitness-matrix data and is robust in direction but sensitive in exact fractions. [src: metal_specificity]

## Literature Context

The candidate papers are mostly indirect context. None of them classifies metal-important genes by their sick rate across non-metal experiments, so none tests the hub's central split directly.

Two studies of single metals show how specific and shared responses can sit together. In Pseudomonas aeruginosa, RNA-Seq at 0.5 mm CuSO4 (a condition the authors say did not generate pleiotropic effects) found strong induction of dedicated copper homeostasis genes. These included three Cu+ efflux systems and a putative periplasmic chaperone, and the cytoplasmic sensor CueR and the periplasmic sensor CopR/S controlled separate compartments [PMID 28760827](https://pubmed.ncbi.nlm.nih.gov/28760827/). The same paper also reports that cells quickly slowed metabolism under copper stress. In Acidithiobacillus ferrooxidans, the response to high cadmium involved candidate efflux ATPases on a genomic island, together with changes in iron oxidation components and ribosomal protein levels [PMID 30553947](https://pubmed.ncbi.nlm.nih.gov/30553947/). Both are transcript or proteome studies, not fitness screens, so they show what a specific response can look like. They do not give sick-rate fractions.

One study shows broader responses to a metal. Silver ions and silver nanoparticles, at sub-lethal concentrations, induced reactive oxygen species generation, membrane damage and the SOS response in an E. coli and P. putida conjugation system [PMID 31783256](https://pubmed.ncbi.nlm.nih.gov/31783256/). This shows that a single metal can trigger non-metal-specific stress physiology. It is one metal in one experimental system, and it does not show how common such responses are.

Some candidates are non-metal comparisons. Streptomyces coelicolor antibiotics that target the cell envelope produced both a generalised response and antibiotic-specific changes [PMID 21569315](https://pubmed.ncbi.nlm.nih.gov/21569315/). Campylobacter jejuni nitrosative stress had a specific regulon plus more than 90 other up-regulated genes [PMID 18682395](https://pubmed.ncbi.nlm.nih.gov/18682395/). A cefiderocol transposon screen in Acinetobacter baumannii found ten genes, covering siderophore uptake, redox stress and envelope functions [PMID 41660850](https://pubmed.ncbi.nlm.nih.gov/41660850/). These papers use other stressors. They support only the general point that stress responses mix shared and stressor-specific components. They are not evidence about metals. The genome-annotation papers on Streptomyces, Stenotrophomonas and Massilia report metal tolerance loci or strain-specific tolerance, but they do not test specificity [PMID 41329251](https://pubmed.ncbi.nlm.nih.gov/41329251/), [PMID 42366209](https://pubmed.ncbi.nlm.nih.gov/42366209/), [PMID 40551036](https://pubmed.ncbi.nlm.nih.gov/40551036/).

The corpus's main result is that about 55% of metal-important gene records are metal-specific at a 5% sick-rate cutoff, 38% general sick and 7% metal+stress. This is consistent in kind with the dedicated copper and cadmium systems above, because both pictures include a sizeable specific component. It is not tested by these papers, and the fractions are novel to this corpus. The corpus's own caveats still apply. The fractions depend on the threshold, with about 41% at 2% and about 67% at 10%, and different projects use different definitions. The hub suggests, tentatively, that the DvH metal-specific set includes Ni/Fe-hydrogenase, nitrogenase regulators and metal transporters. The candidate papers neither confirm nor contradict that suggestion. The silver result suggests that general stress classes can occur with some metals. That fits the hub's metal+stress and general sick classes, but it is a single study and not a quantitative check. The literature supplied therefore leaves the specificity fractions, the per-metal ranking and the tension with the two-tier "majority general stress" model without external validation.

## Classification schemes

The metal_specificity report calls a gene metal-specific when it shows significant fitness defects under metal stress but a <5% sick rate across 5,945 non-metal experiments. It analyzed 7,609 metal-important gene records, 59.3% of the 12,838 in the atlas. The dataset classified 6,504 experiments: 559 metal (8.6%) and 5,945 non-metal (91.4%). [src: metal_specificity] The metal-important definition itself is broad (fit < -1 OR n_sick ≥ 1, about 3.3% of genes). [src: metal_fitness_atlas]

- Metal-specific (5% threshold): 4,177 records, 54.9% [src: metal_specificity]
- General sick: 2,888 records, 38.0% [src: metal_specificity]
- Metal+stress: 544 records, 7.2% [src: metal_specificity]

The report interprets genes important only for metals, and not for antibiotics, osmotic stress, carbon sources or other conditions, as the bona fide metal resistance repertoire. [src: metal_specificity] The discoveries digest gives the same split as 55%, 38% and 7%, and concludes that the Metal Fitness Atlas gene set is not dominated by general stress response. [src: discoveries] The digest restates this one result, so it is not a second line of evidence.

Two other projects use different schemes. counter_ion_effects defines metal-specific as important for metals but not NaCl (sodium chloride): 6,517 of 10,821 records (60.2%) across all organisms. It frames this as shared-stress (40%) versus metal-specific (60%). [src: counter_ion_effects] metal_cross_resistance sorted 8,162 metal-important genes across 28 organisms into three tiers by breadth. General-stress genes are pleiotropic, metal-shared genes matter for ≥2 metals, and metal-specific genes matter for exactly 1 metal. [src: metal_cross_resistance]

- General stress: 1,484 genes, 18.2% of total, mean core 92.0%, fully core (≥95%) 57.2% [src: metal_cross_resistance]
- Metal-shared: 2,306 genes, 28.3% of total, mean core 91.0%, fully core 50.4% [src: metal_cross_resistance]
- Metal-specific: 4,372 genes, 53.6% of total, mean core 89.8%, fully core 45.7% [src: metal_cross_resistance]

The metal_fitness_atlas report proposed a two-tier model. Its core tier is general stress response, the majority of metal fitness genes, conserved for functions beyond metal tolerance. Its accessory tier is a smaller set giving targeted resistance, with accessory enrichment visible only after controlling for general stress. [src: metal_fitness_atlas] The specificity results above, where metal-specific genes are about half or more, sit uneasily with "majority general stress". The two use different definitions, and the reports do not reconcile them. See [[concepts/core-genome-enrichment-of-metal-stress-fitness-genes]] and [[concepts/counter-ion-confounding-in-metal-fitness-assays]] for related context.

A further limit comes from the soil_metal_functional_genomics report. It says that whether individual COG (clusters of orthologous groups)-metal associations are metal-specific or reflect a generic stress response to multi-metal contamination is unresolved, with NB05 partial correlation models pending. [src: soil_metal_functional_genomics]

## Per-metal differences

Metal-specificity varies by metal. Toxic metals range from 42-56% metal-specific. Iron is lowest at 21.9%, which the report suggests reflects its central role in core metabolism. With [[entities/desulfovibrio-vulgaris-hildenborough|DvH]] included, essential metals show substantial specificity. [src: metal_specificity]

| Metal | Category | Metal-specific records | Percent |
|---|---|---|---|
| Manganese | essential | 20/33 | 60.6% [src: metal_specificity] |
| Molybdenum | essential | 185/306 | 60.5% [src: metal_specificity] |
| Tungsten | essential | 173/306 | 56.5% [src: metal_specificity] |
| Selenium | essential | 64/138 | 46.4% [src: metal_specificity] |
| Iron | essential | 144/659 | 21.9% [src: metal_specificity] |
| Cadmium | toxic | 52/93 | 55.9% [src: metal_specificity] |
| Copper | toxic | 1,346/2,594 | 51.9% [src: metal_specificity] |
| Cobalt | toxic | 1,167/2,324 | 50.2% [src: metal_specificity] |
| Chromium | toxic | 132/268 | 49.3% [src: metal_specificity] |
| Uranium | toxic | 88/181 | 48.6% [src: metal_specificity] |
| Zinc | toxic | 843/1,786 | 47.2% [src: metal_specificity] |
| Nickel | toxic | 993/2,271 | 43.7% [src: metal_specificity] |
| Aluminum | toxic | 752/1,772 | 42.4% [src: metal_specificity] |
| Mercury | toxic | 35/107 | 32.7% [src: metal_specificity] |

An earlier analysis showed 0% specificity for Mo, W, Se and Mn, which seemed to follow from DvH's 608 non-metal experiments. A locusId type mismatch had silently excluded DvH. After the fix, the digest reports Mn 61%, Mo 61%, W 57% and Se 46%. The digest also says the experiment-count bias is real but less severe than first thought. [src: discoveries]

## Threshold robustness

The 5% sick-rate threshold is arbitrary. Results are qualitatively stable across 1-20%, but exact fractions vary. For example, about 41% are metal-specific at a 2% sick rate and about 67% at 10%. [src: metal_specificity] Gene fitness significance also depends on the |fitness| threshold and experiment count, and organisms with fewer carbon-source experiments have less power. [src: annotation_gap_discovery]

In DvH, the share of Heavy-metals important genes that are core rises from 70.6% at -3.0 and 71.2% at -2.0 to 76.7% at both -1.5 and -1.0. [src: field_vs_lab_fitness] So the core fraction for that class depends on the threshold.

## Validation and cross-checks

metal_specificity compared itself with counter_ion_effects. The latter found 39.8% overlap between metal-important and NaCl-stress genes. metal_specificity finds 14.7% of metal-important genes sick under osmotic stress, a 2.7x discrepancy. The report attributes this to its stricter threshold (fit < -1 AND |t| > 4) versus fit < -1 only, and to partly different organism sets. It reads the directional agreement as supporting both analyses. [src: metal_specificity] comprehensive_metal_ecology also reports that all five non-metal specificity-control categories are non-significant (p > 0.36; |β| < 0.006). [src: comprehensive_metal_ecology]

Validation gaps remain. Matching the counter_ion_effects methodology exactly would strengthen cross-validation. Planned validation against the Fitness Browser specificphenotype table was not completed. [src: metal_specificity] The counter_ion_effects classification was not formally tested for functional enrichment, and its SEED annotation comparison is descriptive. [src: counter_ion_effects] The metal_specificity report proposes replicating the counter_ion_effects threshold (fit < -1 without |t| > 4) to validate the osmotic overlap. [src: metal_specificity] The counter_ion_effects report proposes using COG, KEGG and PFAM annotations to test whether shared-stress genes are enriched for envelope/transport functions and metal-specific genes for metal-binding/efflux. [src: counter_ion_effects] The metal_fitness_atlas report proposes repeating conservation analysis with genes important for metals but not other stresses, to separate core stress response from metal-resistance gene evolution. [src: metal_fitness_atlas]

## Candidate-level and conservation results

In DvH, 495 unique metal-important genes split into 73 shared-stress (14.7%) and 422 metal-specific (85.3%). Shared-stress genes matter for a mean 4.1 metals per gene versus 2.5 for metal-specific genes. Among metal-specific genes, 90.5% have SEED annotations versus 78.1% of shared-stress genes. The report suggests the metal-specific set includes Ni/Fe-hydrogenase, nitrogenase regulators and metal transporters, while shared-stress genes include more uncharacterized general stress proteins. [src: counter_ion_effects]

For conservation, the metal_cross_resistance tiers follow a gradient: general-stress genes are the most conserved, metal-shared intermediate, and metal-specific least conserved. The core percentages above are close, from 89.8% to 92.0%. [src: metal_cross_resistance] A separate project reports metal tolerance genes as 88% core. [src: bacdive_metal_validation] In the Fitness Browser analysis, often-sick genes (>10% of experiments) number 15,989 and are 78% core. [src: fitness_effects_conservation] See [[concepts/gene-fitness-importance-as-a-predictor-of-pangenome-conservation]].

## Open Directions

- Test shared-stress versus metal-specific genes for functional enrichment with COG, KEGG and PFAM annotations and hypergeometric tests, closing the gap that the current comparison is descriptive.
- Run the NB05 partial correlation models in soil_metal_functional_genomics to test whether COG-metal associations are metal-specific or a generic multi-metal stress response.
- Rerun metal_specificity with the counter_ion_effects rule on matched organisms, to test whether the 14.7% versus 39.8% osmotic overlap gap is methodological.
- Repeat the conservation analysis using only genes important for metals but not other stresses, to separate core stress response from metal-resistance evolution.
- Validate the classes against the Fitness Browser specificphenotype table.
- Sweep the sick-rate threshold finely, with per-organism experiment counts, to see where per-metal rankings change.
