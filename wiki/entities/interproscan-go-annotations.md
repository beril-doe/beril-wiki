---
type: "Dataset"
description: "InterProScan-derived GO term annotations for pangenome cluster representatives, giving uniform coverage of Fitness Browser genes."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/discoveries.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
aliases: ["interproscan_go"]
---
# InterProScan GO annotations

InterProScan GO annotations (alias interproscan_go) are Gene Ontology (GO) term annotations for pangenome cluster representatives, stored in the interproscan_go table of [[entities/kbase-ke-pangenome]]. They give uniform coverage of Fitness Browser (FB) genes. The strongest evidence comes from one project, the antimicrobial resistance (AMR) cofitness analysis, where they turned a null enrichment result into a significant one. [src: amr_cofitness_networks]

## Key facts

- The kbase_ke_pangenome interproscan_go table provides per-cluster GO term annotation. [src: gene_function_ecological_agora]
- The AMR cofitness report draws GO terms from interproscan_go, Pfam domains from interproscan_domains, and KEGG orthology from bakta_annotations, for FB gene clusters. See [[entities/pfam-domain-annotations]] for the domains. [src: amr_cofitness_networks]
- The generated file data/fb_interproscan_go.csv holds 438,000 rows of InterProScan GO terms for FB gene clusters. [src: amr_cofitness_networks]
- Gene coverage is 68%, which the report calls 3.6× better than old SEED annotations. [src: amr_cofitness_networks, discoveries]

## Comparison with old annotations in the AMR cofitness analysis

Uniform, higher coverage changed what the analysis could detect. The comparison gives these values for old SEED/KEGG annotations versus InterProScan GO:

- Coverage: 40–80% per organism, variable, versus 60% uniform across all genes. [src: amr_cofitness_networks]
- Enrichment tests significant at FDR<0.05 (false discovery rate): 0 / 280 versus 35 / 3,193. [src: amr_cofitness_networks]
- GO terms found in ≥3 organisms: 0 versus 6 (flagella, amino acid biosynthesis). [src: amr_cofitness_networks]
- P-value for cross-mechanism Jaccard exceeding within-mechanism Jaccard: 1.0 versus 4.3×10⁻¹³. [src: amr_cofitness_networks]

The comparison table gives 60% coverage and the report text gives 68%. The report states both, and they are not reconciled here. [src: amr_cofitness_networks]

The report concludes that genome-wide cofitness analyses need high-coverage, uniformly computed functional annotations, and that InterProScan on pangenome cluster representatives provides them. It states that InterProScan GO transformed a null result into a significant one, and reads this as showing that legacy annotations are insufficient for functional genomics. [src: amr_cofitness_networks] The central digest repeats that the AMR cofitness enrichment is undetectable with old FB SEED annotations (0/280 significant). [src: discoveries] This is a result from one project. See [[concepts/annotation-coverage-and-resolution-in-genome-wide-cofitness-analysis]] and [[summaries/amr_cofitness_networks__REPORT]].

## Use in other projects

In the plant microbiome analysis, the plant-enriched ortholog group (OG) annotation covered 48/50 OGs with GO terms, comprising 699 unique terms. [src: plant_microbiome_ecotypes] See [[concepts/functional-characterization-of-plant-enriched-gene-families]].
