---
type: "Gene_Or_Pathway"
description: "The aromatic catabolic pathway (pca/qui genes) that converts quinate via protocatechuate to succinyl-CoA and acetyl-CoA; it stops short of the individual protocatechuate dioxygenase enzyme and PQQ cofactor synthesis."
sources: ["summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/pitfalls.md", "summaries/respiratory_chain_wiring__REPORT.md"]
aliases: ["Quinate and protocatechuate degradation pathway", "aromatic degradation pathway", "beta-ketoadipate pathway", "pca genes", "pca/qui pathway", "protocatechuate pathway", "protocatechuate–catechol funnel", "quinate degradation"]
---
# β-ketoadipate pathway

The β-ketoadipate pathway (pca/qui genes) is the aromatic catabolic route that takes quinate through protocatechuate to succinyl-CoA and acetyl-CoA, which enter the TCA (tricarboxylic acid) cycle. [src: aromatic_catabolism_network] The evidence here comes mostly from one organism, [[entities/acinetobacter-baylyi-adp1]], plus a cross-genome census and a brief note on [[entities/pseudomonas-putida]]. See also [[entities/quinate]] and [[entities/pyrroloquinoline-quinone-biosynthesis]].

## Key facts

- In ADP1, quinate catabolism proceeds through protocatechuate to β-ketoadipate, then to succinyl-CoA and acetyl-CoA. [src: aromatic_catabolism_network]
- The ADP1 quinate-specific network includes 8 aromatic pathway genes on the route quinate → protocatechuate → β-ketoadipate → TCA cycle. [src: aromatic_catabolism_network]
- The ADP1 pathway enzymes include 4-carboxymuconolactone decarboxylase and β-ketoadipate enol-lactone hydrolase. [src: adp1_triple_essentiality]
- ACIAD1710 is 4-carboxymuconolactone decarboxylase (EC 4.1.1.44, EC = Enzyme Commission), a core pca enzyme. A keyword list that checked "muconate" but not "muconolactone" misclassified it as "Other". [src: pitfalls]
- Co-fitness analysis later recovered pcaC, the 4-carboxymuconolactone decarboxylase gene, after keyword matching had miscategorized it. [src: aromatic_catabolism_network] Its co-fitness with the Aromatic pathway was r=0.978. [src: pitfalls]
- A report describes the pathway as a signature feature of ADP1. [src: adp1_triple_essentiality]

## Phenotypes in ADP1 deletion collection

Quinate is the most robust condition in the ADP1 deletion collection, with only 1.6% of genes defective. Within that, 24 aromatic-degradation genes show extreme quinate-specific defects (mean z-score = -7.28 on quinate, near zero on other conditions). They form the dataset's only discrete phenotypic module. [src: adp1_deletion_phenotypes] This is a rare discrete exception; see [[concepts/continuous-versus-discrete-structure-of-condition-dependent-gene-essentiality]].

The top quinate-specific genes are pcaC, pcaG, pcaH, pcaB, quiA, quiB, pqqC and pqqD, covering protocatechuate/quinate degradation and PQQ (pyrroloquinoline quinone) biosynthesis. The quinate-specific set has 51 genes at spec > 0.5, z < -1. It extends to Complex I (NADH-ubiquinone oxidoreductase) subunits, which suggests that aromatic catabolism places unique demands on the electron transport chain. [src: adp1_deletion_phenotypes] One explanation in the respiratory-chain report is that β-ketoadipate ring cleavage produces succinyl-CoA and acetyl-CoA at once. This creates a concentrated NADH (reduced nicotinamide adenine dinucleotide) burst in the TCA cycle that exceeds NDH-2 reoxidation capacity. [src: respiratory_chain_wiring] See [[concepts/substrate-dependent-complex-i-requirement-and-ndh-2-compensation]].

## Regulation and operon organization

The report states that the condition-specificity of these genes aligns with Fischer et al. (2008), who showed coordinated, carbon-source-dependent regulation of ADP1 aromatic degradation operons. [src: adp1_deletion_phenotypes] The operon predictions also match the experimental map of Dal et al. (2005), including a 12-gene pca/qui operon spanning pcaIJFBDCHG-quiABC plus transport genes. [src: aromatic_catabolism_network] See [[concepts/operon-organization-versus-functional-coupling-of-pathway-support-genes]].

## Discordance with flux balance models

Aromatic degradation was strongly enriched among ADP1 genes where the flux balance analysis (FBA) predictions were discordant (OR = 9.70, q = 0.012; OR = odds ratio). 9 of 11 aromatic degradation genes were discordant. These include 4-carboxymuconolactone decarboxylase and β-ketoadipate enol-lactone hydrolase. The report calls these genes central to ADP1's well-characterized aromatic catabolism. It proposes adding aromatic compounds to the minimal-media definition, testing whether the pathway discordance resolves, and updating from measured media composition. [src: adp1_triple_essentiality] See [[concepts/systematic-blind-spots-of-flux-balance-models-for-condition-specific-requirements]].

## Distribution across organisms

The ENIGMA Carbon Census interpretation says six of the eight callable compounds route through well-characterized aromatic catabolism. Salicylate, hydroxybenzoates/-aldehyde and the two phthalates converge on protocatechuate/catechol and the β-ketoadipate pathway. That report calls the β-ketoadipate / protocatechuate–catechol funnel the canonical bacterial route for hydroxybenzoates, salicylate and phthalates. The six callable aromatics share one lower pathway and so co-occur within the aromatic block. [src: enigma_carbon_census_1] See [[concepts/co-occurrence-and-modularity-of-catabolic-capacities-across-genomes]] and [[concepts/taxonomic-distribution-of-aromatic-compound-catabolism]].

Two compounds do not fit this funnel. Phenylethylamine goes through amine oxidation to phenylacetate and the phenylacetyl-CoA (paa) pathway, which is mechanistically separate. Terephthalate proceeds via terephthalate dioxygenase to protocatechuate. Its degraders are concentrated in Pseudomonadota (Ideonella/Comamonas) and actinobacterial taxa. [src: enigma_carbon_census_1]

In the full ENIGMA/CSP (carbon source phenotypes) growth model, K01857 (pcaB, protocatechuate cycloisomerase for aromatic catabolism) is a condition-specific SHAP (Shapley additive explanations) feature. [src: genotype_to_phenotype_enigma] The respiratory-chain report describes P. putida KT2440 as a well-studied aromatic degrader that channels diverse aromatic compounds through the pathway. It says its P. putida aromatic fitness data align with published knowledge. [src: respiratory_chain_wiring]

## Open Directions

- Re-run the ADP1 FBA with aromatic compounds added to the media definition. This would show whether the 9 discordant aromatic genes become concordant.
- Test the NADH-burst explanation for Complex I dependence. For example, compare Complex I and NDH-2 mutant growth on quinate against other substrates.
- Check whether the pca/qui operon structure holds in P. putida fitness data.
