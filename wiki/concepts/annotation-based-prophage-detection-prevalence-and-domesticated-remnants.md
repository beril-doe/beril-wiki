---
type: "Concept"
description: "How keyword, Pfam or eggNOG annotation-proxy detection of prophage genes, rather than dedicated callers, shapes prevalence, false positives and domesticated remnants; stops at executed tool comparisons."
sources: ["summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/caulobacter_fur_lipida_loss__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Annotation-based prophage detection, prevalence and domesticated remnants

Several reports in the KBase Data Lakehouse detect prophage genes from annotations (keywords, Pfam domains or eggNOG descriptions) instead of dedicated callers. This approach gives very high prevalence, partly because it counts domesticated remnants and bacterial homologs of phage genes. No report here ran a tool comparison, so the false positive rate stays uncharacterized. [src: prophage_ecology] The evidence is descriptive counts plus the authors' stated caveats.

## Literature Context

The single candidate paper is a review of gene transfer agents (GTAs). It describes them as genetic elements derived from ancestral bacteriophages that the host has domesticated [PMID 38511257](https://pubmed.ncbi.nlm.nih.gov/38511257/). Unlike typical bacteriophages, GTAs show no preference for replicating or transferring the genes that encode them. They package chromosomal DNA, and sometimes extrachromosomal DNA, into virus-like capsids and pass it to neighboring cells [PMID 38511257](https://pubmed.ncbi.nlm.nih.gov/38511257/). The review stresses that GTAs resemble defective prophages, so finding new ones is not trivial. Candidate detection relies on genetic similarity to known GTAs. That approach has worked in α-proteobacterial lineages but is harder in more distant bacteria [PMID 38511257](https://pubmed.ncbi.nlm.nih.gov/38511257/). It also asks what the true prevalence of GTAs in prokaryote genomes is, and it presents this as an open question [PMID 38511257](https://pubmed.ncbi.nlm.nih.gov/38511257/). The paper is an abstract-level review. It does not report any annotation-proxy benchmark.

This fits the hub's main caveat. The prophage_ecology report finds prophage annotations in every one of 27,702 species. It says this likely inflates prevalence because the clusters include domesticated remnants and bacterial homologs, and it calls the false positive rate uncharacterized. The review agrees that domesticated, defective-prophage-like elements exist and are hard to tell apart from prophages by similarity alone [PMID 38511257](https://pubmed.ncbi.nlm.nih.gov/38511257/). That makes the hub's concern about remnants plausible. It does not quantify it.

The review also gives one concrete class of remnant that could be present in the near-universal packaging module A. GTAs package DNA into capsids, so a packaging-annotated cluster may come from a domesticated GTA rather than an active prophage [PMID 38511257](https://pubmed.ncbi.nlm.nih.gov/38511257/). This is a hypothesis for module A only. The abstract says nothing about the lysis module D or the other modules. The corpus's own reading of A, D and F as domesticated remnants, which it describes as consistent with Bobay et al. (2014), is not tested by this paper. The review's point that GTA detection depends on similarity to known GTAs also suggests that keyword, Pfam or eggNOG proxies would not separate GTAs from prophages. This extends the hub, which names bacterial integrases, host cell-wall lysins and phage-defense systems as the false-positive sources, by adding GTAs as another candidate source. The review does not test this either.

The corpus's proposals to run geNomad, VIBRANT or PHASTER on representative genomes are not addressed by the candidate paper. The review gives no false-positive rates or tool comparisons. The hub's prevalence figures therefore stay unvalidated against the literature here. They are consistent with the review's cautions but are not confirmed or contradicted by it.

## How the proxies work

The prophage_ecology report used eggNOG functional annotations as proxies for prophage genes, not tools such as geNomad or VIBRANT. It queried 93M eggNOG annotations with 112 WHERE clause conditions and found 4,005,537 prophage-associated gene clusters across 27,702 species. [src: prophage_ecology] The phage_defense_arsenal report classified 4,005,537 gene-cluster hits into 4,228,150 module-hits across 7 modules. [src: phage_defense_arsenal] The prophage_amr_comobilization report used keyword/Pfam matching on bakta_annotations. It defined strict markers as terminase, phage structural proteins and holin/lysin. Its census found 1,261,929 strict and 3,465,244 broad prophage marker clusters. [src: prophage_amr_comobilization]

Annotation proxies are not specific to prophages elsewhere either. Bakta product-keyword matching finds mobile genetic element (MGE) machinery genes but not cargo genes without synteny analysis. [src: gene_function_ecological_agora] In another case, CXXCH motif counting on cluster sequences carried most of the iron-reduction (IR) signal, so PFAM-only detection would give far lower rates. [src: bacillota_b_subsurface_accessory] Naming conventions also cause false negatives: MsbA and LptA looked absent in Caulobacter because of CCNA_* locus tags. [src: caulobacter_fur_lipida_loss] An eggNOG lanM false-positive pattern in unrelated gut Bacillota is suspected to come from one propagated seed-ortholog label. [src: lanthanide_methylotrophy_atlas]

## Prevalence and false positives

All 27,702 species carried prophage annotations. This far exceeds the ~46% of bacterial genomes with prophages estimated by Touchon et al. (2016). The report attributes the gap to its broader definition: it counts individual prophage-associated clusters, including domesticated remnants, not intact prophages. It says annotation-based identification likely inflates prevalence through remnants and bacterial homologs such as integrases. [src: prophage_ecology]

The phage_defense_arsenal report agrees on over-counting. Its classifier matches host integrases and cell-wall lysins, so it over-counts by design. n_prophage_modules saturates at 7 for 35% of species and is not a specific prophage count. [src: phage_defense_arsenal] The prophage_ecology report gives 34.9% of species carrying all 7 modules. [src: prophage_ecology] The arms-race regression therefore uses n_prophage_clusters, an unbounded continuous count, as its primary predictor. [src: phage_defense_arsenal] A similar threshold effect appears for T3SS (type III secretion system): requiring ≥3 module genes cut positive species from 10,300 to 1,661. [src: plant_microbiome_ecotypes]

The prophage_amr_comobilization report adds that keyword matching may include phage-defense systems and miss divergent prophages. [src: prophage_amr_comobilization] A broader reading of costly dispensable genes treats them as horizontal-gene-transfer debris, including prophage remnants. [src: costly_dispensable_genes]

## Module prevalence and domesticated remnants

Three modules are near-universal: packaging (A, 100%), lysis (D, 99.9%) and lysogenic regulation (F, 100%). [src: prophage_ecology] Per module, with gene clusters and share of species:

- A. Packaging: 707,217 gene clusters, 100.0% of species. [src: prophage_ecology]
- B. Head Morphogenesis: 87,336 gene clusters, 56.1% of species. [src: prophage_ecology]
- C. Tail: 189,271 gene clusters, 55.6% of species. [src: prophage_ecology]
- D. Lysis: 724,499 gene clusters, 99.9% of species. [src: prophage_ecology]
- E. Integration: 773,417 gene clusters, 99.1% of species. [src: prophage_ecology]
- F. Lysogenic Regulation: 1,682,902 gene clusters, 100.0% of species. [src: prophage_ecology]
- G. Anti-Defense: 63,508 gene clusters, 64.3% of species. [src: prophage_ecology]

The report reads this near-universality as consistent with Bobay et al. (2014), who showed that defective prophages under purifying selection often retain core regulatory and lysis functions. It suggests modules A, D and F likely include many such domesticated remnants. It considers the head, tail and anti-defense modules (B, C, G) more informative, because their presence indicates more complete prophage elements. [src: prophage_ecology]

Separately, the report's conservation analysis found lysis D 62.6% core and packaging A 57.0% core, while integration E was 59.3% singleton and head morphogenesis B 56.0% singleton. [src: prophage_ecology]

In the pangenome inventory, prophage marker clusters were 83.8% accessory and 53.8% singleton. AMR (antimicrobial resistance) clusters were 69.7% accessory and 36.1% singleton. The inventory held 83,008 AMR gene clusters and 3.47 million prophage marker clusters. [src: prophage_amr_comobilization]

## Validation and limits

Validation detected all 7 modules in each of 8 well-characterized prophage-carrying species. This shows sensitivity in known carriers, not specificity. Module definitions are validated for the backbone modules A, D and F but less so for accessory E and G. The report also claims the first systematic module-level analysis across >27,000 species and 10 environment categories, against earlier work on whole-prophage presence/absence or specific phage types. [src: prophage_ecology]

The prophage_amr_comobilization report itself proposes two fixes. One is applying geNomad or PHASTER to Lakehouse genomes and ingesting a new table, to replace keyword detection and reduce false positives. The other is using contig sequences (scaffoldseq) to calculate true genomic distances instead of ordinal gene positions. [src: prophage_amr_comobilization]

## Open Directions

- Run geNomad or VIBRANT on representative genomes to estimate false positive and negative rates of the annotation proxies and calibrate module prevalence.
- Ingest geNomad or PHASTER calls as a table and compare them with the keyword-based calls.
- Compute base-pair distances from contig sequences to retest prophage-AMR proximity.
- Test whether modules A, D and F are remnants by checking co-occurrence with the structural modules B and C.
- Audit eggNOG preferred names for other propagated labels, as for lanM.

See also [[concepts/limits-of-keyword-and-marker-based-functional-annotation]] and [[summaries/prophage_ecology__REPORT]].
