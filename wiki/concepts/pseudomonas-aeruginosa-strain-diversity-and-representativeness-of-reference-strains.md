---
type: "Concept"
description: "How reference strain PA14 differs from clinical CF isolates in T3SS, biofilm and regulatory genotype, and strain variation in genome content."
sources: ["summaries/amr_pangenome_atlas__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/pitfalls.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Pseudomonas aeruginosa strain diversity and representativeness of reference strains

Pseudomonas aeruginosa PA14 is a poor model for chronic cystic fibrosis (CF) infection, because CF isolates are mostly ExoS+ and Pel+Psl+. [src: cf_formulation_design] The pitfalls digest repeats this point from cf_formulation_design: PA14 (ExoU+, Pel-only, ladS mutant) represents <5% of CF PA isolates by virulence genotype. [src: pitfalls] See also [[entities/pseudomonas-aeruginosa-pa14]] and [[entities/pseudomonas-aeruginosa]].

## Literature Context

The candidate papers show that P. aeruginosa is a genetically diverse species and that findings from single reference strains may not transfer. The international reference panel paper collated 43 strains to reflect the organism's diversity, and noted that most virulence and pathogenesis studies focus on a small number of strains [PMID 24214409](https://pubmed.ncbi.nlm.nih.gov/24214409/). A comparative genomics study of two CF isolates described a mosaic genome: a conserved core interrupted by strain-specific blocks of genes in regions of genomic plasticity, with niche adaptation as a major force shaping genome composition [PMID 18287045](https://pubmed.ncbi.nlm.nih.gov/18287045/). Strain variation also shows up in regulation. An RIP-seq study of three strains from the major phylogenetic lineages found that most Hfq interactions were not conserved among strains. The accessory Hfq interactome included most mRNAs encoding T3SS components and secreted toxins in two strains [PMID 35273147](https://pubmed.ncbi.nlm.nih.gov/35273147/). That work addresses post-transcriptional interactions, not effector genotype. Among seven Liverpool epidemic strain isolates, regulatory polymorphisms were mostly isolate-specific and phenotypes varied widely, including biofilm formation [PMID 24505294](https://pubmed.ncbi.nlm.nih.gov/24505294/). A study of seven clinical isolates reported universal and isolate-specific mucin-driven metabolic shifts [PMID 42390224](https://pubmed.ncbi.nlm.nih.gov/42390224/). Within the T3SS, ExoY activity was found in about 60% of 40 reference panel strains, with no significant difference between CF and non-CF isolates [PMID 34675890](https://pubmed.ncbi.nlm.nih.gov/34675890/).

The corpus's central claim is that PA14 (ExoU+, Pel-only, ladS mutant) represents <5% of CF isolates, with CF isolates 94% ExoS+ and 92% Pel+Psl+ across 6,760 genomes. This is consistent with the literature's general warning that reference strains under-represent species diversity [PMID 24214409](https://pubmed.ncbi.nlm.nih.gov/24214409/). The candidate papers do not give ExoS/ExoU or Pel/Psl frequencies, so they neither confirm nor contradict those percentages. The corpus's genotype-based quantification of PA14's rarity in CF is therefore an extension, not a replication. The Hfq result supports, as a hypothesis, that T3SS-related regulation may differ between strains, which would add to the hub's genotype-level contrast. It does not show that T3SS expression differs.

The corpus's 24% gene-content range across 15 PROTECT strain groups, with 1,358 extra genes in the largest group, fits the mosaic accessory-genome picture [PMID 18287045](https://pubmed.ncbi.nlm.nih.gov/18287045/). Its hypothesis that these genes are conditionally expressed accessory functions is untested. The corpus's separate finding that sugar pathway losses are conserved at the species level limits the strain-specific view for those pathways. The corpus predicts one formulation will work across strains because amino acid catabolism is invariant. The isolate-specific mucin responses [PMID 42390224](https://pubmed.ncbi.nlm.nih.gov/42390224/) and regulatory diversity [PMID 24505294](https://pubmed.ncbi.nlm.nih.gov/24505294/) suggest this prediction needs testing. The corpus itself says its PA14 inhibition assays have not been validated against ExoS+/PAO1-type strains, so the invariance claim stays a prediction.

## PA14 versus PAO1 and the clinical population

PA14 and PAO1 differ in type III secretion system (T3SS) effectors (ExoU versus ExoS), biofilm polysaccharides (Pel-only versus Pel+Psl), and regulatory state (ladS mutation). The report cites Grace et al. as reviewing these differences, including the psl deletion and ladS frameshift. [src: cf_formulation_design] The report concludes that CF P. aeruginosa is 94% ExoS+ (PAO1-like) and 92% Pel+Psl+. [src: cf_formulation_design, pitfalls]

### T3SS effector typing

The analysis covers 6,760 genomes, with environmental metadata for 4,769. [src: cf_formulation_design] ExoU prevalence is lowest in CF and higher in other settings:

| Source | ExoS+ | ExoU+ | Both | Genomes |
|---|---|---|---|---|
| CF patient | 94% | 5% | 0% | 291 [src: cf_formulation_design] |
| Lung/respiratory | 82% | 16% | 1% | 1,505 [src: cf_formulation_design] |
| Other clinical | 63% | 33% | 3% | 1,731 [src: cf_formulation_design] |
| Environmental | 62% | 35% | 1% | 370 [src: cf_formulation_design] |

The report reads the higher ExoU outside CF as consistent with ExoU being an acute cytotoxic effector, not a chronic colonization factor. This is an interpretation. The report says its 94% figure agrees with earlier clinical studies and extends them to 291 genomes. Hu et al. found a predominantly exoS+/exoU– genotype in longitudinal CF isolates from young children. Song et al. described hypervirulent exoS+/exoU+ strains. The report detected such strains in 1.5% of genomes, concentrated in non-CF clinical settings. [src: cf_formulation_design]

### Biofilm and regulatory genotype

In the analyzed genomes, 96.4% carry both Pel and Psl operons, a PAO1-like architecture. Only 3.5% are Pel-only (PA14-like), with slight enrichment in CF (8%) versus environmental genomes (3%). The report calls PA14's psl deletion a rare variant that does not represent the species. Bakta annotation detects ladS in only 0.5% of genomes. The report describes PA14's ladS frameshift as an extreme outlier that locks the strain into an acute-virulence regulatory state, unrepresentative of natural infection dynamics. [src: cf_formulation_design]

### Representativeness in the PROTECT collection

The report finds that PA14 is not representative of the PROTECT CF collection. Of 643 profiled PROTECT genomes, 304 (47%) are PAO1-like (ExoS+) and 48 (7%) are PA14-like (ExoU+). The other 291 (45%) are intermediate because GenomeDepot lacks clear T3SS annotation, so this is an annotation coverage gap. A separate statement of the same collection gives 651 genomes, with 47% carrying exoS and 7% carrying exoU. Among classifiable isolates, 86% are PAO1-like. [src: cf_formulation_design] See [[entities/protect-genome-depot]].

Strain groups are uniformly PAO1-like or uniformly PA14-like. The report interprets this as T3SS effector type being inherited clonally within lineages, not transferred horizontally. [src: cf_formulation_design]

## Genome content variation

Among 15 PROTECT strain groups, genome size ranges from 6.12 Mb (5,668 CDS) to 7.35 Mb (7,026 CDS), a 24% gene-content difference. The largest group (725, 98 isolates) carries 1,358 extra genes relative to the smallest. A second statement gives sizes of 6.1–7.4 Mb with 24% gene content variation. [src: cf_formulation_design]

A separate report (pseudomonas_carbon_ecology) cites Mathee et al. (2008), who showed a mosaic P. aeruginosa genome with strain-specific regions of genomic plasticity. That report's results show that the sugar pathway losses are conserved at the species level, not strain-specific. [src: pseudomonas_carbon_ecology]

Among lung genomes, the main variation (PC1 = 79%, principal component 1) is in sorbitol, mannitol and gluconate carbon pathways, which the formulation does not target. Two metabolic subpopulations exist: a major cluster of 1,743 genomes (97%) with full metabolic capacity, and a minor cluster of 53 genomes (3%) lacking tricarboxylic acid (TCA) cycle intermediates. [src: cf_formulation_design]

### Phylogenetic placement

The Pfam-based tree spans 165 genomes: 13 PROTECT strain group representatives, 150 sampled lung/airway genomes, and PAO1 and PA14. It uses Jaccard distances on 1,557 variable Pfam domains present in 5–95% of genomes. The two databases share 2,850 standardized Pfam domains, with ~3,200 unique domains per genome. PROTECT isolates are spread across lung diversity, not clustered in one lineage. The report reads this as sampling the breadth of CF genomic variation. ExoU+ isolates cluster apart from the ExoS+ majority, consistent with PAPI-1/PAPI-2 pathogenicity island acquisition as a deep phylogenetic event. [src: cf_formulation_design]

## What strain variation implies for the formulation

All strain groups retain the same amino acid catabolic pathways (97%+ conservation). The report therefore hypothesizes that the extra genes are conditionally expressed accessory functions (prophages, mobile elements, niche adaptations) affecting virulence and persistence, not amino acid growth rate. It notes that within-species genome size variation is a much weaker growth-rate predictor than cross-species variation. From this the report predicts similar responses across strains and one formulation working against all variants. It expects strains to differ in virulence, resistance and biofilm properties, which affect disease severity but not the competition mechanism. It also notes that clinical outcomes will depend on those varying properties. It suggests ExoS dominance in CF may give a wider window for competitive exclusion, since ExoS kills more slowly than ExoU. [src: cf_formulation_design]

The report proposes that accessory-gene differences between PA strain groups could inform whether some patients need formulation plus antibiotics rather than formulation alone, whether biofilm-adapted strains resist exclusion through spatial refuge rather than metabolic advantage, and which strain groups to prioritize for mouse testing. [src: cf_formulation_design]

## Tensions and caveats

- All inhibition assays used PA14, an ExoU+, Pel-only strain representing <5% of CF isolates. [src: cf_formulation_design] Such assays test the formulation against a minority variant. [src: pitfalls] The inhibition measurements have not been validated against ExoS+/PAO1-type strains. [src: cf_formulation_design] The pitfalls digest recommends validating PA14-based results against ExoS+ strains before generalizing to CF. [src: pitfalls] The report therefore elevates Proposed Experiment 4.6 (PAO1 and clinical strains). [src: cf_formulation_design] See [[concepts/generalizability-limits-of-planktonic-single-strain-inhibition-assays]].
- Invariance of amino acid catabolism is a genomic finding. Equal formulation efficacy is a prediction. Mucoid clinical variants adapted to chronic infection may respond differently from PA14. [src: cf_formulation_design]
- The 45% intermediate PROTECT genomes limit the isolate-level T3SS typing. [src: cf_formulation_design]
- Fitness Browser organisms are mostly environmental isolates with intrinsic resistance, so fitness costs of recently acquired resistance in clinical pathogens may differ. [src: amr_pangenome_atlas]

## Proposed experiments in the report

The report proposes repeating inhibition and carbon utilization assays against PAO1 and 3–5 mucoid PROTECT isolates. It also proposes characterizing the 15 PROTECT strain groups for virulence factors, biofilm capacity and resistance, and correlating these with the 1,358-gene accessory genome. [src: cf_formulation_design]

## Open Directions

- Run the PAO1 and mucoid PROTECT isolate assays, to test whether the PA14 result transfers to ExoS+ strains.
- Correlate strain-group virulence, biofilm and resistance traits with the 1,358-gene accessory genome.
- Re-annotate the 291 intermediate PROTECT genomes for T3SS effectors, to remove the annotation gap in the PAO1-like and PA14-like counts.
- Test whether the minor TCA-lacking lung cluster of 53 genomes responds differently to the formulation.
- Test spatial refuge in biofilm-adapted strains against metabolic advantage, to settle which mechanism explains resistance to exclusion.
