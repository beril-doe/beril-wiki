---
type: "Concept"
description: "Ortholog families with metal fitness phenotypes across organisms, whether specificity classes match metal-resistance annotations, and how unannotated candidate families differ in specificity, pleiotropy and pangenome conservation; stops at predictions awaiting validation."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/bacdive_metal_validation__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/discoveries.md", "summaries/functional_dark_matter__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/metal_specificity__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md"]
---
# Conserved metal-phenotype gene families and novel metal-tolerance candidates

This page asks which ortholog families carry metal fitness phenotypes in several organisms, whether their specificity class matches metal-resistance annotations, and how unannotated candidate families differ from annotated ones. The evidence is a cross-species atlas built from fitness data. Its candidate predictions rest on that data alone and await experimental validation. [src: metal_fitness_atlas] See [[entities/metal-fitness-atlas]] for the atlas itself.

## Conserved metal-phenotype families

Of 2,891 ortholog groups with metal phenotypes, 1,182 are conserved across ≥2 organisms and 601 across ≥3 organisms. The most broadly conserved family, OG00128, spans 17 organisms and 9 metals. The atlas report presents the 1,182 families as cross-species functional markers for metal biology. It also calls them the first cross-species metal fitness atlas, extending Price et al. (2018). [src: metal_fitness_atlas]

Families with metal phenotypes in more organisms tend to have higher pangenome conservation (% core). The report reads this as consistent with fundamental cellular processes. [src: metal_fitness_atlas] A separate report found metal tolerance genes to be 88% core. [src: bacdive_metal_validation] The atlas report found that 87.4% of metal-fitness genes are core (OR=2.08), and another report adopted its OR-based conservation validation and cross-species aggregation framework. [src: pathway_capability_dependency] OR is the odds ratio.

Core/accessory labels carry a caveat. They depend on species-level pangenome calling with motupan, so the same gene can have different conservation status in different species. [src: prophage_amr_comobilization]

The metal_cross_resistance report identified 318 conserved cross-resistance families spanning ≥2 organisms. It calls them core multi-metal tolerance machinery and proposes them as candidates for engineering tolerance or bioremediation. In that report's pangenome gradient, general-stress genes are the most conserved, metal-shared genes are intermediate, and metal-specific genes are the least conserved. [src: metal_cross_resistance] This gradient limits the "core" reading above. Conservation depends on specificity class, so metal-specific genes are the least conserved tier. See [[concepts/conserved-multi-metal-tolerance-gene-families]].

The amr_environmental_resistome report offers an ecological explanation for conservation patterns. Efflux genes are core because they serve host-associated organisms constitutively. Metal resistance is accessory because it varies with environmental metal exposure. [src: amr_environmental_resistome]

## Do specificity classes match resistance annotations?

Partly. Among annotated genes, metal-specific genes are 1.64x more likely than general sick genes to match metal-resistance keywords such as efflux, transporter, metal, CDF and siderophore (12.2% vs 7.8%, Fisher exact OR=1.64, p=2.4e-8). The report interprets this as confirming that metal-specific genes are genuine metal tolerance determinants rather than general stress genes that also affect metal survival. General sick genes show slightly higher enrichment for general-stress keywords such as DNA repair, cell wall and chaperone (13.7% for metal-specific vs 11.5% for general sick). The report concludes that the classification captures biologically meaningful categories. [src: metal_specificity]

| Class | Metal-resistance keywords | General-stress keywords | Annotated genes |
|---|---|---|---|
| Metal-specific | 12.2% | 13.7% | 3,344 [src: metal_specificity] |
| Metal+stress | 8.9% | 6.5% | 495 [src: metal_specificity] |
| General sick | 7.8% | 11.5% | 2,573 [src: metal_specificity] |

The match is modest: most metal-specific genes carry no resistance keyword. [src: metal_specificity] See [[concepts/metal-specific-versus-pleiotropic-stress-gene-classification]].

## Novel candidate families

The atlas identifies 149 novel candidates. These are families with conserved metal fitness phenotypes across ≥2 organisms but without full functional annotation. They split into 89 truly unknown, 43 with DUF/UPF domains and 17 with partial hints such as "transporter" or "hydrolase". [src: metal_fitness_atlas]

### Specificity and pleiotropy

Novel candidates are less metal-specific than annotated families. 45.6% have a dominant specificity of metal-specific, against 58.2% for annotated families (Fisher exact OR=0.60, p=0.003). The report attributes this to the composition of the novel set. Many candidates come from deeply profiled organisms (DvH, Btheta, psRCH2). Their high experiment counts give more chances to detect pleiotropy and push genes toward "general sick". [src: metal_specificity]

Within the set, the metal_specificity report gives per-candidate values:

