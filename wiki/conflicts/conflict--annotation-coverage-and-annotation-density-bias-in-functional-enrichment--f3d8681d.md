<!-- tension-hash: f3d8681d5599bd34 -->
# Tension: Which Annotation Source to Prefer for Functional Enrichment

Projects disagree about which annotation source to rely on. One report notes that Bakta covers more clusters than eggNOG, yet still prefers eggNOG for COG/KEGG/Pfam enrichment. Another report prefers InterProScan for accession-based Pfam queries. The concept context says annotation coverage differs between gene classes and tools, and that this difference can change enrichment results. The choice of domain-annotation source also changes what a pipeline can detect. See [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]].

## Evidence Sides

**Side 1: eggNOG for enrichment, despite narrower coverage**

- Bakta covers more clusters than eggNOG. [src: discoveries]
- The report still prefers eggNOG for COG/KEGG/Pfam enrichment. [src: discoveries]
- The TENSION text gives no figures for this coverage comparison. Its direction is that Bakta covers more clusters, while eggNOG is preferred.

**Side 2: InterProScan for accession-based Pfam queries**

- For accession-based Pfam queries, the agora report prefers InterProScan over both eggNOG PFAMs and bakta_pfam_domains. [src: gene_function_ecological_agora]
- The concept context adds that one project's audit of its Pfam source raised control detection and made a hypothesis test possible. [src: gene_function_ecological_agora]
- In the atlas residualized for annotation density, all hypothesis verdicts survived. [src: gene_function_ecological_agora]

## Possible Reconciliations

- **Hypothesis: the use case differs.** eggNOG may be preferred for category-level enrichment (COG/KEGG/Pfam), while InterProScan may be preferred where Pfam accessions must be queried. Both preferences could then hold within their own tasks.
- **Hypothesis: coverage is not the deciding criterion.** Bakta's wider cluster coverage may not translate into better enrichment results. The preference for eggNOG may reflect something other than coverage, which would explain why the larger-coverage tool is not chosen.
- **Hypothesis: the projects differ in how they define the query.** One may work with category enrichment and the other with accession lookups, so the two statements may not compete directly.

## Resolving Work

- Run the same cluster set through Bakta, eggNOG and InterProScan. Compare per-tool coverage and enrichment calls for COG, KEGG and Pfam. Question: do the tools' preferences reverse with the task?
- Use control gene classes with known expected domains and measure detection for eggNOG PFAMs, bakta_pfam_domains and InterProScan. Question: which source raises control detection for accession-based Pfam queries?
- Residualize enrichment for annotation density under each source, as the agora atlas did. Question: do hypothesis verdicts survive under every source?
- Audit which clusters only Bakta covers and test whether adding them changes enrichment results. Question: does extra coverage change conclusions or only add unenriched clusters?
- Compare results with the related views in [[concepts/annotation-source-disagreement-and-coverage]] and [[concepts/limits-of-keyword-and-marker-based-functional-annotation]]. Question: are the disagreements the same kind across projects?
