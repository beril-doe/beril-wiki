---
type: "Concept"
description: "Whether amino acid pathway completeness depends on accessory genes and community metabolite sharing, as Black Queen gene loss predicts; stops at genomic and NMDC soil evidence."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/discoveries.md", "summaries/essential_genome__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Black Queen dynamics in amino acid biosynthesis

This page asks whether amino acid pathway completeness depends on accessory genes and on community metabolite sharing, as the [[entities/black-queen-hypothesis|Black Queen Hypothesis]] (BQH) predicts. The evidence is genomic and from NMDC soil samples. It gives weak but consistent community-scale support in environmental soil microbiomes, and freshwater is untested. [src: nmdc_community_metabolic_ecology] A separate pan-bacterial GapMind comparison finds that amino acid pathway completeness depends on accessory genes in a substantial fraction of bacteria, which the report reads as direct evidence for Black Queen dynamics. [src: pathway_capability_dependency]

## Literature Context

The one candidate paper bears on the Black Queen idea that biosynthetic genes can be lost when the nutrient is available from the environment. It analysed 949 metabolic networks and found that auxotrophies are likely highly prevalent in both symbiotic and free-living bacteria [PMID 24910088](https://pubmed.ncbi.nlm.nih.gov/24910088/). That finding is a genome-scale inference from metabolic networks. It does not measure auxotrophy directly.

The same study tested whether selection could explain such loss. It competed 20 auxotrophic mutants of Escherichia coli and Acinetobacter baylyi against the prototrophic wild type, with the focal nutrient present. The mutants covered amino acids, vitamins and nucleobases. Virtually all of them showed a concentration-dependent growth advantage of around 13% [PMID 24910088](https://pubmed.ncbi.nlm.nih.gov/24910088/). The fitness effect depended on which gene in a pathway was deleted. It also differed between the two species for the same gene [PMID 24910088](https://pubmed.ncbi.nlm.nih.gov/24910088/). The authors conclude that adaptive benefits could drive the loss of conditionally essential biosynthetic genes. This is laboratory evidence from two species. The abstract does not report tests in communities or natural environments.

The corpus's genomic results are consistent with this picture. In the pan-bacterial GapMind comparison, amino acid pathways showed the largest gaps between all-genes and core-only completeness, about 0.14 for leucine, valine, arginine, lysine and threonine. This means completeness depends on genes that are not universally present within a species. That is a precondition for loss, but it does not show the selective advantage the candidate paper measured. The corpus supplies variation across strains in nature. The candidate paper supplies a possible mechanism for losing a gene in the laboratory. The corpus does not test that mechanism.

The NMDC soil result is also directionally consistent with environmental supply favouring loss. Community pathway completeness tended to be lower where ambient amino acid intensity was higher, with 11 of 13 pathways negative (sign test p = 0.011). Only leucine and arginine passed FDR correction. This extends the candidate paper's nutrient-dependence from single-species competition to community-weighted soil data. The extension is weak, because the dataset is nearly single-study and it is correlational. The paper's costly-loss logic fits the leucine and arginine signals, but the paper does not compare costs across amino acids. The corpus's energy-cost reading is therefore its own interpretation. The soil ipdC–tryptophan reversal (OR = 0.30, p = 0.02), which the report calls hypothesis-generating, is likewise compatible with exudate-supplied nutrients relaxing selection. It is untested against the candidate paper's mechanism. Nothing in the candidate paper conflicts with the corpus.

## Community-scale evidence from NMDC soil

The NMDC analysis extends the Black Queen idea to community-weighted scores at landscape scale across diverse soil samples. The report says taxon-level amino acid auxotrophy patterns aggregate into measurable ecosystem-level signals. It states that community-level amino acid biosynthesis completeness negatively predicts ambient amino acid concentrations, even in noisy cross-study environmental data. It reads this as suggesting that community metabolic potential predicts ecosystem chemistry beyond taxonomic composition alone. [src: nmdc_community_metabolic_ecology]

Across 13 testable amino acid pathways, 11 (85%) had negative [[entities/spearman-rank-correlation|Spearman]] correlations between community pathway completeness and ambient amino acid metabolite intensity, the direction BQH predicts. [src: nmdc_community_metabolic_ecology] A binomial sign test gave p = 0.011, which the report reads as a weak but consistent community-scale signal. [src: nmdc_community_metabolic_ecology, discoveries] The report calls this weak but consistent support for community-scale Black Queen dynamics in environmental soil microbiomes. [src: nmdc_community_metabolic_ecology]

Two pathways pass false discovery rate (FDR) correction (Benjamini-Hochberg, BH):
- Leucine: r = −0.390, p = 0.002, q = 0.022, n = 62. [src: nmdc_community_metabolic_ecology, discoveries]
- Arginine: r = −0.297, p = 0.007, q = 0.049, n = 80. [src: nmdc_community_metabolic_ecology, discoveries]

The report notes that both pathways are energetically expensive to synthesize (leucine 37 ATP (adenosine triphosphate) equivalents, arginine 26). It calls this consistent with the BQH prediction that costly functions are most likely lost when environmental supply is reliable. [src: discoveries, nmdc_community_metabolic_ecology] See also [[entities/leucine-biosynthesis]] and [[entities/arginine]].

Other pathways were not significant after FDR correction. Each list item gives n, Spearman r and q (BH):
- met: n = 18, r = −0.496, q = 0.117. [src: nmdc_community_metabolic_ecology]
- trp: n = 44, r = −0.294, q = 0.136. [src: nmdc_community_metabolic_ecology]
- thr: n = 23, r = −0.271, q = 0.393. [src: nmdc_community_metabolic_ecology]
- phe: n = 88, r = −0.159, q = 0.303. [src: nmdc_community_metabolic_ecology]
- val: n = 54, r = −0.151, q = 0.446. [src: nmdc_community_metabolic_ecology]
- ser: n = 59, r = −0.061, q = 0.762. [src: nmdc_community_metabolic_ecology]
- asn: n = 73, r = −0.061, q = 0.762. [src: nmdc_community_metabolic_ecology]
- ile: n = 18, r = −0.057, q = 0.823. [src: nmdc_community_metabolic_ecology]
- chorismate: n = 65, r = −0.038, q = 0.823. [src: nmdc_community_metabolic_ecology]
- gly: n = 114, r = +0.081, q = 0.562. [src: nmdc_community_metabolic_ecology]
- tyr: n = 26, r = +0.419, q = 0.117. [src: nmdc_community_metabolic_ecology]

Methionine has the largest effect but is underpowered. The report predicts that a larger metabolomics dataset would likely reach significance. [src: discoveries, nmdc_community_metabolic_ecology] Glutamine (n = 4) and proline (n = 9) were skipped. Cysteine, histidine and lysine are untestable because their compounds were not detected, and KEGG compound IDs (identifiers) are only 2% annotated in the NMDC data. [src: nmdc_community_metabolic_ecology]

### Robustness

The leucine signal survives soil-only stratification (q = 0.022 unchanged). All leucine samples are soil. [src: nmdc_community_metabolic_ecology, discoveries] Arginine loses FDR significance in soil-only data (r = −0.264, q = 0.117, n = 78) but keeps its direction. The soil-only sign test is unchanged at 11/13 negative, p = 0.011. Excluding the 6-sample second study gives arginine r = −0.264, p = 0.019, which the report reads as showing the minor study does not drive the signal. [src: nmdc_community_metabolic_ecology] Study-level blocking was also done, but the dataset is 95% single-study. [src: discoveries] For wider context see [[concepts/confounding-and-robustness-in-environmental-metabolomics-genomics-association]].

### Outliers and proxy caveats

Tyrosine is a non-significant anti-BQH outlier (r = +0.419). [src: nmdc_community_metabolic_ecology] The report suggests alternative sources such as phenylalanine hydroxylation. [src: discoveries, nmdc_community_metabolic_ecology] Phenylalanine completeness is not captured by the tyrosine score, so tyrosine supply may decouple biosynthesis from pool size. See [[entities/tyrosine-biosynthesis]]. The chorismate result (r = −0.038) should be read cautiously, because its upstream intermediate proxies reflect precursor availability rather than chorismate pool size. Isoleucine is the 13th testable pathway and is nonsignificant. [src: nmdc_community_metabolic_ecology]

### Proposed follow-up

The report proposes replication across additional NMDC studies with paired taxonomy and metabolomics, to test whether the leucine and arginine signals generalise. It also proposes obtaining or generating metabolomics for the 33 Freshwater samples, to test whether BQH dynamics differ between aquatic and terrestrial communities. [src: nmdc_community_metabolic_ecology]

## Accessory-gene and genomic context

Accessory genes contribute directly to pathway completeness, according to the core-versus-all completeness analysis. That analysis compares GapMind completeness using only core pangenome genes (sequence_scope = 'core') with completeness using all genes (sequence_scope = 'all'). The pathways with the greatest accessory dependence are all amino acid biosynthesis routes. Amino acid pathways consistently show the largest gaps, so their completeness depends on genes not universally present within a species. Carbon source utilization pathways tend to show smaller gaps, perhaps because carbon catabolism genes are universally present or universally absent. [src: pathway_capability_dependency]

Pan-bacterial GapMind completeness for the top five pathways:

| Pathway | All genes | Core only | Gap |
|---|---|---|---|
| Leucine (leu) | 0.614 | 0.468 | 0.146 [src: pathway_capability_dependency] |
| Valine (val) | 0.614 | 0.468 | 0.146 [src: pathway_capability_dependency] |
| Arginine (arg) | 0.613 | 0.472 | 0.141 [src: pathway_capability_dependency] |
| Lysine (lys) | 0.804 | 0.664 | 0.140 [src: pathway_capability_dependency] |
| Threonine (thr) | 0.803 | 0.663 | 0.140 [src: pathway_capability_dependency] |

For these five pathways, approximately 14% of species-level pathway completeness comes from accessory genes. [src: pathway_capability_dependency, discoveries] The report interprets this as strains within a species differing in biosynthetic capability, a precondition for Black Queen dynamics in which functions become community-level public goods. It names leucine, valine, arginine and lysine as the most common candidates for community-level metabolic sharing. [src: pathway_capability_dependency]

At the pan-bacterial scale (2,810 species with 10+ genomes), species with more variable pathways have more open pangenomes (partial Spearman rho=0.530, p=2.83e-203 controlling for genome count). The report considers this consistent with the BQH prediction that pathway gene loss is ongoing. It also proposes that pathway gene loss may be constrained by the breadth of environmental conditions a species encounters, not just mean fitness under one condition. It reframes BQH as a continuum of pathway dependency varying with environmental context, rather than a binary of needed versus genomic baggage. [src: pathway_capability_dependency]

The essential-genome report interprets variable essentiality as depending on genomic context, including paralogs, alternative pathways or compensatory accessory-genome functions. [src: essential_genome] Costly+dispensable genes are proposed as Black Queen candidates, but they are mostly selfish elements rather than metabolic genes. They may represent an earlier stage before gene loss. [src: costly_dispensable_genes]

### Other genomic results on amino acid pathways

These results bear on amino acid pathways in genomes, and several suggest that completeness is common:
- Amino acid pathways are 97.4% conserved across 1,796 lung Pseudomonas aeruginosa genomes, with zero CF (cystic fibrosis) vs non-CF pathway differences. [src: cf_formulation_design]
- Arginine, histidine, serine and glutamate pathways remain >99.5% complete in P. aeruginosa despite loss of plant sugars. [src: pseudomonas_carbon_ecology]
- 17 of 18 amino acid pathways are present in all 7 organisms in a GapMind analysis (100% within this sample). [src: essential_metabolome]
- In 6 of 7 organisms (85.7%) all 18 pathways are complete, which the report reads as suggesting amino acid prototrophy is ancestral for free-living bacteria. [src: essential_metabolome]
- Among 735 pathway-organism pairs, 467 (63.5%) were active, 220 (29.9%) intermediate and 48 (6.5%) latent. [src: metabolic_capability_dependency]
- Amino acid biosynthesis shows a genome-streamlining signature (β = −0.034) at the same or greater magnitude than the metal-gene set. [src: comprehensive_metal_ecology]
- The report interprets amino acid pathways as largely essential, because organisms cannot scavenge every amino acid in all conditions tested. [src: metabolic_capability_dependency]

Whether predicted-complete pathways are actually essential for viability remains open. [src: essential_metabolome] See [[concepts/conservation-of-amino-acid-biosynthesis-pathways-across-bacteria]].

### Tryptophan in soil plant-growth-promoting bacteria

Within soil/rhizosphere species (n = 1,039), the association between tryptophan completeness and ipdC reversed (OR (odds ratio) = 0.30, p = 0.02), so complete species were less likely to carry ipdC. The report hypothesizes that soil-associated PGPB obtain tryptophan from root exudates, which relaxes selection for autonomous biosynthesis while ipdC is kept for IAA production from plant-supplied substrate. It calls this consistent with soil PGPB obtaining aromatic amino acids from plant exudates rather than synthesizing them de novo. It treats the reversal as hypothesis-generating rather than conclusive. [src: pgp_pangenome_ecology]

## Cross-feeding context

Yousif et al. (2025) are cited as finding common obligate metabolite cross-feeding in soil communities, with amino acids as key exchanged currency. Pleiotropic amino acid biosynthesis genes in FW300-N2E3 are interpreted as housekeeping fitness, not substrate-specific metabolism. [src: fw300_metabolic_consistency] A prediction from KO (KEGG ortholog) content across 727 genomes reached AUC (area under curve) 0.78 for binary amino acid/nucleoside growth, but growth rate was not predictable. [src: genotype_to_phenotype_enigma]

## Tensions

- Strong conservation and apparent essentiality of amino acid pathways [src: cf_formulation_design, essential_metabolome, metabolic_capability_dependency, pseudomonas_carbon_ecology] sit beside only weak community-scale support for BQH dynamics. [src: nmdc_community_metabolic_ecology] That support rests on negative correlations between community completeness and metabolite intensity, significant after FDR correction only for leucine and arginine. [src: nmdc_community_metabolic_ecology]
- Arginine is FDR-significant in the full cohort [src: nmdc_community_metabolic_ecology] but not in soil-only data. [src: nmdc_community_metabolic_ecology]

## Open Directions

- Replicate the analysis in additional NMDC studies with paired taxonomy and metabolomics, to test whether the leucine and arginine signals generalise.
- Obtain or generate metabolomics for the 33 Freshwater samples, to compare aquatic and terrestrial BQH dynamics.
- Add power for methionine with a larger metabolomics set.
- Include phenylalanine completeness when testing tyrosine, to check the hydroxylation explanation.
- Test whether per-species accessory-gene dependence for leu, arg and val predicts community-level completeness and metabolite intensity in the NMDC samples.