| Candidate | Orgs, metals | Metal-specific/total | Fraction | Mean sick rate |
|---|---|---|---|---|
| UCP030820 (OG01015) | 3, 7 | 2/3 | 67% | 0.021 [src: metal_specificity] |
| YebC (OG01383) | 11, 6 | 7/12 | 58% | 0.056 [src: metal_specificity] |
| DUF1043/YhcB (OG03264) | 6, 5 | 3/6 | 50% | 0.054 [src: metal_specificity] |
| UPF0042/RapZ (OG02094) | 8, 7 | 2/8 | 25% | 0.130 [src: metal_specificity] |
| MlaD (OG04003) | 4, 4 | 1/4 | 25% | 0.113 [src: metal_specificity] |
| YfdZ (OG00391) | 7, 9 | 2/13 | 15% | 0.268 [src: metal_specificity] |
| YrbC (OG02233) | 8, 4 | 1/9 | 11% | 0.234 [src: metal_specificity] |
| YrbE (OG03534) | 6, 5 | 0/6 | 0% | 0.190 [src: metal_specificity] |
| DUF39 (OG08209) | 2, 8 | 0/2 | 0% | 0.637 [src: metal_specificity] |

UCP030820 is an oxidoreductase candidate and DUF1043-YhcB is a cell division protein candidate. [src: discoveries] The report prioritizes UCP030820, YebC and DUF1043 for their high metal-specificity (50-67%), low pleiotropy and validation across multiple species. [src: metal_specificity]

Breadth across metals does not imply specificity. DUF39 spans 8 metals but has 0% metal-specificity and a sick rate of 0.64, so it looks like a general fitness factor. YfdZ and the Mla/Yrb system are more pleiotropic, sick under many non-metal conditions, and are deprioritized. [src: discoveries, metal_specificity] The report ties YfdZ's high sick rate (0.268) to its known role in alanine biosynthesis. It ties the Mla defects to outer membrane integrity under diverse stresses. [src: metal_specificity]

### A hypothesis for YebC

Ignatov et al. (2025) showed that YebC is a translation factor that resolves ribosome stalling at polyproline motifs. Many metal homeostasis proteins have proline-rich cytoplasmic loops. These include CopA, ZntA, CzcD and metal-binding chaperones. [src: metal_specificity] The report therefore hypothesizes that metal-induced demand for these transporters creates a translation bottleneck that YebC resolves. Under non-metal conditions the transporters are not highly expressed, so YebC would be dispensable. [src: discoveries, metal_specificity] This is a hypothesis and has not been tested. See [[entities/yebc]].

## Predictions awaiting validation

The candidate predictions come solely from cross-species fitness data. [src: metal_fitness_atlas] A related report counts 65 dark gene ortholog groups with conserved phenotypes that no single organism could identify. [src: functional_dark_matter] The atlas report states that the 149 candidates could be validated directly in organisms where they are predicted to be important. Two organisms each have 54 novel candidate genes but were tested only against iron. A standard metal panel would validate or refute those predictions. [src: metal_fitness_atlas]

The atlas report proposes PaperBLAST, InterPro and AlphaFold structural prediction to characterize the 89 truly unknown and 43 DUF-domain families. [src: metal_fitness_atlas] The metal_specificity report proposes AlphaFold predictions to find metal-binding sites in UCP030820, YebC and DUF1043. [src: metal_specificity]

Genome-based atlas scores are predictions, not direct tolerance measurements. Associations built on them are phenotype-to-genome, even with partial-correlation control. n_metal_clusters from the atlas explains more tolerance variance than all phenotype features combined, and substantially more than taxonomy alone. [src: bacdive_phenotype_metal_tolerance] Validation at organism scale (n = 26) lacks the power of pangenome-scale validation (42K strains). [src: metal_cross_resistance]

## Open Directions

- Annotate the 89 truly unknown and 43 DUF-domain families with PaperBLAST, InterPro and AlphaFold. This would show whether their metal roles can be guessed from sequence or structure.
- Predict metal-binding sites with AlphaFold in UCP030820, YebC and DUF1043. Binding sites would help separate direct metal roles from indirect ones.
- Test the two organisms with 54 novel candidates each, which have only been tested against iron, on the standard metal panel. This would confirm or refute their candidates.
- Re-score specificity of novel and annotated families on a matched experiment count per organism. This would show whether the lower specificity of novel candidates is only the deep-profiling effect.
- Measure proline-motif content and expression of the metal transporters in YebC-dependent organisms. This would test the translation-bottleneck hypothesis.
- Recompute core/accessory status of the conserved families under more than one pangenome calling per species. This would show how much the motupan-dependent labels shape the conservation results.
