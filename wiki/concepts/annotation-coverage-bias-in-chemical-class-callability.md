---
type: "Concept"
description: "Covers whether the chemical class or physicochemical properties of a compound predict whether its catabolism can be called from genomes, and how annotation coverage confounds this; it stops at class-level tests with small numbers of callables."
sources: ["summaries/enigma_carbon_census_1__REPORT.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/paperblast_explorer__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
---
# Annotation-coverage bias in chemical-class callability

This page asks whether a compound's chemical class or physical properties predict whether its catabolism can be called from genomes, and how annotation coverage confounds the answer. The evidence is one report, the ENIGMA Carbon Census, with only 9 callable compounds among 83. Callable compounds look smaller and simpler, and callables cluster in aromatics. The report reads this partly as an annotation-coverage ceiling, and it does not formally support a class gradient. [src: enigma_carbon_census_1]

## Literature Context

The candidate papers do not test whether chemical class or physicochemical properties predict genome-based callability of catabolism. They do bear on the annotation-coverage side of the question. One review notes that microbial metabolism is considered well understood, yet researchers still find non-canonical pathways, unforeseen reactions and unexpected metabolites that contradict the expected canon [PMID 39126421](https://pubmed.ncbi.nlm.nih.gov/39126421/). That is a general caution that annotation-based inference is incomplete. It is not a measurement of class-specific gaps.

A pathway-level comparison for trehalose metabolism in Variovorax sp. PAMC28711 is more direct. The KEGG pathway database lacked one enzyme (maltooligosyl-trehalose synthase, EC 5.4.99.15), and MetaCyc was also incomplete. RAST annotation of the whole genome found the enzymes that KEGG and MetaCyc lacked [PMID 34991451](https://pubmed.ncbi.nlm.nih.gov/34991451/). This is a single organism and a single pathway, so it shows only that the resource used shapes what can be called. A methods review of COBRA (constraint-based reconstruction and analysis) models lists identifying missing enzymatic functions in annotated genomes as a routine use of curation [PMID 34719001](https://pubmed.ncbi.nlm.nih.gov/34719001/). A fusion/fission screen in Archaea found that around 25% of the identified families lack functional annotation in both composite and split states [PMID 38700364](https://pubmed.ncbi.nlm.nih.gov/38700364/). Tools such as MetaPathPredict, which predicts KEGG module presence in incomplete genomes, address coverage gaps in the genomes themselves. They do not address gaps in compound-level annotation [PMID 38696239](https://pubmed.ncbi.nlm.nih.gov/38696239/).

Against this background, the corpus's central reading is consistent with the literature. The ENIGMA Carbon Census found that callable compounds were smaller and simpler, with median Complexity 133 versus 207 for dark compounds (p=0.034). The report treats this partly as an annotation-coverage ceiling, because KEGG, ModelSEED and genome_depot are deep for aromatics and phthalates and absent for most alkaloids and terpenoids. The candidate papers support only the general premise that database coverage is uneven and that the resource chosen changes the result. None of them shows a chemical-class gradient in coverage.

The corpus's own class-level result is null. The χ² test on the 8 enigma_isolate_call callables gave χ²=5.07, p=0.53 (df=6), so uniform coverage across classes was not rejected. With about 9 callables in 83 compounds, the design is underpowered, and the descriptor contrasts use uncorrected p values. The literature here neither confirms nor contradicts these class-level numbers. The link between simplicity and annotation depth is therefore a novel, untested hypothesis in this corpus. It is not an established finding. The open directions, which regress descriptors on per-compound reaction counts and compare within aromatics, would test it. No candidate paper has done that.

## Physicochemical contrasts

The report resolved PubChem physicochemical descriptors for all 83 census compounds and contrasted callable with dark compounds. Callable compounds were smaller and structurally simpler. Median Complexity was 133 versus 207 for dark compounds (p=0.034). Median MolecularWeight was 152 versus 179 (p=0.066). Median HeavyAtomCount was 11 versus 13 (p=0.057). Callable compounds were directionally more polar, with TPSA 57 versus 41 and H-bond donors 2 versus 1. [src: enigma_carbon_census_1]

These contrasts are directional and descriptive only. With n=9 callable, they used [[entities/mann-whitney-u-test|Mann–Whitney]] tests with uncorrected p values, so they are not calibrated significance. [src: enigma_carbon_census_1]

## Annotation coverage as confounder

The report says the simplicity pattern is at least as much an annotation-coverage ceiling as a biological-bioavailability effect. KEGG, ModelSEED and genome_depot annotate simple, common, pollutant-adjacent aromatics, so "callable" tracks simplicity partly because the knowledge base does. [src: enigma_carbon_census_1]

The same reading fits the class pattern. The report describes census darkness as biased by chemical class, with alkaloids and terpenoids dark and aromatics callable. It did not find bias by sampling source, with groundwater 90% and necromass 88% dark. Catabolic knowledge in the queried resources is deep for the aromatic/phthalate subset and absent for most alkaloids and terpenoids. The aromatic/phthalate concentration is unaffected by the xanthine caveat. Its direction matches curated biodegradation knowledge and KEGG coverage. [src: enigma_carbon_census_1] See also [[concepts/resource-darkness-of-compound-catabolism]] and [[concepts/confounding-of-compound-source-with-chemical-class]].

## Class-level test: null result

The pre-registered null of uniform coverage across classes was not rejected. A χ² test on the 8 enigma_isolate_call callables by class gave χ²=5.07, p=0.53 (df=6). [src: enigma_carbon_census_1] Callable counts by class were:

| Class | Callable / compounds |
|---|---|
| Shikimates | 5/25 [src: enigma_carbon_census_1] |
| Alkaloids | 2/26 [src: enigma_carbon_census_1] |
| Terpenoids | 1/17 [src: enigma_carbon_census_1] |
| Fatty acids | 0/10 [src: enigma_carbon_census_1] |
| Polyketides | 0/2 [src: enigma_carbon_census_1] |
| AA/Peptides | 0/2 [src: enigma_carbon_census_1] |
| mixed | 0/1 [src: enigma_carbon_census_1] |

Adding the measured-fitness lauric acid (Fatty acids 1/10) does not change the verdict. The report concludes that H1 is not formally supported. The per-class Tier-0 list remains a descriptive enrichment-design deliverable. With about 9 callables across 83 compounds, the design is underpowered. Its directional pattern is also confounded with which classes KEGG, ModelSEED and genome_depot annotate. [src: enigma_carbon_census_1]

## Related coverage caveats from other reports

- The SSO report recommends checking its genus-annotation coverage gap against class-level traits with 78% coverage, which show consistent redox patterns. [src: enigma_sso_asv_ecology]
- The NEON report treats its pathway-class distribution as a lower bound. Additional novel limonene-pathway carriers are likely hidden by annotation-coverage gaps. [src: neon_mag_functional_discovery]
- A pathway report notes that genes lacking KEGG annotations or carrying incorrect ones are missed. This may underestimate genes per pathway. [src: pathway_capability_dependency]
- The BacDive-based FW300 report cautions that compound coverage varies from 1 to 51 strains under per-strain consensus. Raw record counts can be higher because of duplicate entries per strain. [src: fw300_metabolic_consistency]
- The gene_function_ecological_agora report ran an annotation-density residualization. It found producer_z bias-immune (R²=0.000). It found a small consumer_z bias (R²=0.053) that changes no verdict. [src: gene_function_ecological_agora] See [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]].
- The paperblast_explorer report describes Stoeger and colleagues as showing that gene attention can be predicted from chemical, physical and biological properties. It says this makes the bias systematic, not random. [src: paperblast_explorer]
- The genotype_to_phenotype_enigma report calls failure to predict continuous growth parameters a fundamental biological limitation, not a data problem. KO (KEGG ortholog) presence/absence says whether an organism can use a substrate, not how fast. [src: genotype_to_phenotype_enigma]
- The essential_metabolome report states that all amino acids can be catabolized as carbon sources. [src: essential_metabolome] The census had 0/2 callable AA/Peptides. [src: enigma_carbon_census_1]

## Open Directions

- Repeat the physicochemical contrast on a larger compound panel with more callables. This would let a corrected test replace the n=9 directional result.
- Compare callable status with a per-compound count of KEGG, ModelSEED and genome_depot annotations. This would separate annotation coverage from biological simplicity.
- Test whether the callable-versus-dark simplicity pattern holds among compounds with measured-fitness evidence. See [[concepts/measured-fitness-as-independent-evidence-of-carbon-utilization]]. Fitness evidence does not depend on curated annotation.
- Rerun the class χ² test with enough compounds per class, or with merged sparse classes (polyketides, AA/Peptides, mixed). The current expected counts are small.
