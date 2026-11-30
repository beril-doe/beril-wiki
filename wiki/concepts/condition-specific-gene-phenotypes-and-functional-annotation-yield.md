---
type: "Concept"
description: "How genes whose growth importance concentrates on one condition recover known pathways and add annotation value; stops at the per-condition specificity analysis of a single deletion collection."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/conservation_fitness_synthesis__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/discoveries.md", "summaries/functional_dark_matter__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Condition-specific gene phenotypes and functional annotation yield

In Acinetobacter baylyi ADP1, genes whose growth importance concentrates on one carbon source recover the expected metabolic pathways. They also add annotation value beyond single-condition screens. [src: adp1_deletion_phenotypes] The strongest evidence is one deletion collection in one organism, so the findings are single-organism results. Related reports add context from other organisms and datasets. See [[entities/acinetobacter-baylyi-adp1]] and [[summaries/adp1_deletion_phenotypes__REPORT]].

## Literature Context

Two candidate papers describe the resource and the biology that the hub page builds on. The first built a collection of single-gene deletion mutants for all dispensable genes of *Acinetobacter baylyi* ADP1. It obtained 2594 deletion mutants. 499 (16%) could not be obtained and are therefore candidate essential genes for life on minimal medium [PMID 18319726](https://pubmed.ncbi.nlm.nih.gov/18319726/). The authors report that this essentiality data set is 88% consistent with the *Escherichia coli* data set inferred from the Keio collection. They also report that 80% of the orthologous genes described as essential in *Pseudomonas aeruginosa* are essential in ADP1 [PMID 18319726](https://pubmed.ncbi.nlm.nih.gov/18319726/). The same work phenotyped the mutant collection systematically on a variety of carbon sources, including quinate, 2-3 butanediol and glucose, and presented the collection as a resource for forward and reverse genetics [PMID 18319726](https://pubmed.ncbi.nlm.nih.gov/18319726/). The abstract does not give a count of condition-specific genes.

The second paper combined RNA-seq transcriptomics, LC/MS metabolomics and systematic phenotyping of the same deletion collection. It compared growth on succinate with growth on quinate. The shift to quinate caused a specific transcriptional response needed to catabolize the new substrate, and also a major reorganization of the transcription pattern. More than 12% of genes were affected, most of them of unknown function. About 50% of the LC/MS-detected metabolites changed in concentration. Many unidentified compounds were present only in quinate-grown cells. The authors concluded that ADP1 metabolism involves unsuspected enzymatic reactions that await discovery [PMID 25374488](https://pubmed.ncbi.nlm.nih.gov/25374488/). These are abstract-level findings from one organism.

The corpus finding that 625 genes (31%) have a condition specificity score ≥ 1.0 is consistent with this literature. It uses the same deletion collection and the same idea, that carbon-source-specific phenotypes expose metabolism [PMID 18319726](https://pubmed.ncbi.nlm.nih.gov/18319726/). The recovery of the expected quinate pathway genes (pca genes, qui genes and PQQ biosynthesis) agrees with the quinate-specific response seen in the multiomics study [PMID 25374488](https://pubmed.ncbi.nlm.nih.gov/25374488/). The corpus's quinate-specific set also includes Complex I subunits. Neither candidate abstract mentions this, so it extends the literature as a hypothesis about electron transport demands, not as an established result. The same is true of the corpus's co-fitness assignments of uncharacterized genes (for example the two DUF proteins as candidate Complex I accessory factors). The multiomics paper does support the view that many unannotated genes are involved in quinate metabolism [PMID 25374488](https://pubmed.ncbi.nlm.nih.gov/25374488/), which fits the hub's annotation-yield argument. Neither paper contradicts the corpus. The corpus's 31% figure, its two denominators, and the cross-species FW300-N2E3 comparison are not addressed by these candidates. Those claims stand on the corpus's own evidence. See [[entities/acinetobacter-baylyi-adp1]].

## Specificity in the ADP1 deletion collection

ADP1 is absent from the Fitness Browser, so the ADP1 database is the only source of condition-specific fitness data for it in the KBase Data Lakehouse, covering 8 carbon sources. [src: acinetobacter_adp1_explorer] In the deletion-phenotype analysis, 625 genes (31%) have a condition specificity score ≥ 1.0, meaning their growth importance is concentrated on one carbon source. [src: adp1_deletion_phenotypes] The digest restates this as 31% of dispensable genes. [src: discoveries] The report reads this as nearly one-third of the dispensable genome having condition-specific importance. [src: adp1_deletion_phenotypes]

## Recovery of known pathways

The report states that the top condition-specific genes for each carbon source correspond precisely to the expected metabolic pathways. [src: adp1_deletion_phenotypes, discoveries] The digest names the same examples: urease subunits for urea, protocatechuate 3,4-dioxygenase for quinate, Entner-Doudoroff enzymes for glucose, the glyoxylate shunt for acetate, and a lactate-responsive regulator for lactate. [src: discoveries]

| Carbon source | Top specific genes | Pathway |
|---|---|---|
| Quinate | pcaC, pcaG, pcaH, pcaB, quiA, quiB, pqqC, pqqD | Protocatechuate/quinate degradation and PQQ (pyrroloquinoline quinone) biosynthesis [src: adp1_deletion_phenotypes] |
| Urea | ureA, ureB, ureC, ureD, ureE, ureF, ureG | Urease complex, all 7 subunits/accessory proteins [src: adp1_deletion_phenotypes] |
| Asparagine | aspartate ammonia-lyase, L-asparaginase | Asparagine catabolism [src: adp1_deletion_phenotypes] |
| Acetate | fadB, malate synthase G, citB | Fatty acid β-oxidation and glyoxylate shunt [src: adp1_deletion_phenotypes] |
| Glucarate | gudD, D-glucarate transporter, 2,5-dioxovalerate dehydrogenase | Glucarate degradation [src: adp1_deletion_phenotypes] |
| Glucose | eda, gntT, gluconokinase, PQQ-dependent glucose dehydrogenase | Entner-Doudoroff pathway and PQQ-glucose dehydrogenase [src: adp1_deletion_phenotypes] |
| Butanediol | 2,3-butanediol dehydrogenase, E2 acetyltransferase | Butanediol catabolism and acetoin pathway [src: adp1_deletion_phenotypes] |
| Lactate | lldR, cyoC/cyoD | Lactate regulation and cytochrome oxidase [src: adp1_deletion_phenotypes] |

Two results go beyond the textbook pathway. The quinate-specific set (51 genes at spec > 0.5, z < -1) includes Complex I NADH-ubiquinone oxidoreductase subunits, which suggests that aromatic catabolism places unique demands on the electron transport chain. PQQ biosynthesis genes are condition-specific for both quinate and glucose, consistent with PQQ-dependent dehydrogenases catalyzing the first step of both pathways. See [[entities/pyrroloquinoline-quinone-biosynthesis]] and [[entities/ketoadipate-pathway]]. The report says the quinate/protocatechuate result aligns with Fischer et al. (2008), who showed coordinated, carbon-source-dependent regulation of ADP1 aromatic degradation operons. [src: adp1_deletion_phenotypes]

A similar pattern appears elsewhere. In FW300-N2E3, the report identifies ~370 genes significant in only 1-2 conditions as truly substrate-specific, including carnitine-specific transporters, lactate dehydrogenases and trehalose-specific phosphotransferases. [src: fw300_metabolic_consistency] See [[concepts/housekeeping-versus-substrate-specific-fitness-genes]].

## Annotation yield

The ADP1 report concludes that condition-specific phenotyping dramatically increases functional annotation yield. It reaches this with single-gene deletions rather than TnSeq (transposon sequencing). The 625 condition-specific genes include many with known functions that a single carbon source would not detect. The report describes Wetmore et al. (2015) as showing that RB-TnSeq (random barcode transposon sequencing) across diverse conditions identifies condition-specific gene functions. [src: adp1_deletion_phenotypes] See [[entities/random-barcode-transposon-sequencing]]. The annotation_gap_discovery report states that a Borchert machine-learning approach and its own per-gene, per-condition analysis both show functional information in RB-TnSeq data beyond simple essentiality calls. [src: annotation_gap_discovery]

Co-fitness (correlated growth profiles) adds to this in ADP1. Of 23 genes initially categorized as Other or Unknown, 16 were assigned to support subsystems with medium or high confidence. The method recovered pcaC, 4-carboxymuconolactone decarboxylase, after keyword matching had miscategorized it. The report assigns 16 previously uncharacterized genes to subsystems, including two DUF proteins (ACIAD3137, ACIAD2176) as candidate Complex I accessory factors with r > 0.98. [src: aromatic_catabolism_network] See [[entities/cofitness-analysis]].

For dark genes across 48 bacteria, 17,344 of 57,011 have measurable phenotypes. These are strong fitness defects (|fit| ≥ 2 in at least one condition) or essentiality. Curated enzymatic domain matching finds 3,186 dark genes with annotations compatible with at least one gapped pathway. [src: functional_dark_matter] In pathway analysis, condition-specific reanalysis shifts all 66 Latent Capability pathways to fitness-important under at least one condition type. Pathways scored incomplete by GapMind but with fitness-important mapped genes (14.9%, 24/161) suggest annotation gaps or salvage routes. [src: pathway_capability_dependency]

## Proposed extensions

The ADP1 report proposes comparing its specificity profiles with Fitness Browser RB-TnSeq data for organisms grown on overlapping carbon sources, such as glucose and lactate, to test cross-species pathway specificity. It also proposes inferring regulatory relationships, because genes co-specific for a condition may share transcriptional regulators. [src: adp1_deletion_phenotypes]

## Tensions

- The original ADP1 study reports 70% of genes with condition-specific growth defects. [src: adp1_triple_essentiality] Another report says its analysis supports that finding. [src: adp1_triple_essentiality] The deletion-phenotype analysis reports 31% (625 genes) with specificity ≥ 1.0. [src: adp1_deletion_phenotypes] The claims do not state that the two figures use the same population or threshold, so I do not relate them.
- Condition-specific does not mean niche-specific. Genes with strong condition-specific effects are more likely core, not accessory, because core genes have more detectable effects. [src: conservation_fitness_synthesis]

## Caveats

- ADP1 growth ratios are single-timepoint measurements with unknown technical noise. The specificity analysis assumes variation across conditions is biological. [src: adp1_deletion_phenotypes]
- Condition-specific phenotype data are biased toward lab-testable conditions. [src: costly_dispensable_genes]
- Non-Fitness-Browser organisms lack condition profiling, so their dark genes get only broad phenotypic screens. [src: functional_dark_matter]
- Some strong phenotypes may reflect polar effects on downstream genes rather than the function of the truly dark gene. [src: truly_dark_genes]

## Open Directions

- Compare ADP1 specificity profiles with Fitness Browser RB-TnSeq data for organisms grown on glucose and lactate, to test whether the same pathways are condition-specific across species.
- Infer regulatory relationships from ADP1 condition-specific gene sets, to test whether co-specific genes share transcriptional regulators.
- Replicate ADP1 growth measurements to estimate technical noise, which would test the assumption that cross-condition variation is biological.
- Test whether specificity scores track accessory versus core status once detectability is controlled, to address the niche-specificity caveat.
