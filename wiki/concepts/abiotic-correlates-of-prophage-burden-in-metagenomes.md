---
type: "Concept"
description: "Whether taxonomy-inferred prophage burden in environmental metagenomes correlates with abiotic variables such as pH and temperature, and whether this agrees with pangenome-based enrichment; covers inference caveats."
sources: ["summaries/functional_dark_matter__REPORT.md", "summaries/harvard_forest_warming__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Abiotic correlates of prophage burden in metagenomes

This page asks whether prophage burden inferred from taxonomy in environmental metagenomes tracks abiotic variables such as pH and temperature, and whether that agrees with pangenome-based enrichment. In the prophage_ecology report, 57 module-abiotic correlations were significant, with pH and temperature the strongest predictors. The evidence is correlational, and the inference method has not been independently validated for prophage genes. [src: prophage_ecology]

## Literature Context

The two candidate papers do not test the hub's central question. Neither relates taxonomy-inferred prophage burden in metagenomes to pH or temperature, and neither checks the genus-level inference. They give only indirect context on prophage biology in specific environments.

One study of coral mucus reports that rising sea surface temperature promotes the spread of Vibrio species, which cause disease in many marine organisms [PMID 38366190](https://pubmed.ncbi.nlm.nih.gov/38366190/). The authors identified two phage species that infect Vibrio mediterranei by combining cultivation and metagenomic approaches. They also suggest that lytic Vibrio infections could trigger prophage induction, which might spread genetic elements such as virulence factors in the mucus layer [PMID 38366190](https://pubmed.ncbi.nlm.nih.gov/38366190/). This is a suggestion from one host-associated system, not a measured link between temperature and prophage content. It is compatible with the corpus's interpretation that induction triggers could explain environmental correlations. It does not test that interpretation, and it concerns induction by infection rather than by pH or temperature shifts.

A genome report on the Arthrospira/Limnospira strain O9.13F, isolated from an alkaline, winter-freezing Siberian lake, is relevant to the pH discussion only loosely. The authors confirmed the absence of plasmids and functional prophage sequences in that single genome [PMID 34943919](https://pubmed.ncbi.nlm.nih.gov/34943919/). The strain is also haloalkalotolerant, and it grew best at 20 °C, below the 35 °C reported as optimal for other strains of the genus [PMID 34943919](https://pubmed.ncbi.nlm.nih.gov/34943919/). One isolate cannot support or refute a population-level trend. Still, it shows that an organism from an alkaline environment can lack functional prophages. That sits uneasily with any assumption that alkalinity is uniformly associated with higher burden. It is a single-genome observation, so it is a caution and not a contradiction.

The corpus's own findings are not tested by these papers. The report found 57 significant module-abiotic correlations across 6,365 samples, with pH and temperature the strongest predictors. Its pangenome cross-validation was partial, covering modules B, C and G. Its suggestion that alkaline environments may favor lysogeny is untested here, and the candidate papers neither confirm nor refute it. The corpus's claims are therefore novel relative to this evidence. The inference caveats stay open: genus-level conservation of prophage content, and the lack of validation for prophage genes. The coral work supports one of the corpus's proposed follow-ups, which is cross-referencing environment-enriched modules with induction triggers. Direct detection of prophages in assemblies is still needed to ground the inference.

## Prophage burden and abiotic variables in NMDC

The prophage_ecology report applied genus-level pangenome-derived prophage burden scores to 6,365 NMDC metagenomic samples. It used two-tier taxonomy mapping: a [[entities/gtdb|GTDB]] metadata bridge and taxonomy_dim genus matching. Median matching coverage was 87.2%, and the analysis found 57 significant module-abiotic correlations (FDR, false discovery rate, < 0.05). The report calls hypothesis H1d supported, with pH and temperature the strongest predictors. [src: prophage_ecology]

Reported Spearman rho values:

| Module set | Variable | rho |
|---|---|---|
| Packaging | pH | 0.519 [src: prophage_ecology] |
| All modules | pH | 0.474 [src: prophage_ecology] |
| All modules | temperature | 0.399 [src: prophage_ecology] |
| All modules | depth | 0.361 [src: prophage_ecology] |
| All modules | total nitrogen | 0.333 [src: prophage_ecology] |

The report reads the pH result as suggesting that alkaline environments may favor lysogeny, consistent with pH-sensitive stress-induced prophage induction. This is an interpretation, not a tested mechanism. To explain the pH and temperature correlations mechanistically, the report proposes cross-referencing environment-enriched modules with prophage induction triggers (SOS response, pH stress, temperature shifts). It also proposes using NMDC longitudinal samples, if available, to test within-site temporal change in prophage burden, which would give evidence beyond cross-sectional correlations. [src: prophage_ecology]

## Agreement with pangenome enrichment

The NMDC results partly agree with pangenome enrichment. B_head_morphogenesis, C_tail and G_anti_defense were significant in both analyses. Four modules (A_packaging, D_lysis, E_integration, F_lysogenic_regulation) were NMDC-significant but not pangenome-enriched beyond phylogenetic expectation. The report attributes this to their near-universal presence masking environment-specific pangenome variation. [src: prophage_ecology] See [[concepts/environmental-structuring-of-prophage-gene-modules-beyond-host-phylogeny]].

## Results from other NMDC analyses

These are separate analyses of different inferred traits, so their effect sizes are stated on their own and not compared directly with the prophage results. The phb_granule_ecology report found significant but small abiotic correlations (|rho| < 0.12). Its PHB (polyhydroxybutyrate) inference scores correlated with temperature (rho = +0.088, p = 1.86 x 10^-12) and pH (rho = +0.049, p = 7.95 x 10^-5). That report suggests the modest effects arise because NMDC abiotic measurements are point-in-time snapshots, not measures of temporal variability. [src: phb_granule_ecology] In functional_dark_matter, pH-phenotype carrier abundance correlated with pH as expected (rho +0.157, n 4,366, FDR 7.4e-25). [src: functional_dark_matter] See also [[concepts/metagenome-based-cross-validation-of-genomic-trait-predictions]].

## Inference caveats

- Taxonomy-based inference assumes genus-level conservation of prophage content, which may fail for recently acquired or lost prophages. [src: prophage_ecology]
- The approach was validated for the PHB granule ecology project but not independently for prophage genes. [src: prophage_ecology]
- The prophage_ecology classifier over-counts by design. Terms such as integrase, holin and endolysin also match non-phage bacterial genes, such as host integrases and cell-wall lysins. [src: phage_defense_arsenal]
- The functional_dark_matter report says its high NMDC abiotic correlation rate likely reflects confounding. Carrier genera (Pseudomonas, Klebsiella, Bacteroides) are abundant and ubiquitous, so they correlate broadly with abiotic variables regardless of condition class. [src: functional_dark_matter]
- The phage_defense_arsenal report calls its categorical phylum control coarse. It leaves open whether the pattern is independent of shared ancestry or partly a within-genus pattern amplified to look cross-phylum. [src: phage_defense_arsenal]
- In harvard_forest_warming, abiotic_features were all zeros through an NMDC parsing artifact, leaving only the +5°C treatment label as an environmental contrast. [src: harvard_forest_warming]

## Open Directions

- Validate taxonomy-based prophage burden inference against prophage calls from the metagenomes themselves, to close the validation gap.
- Refit the pH and temperature correlations with covariates for abundant ubiquitous carrier genera, or within genus strata, to test confounding.
- Use a phylogenetic mixed model in place of categorical phylum control to test independence from shared ancestry.
- Cross-reference environment-enriched modules with prophage induction triggers.
- Test within-site temporal change in prophage burden using NMDC longitudinal samples, if available.
