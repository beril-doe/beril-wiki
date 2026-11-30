---
type: "Concept"
description: "Comparison of length, GC, core/accessory status, essentiality and ortholog breadth between persistently unannotated and later-annotated genes, including confounds such as gene length."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/alphafold_msa_annotation__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/discoveries.md", "summaries/essential_genome__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Sequence composition and conservation of unannotatable genes

This page covers the sequence composition and conservation of unannotatable genes. Truly dark genes differ from annotation-lag genes on length, GC, core status and ortholog breadth. The report states that its structural comparison effects exceed the pre-registered thresholds. Essentiality also differs, but its odds ratio is smaller. Gene length is a stated confound. [src: truly_dark_genes] See also [[concepts/reannotation-lag-versus-genuinely-unannotatable-dark-genes]].

## Literature Context

The candidate papers say little about the length, GC and ortholog-breadth comparison itself. They do give context on why unannotated genes are hard to study and why they may still matter. Several are in silico surveys of hypothetical proteins. One study characterised hypothetical proteins from 6 Clostridium difficile strains with bioinformatic tools [PMID 36035185](https://pubmed.ncbi.nlm.nih.gov/36035185/). Another predicted functions for 142 of the 366 uncharacterized proteins in Chlamydophila pneumoniae CWL029 [PMID 26649559](https://pubmed.ncbi.nlm.nih.gov/26649559/). These are computational predictions, not experimental tests. A network-based study of a Pseudomonas aeruginosa pan-proteome (635 strains) placed 4% of proteins in completely dark connected components. It then ranked them partly by taxonomic restriction and by conservation across strains [PMID 42605071](https://pubmed.ncbi.nlm.nih.gov/42605071/). That framing is close to the hub's pairing of narrow ortholog breadth with persistent darkness.

Two further papers bear on the confounds of length and mobile origin. In Shewanella oneidensis MR-1, proteomics detected 36 proteins under 101 amino acids, including 10 annotated as hypothetical [PMID 15669716](https://pubmed.ncbi.nlm.nih.gov/15669716/). Some conserved hypotheticals were seen at frequencies similar to essential small proteins, which suggests that short genes can be real and important, though this is a single-organism observation. In Streptococcus mutans, SprV is a conserved 90-amino-acid hypothetical protein essential for normal growth. Its deletion altered about 20% of gene expression, and inactivating the S. gordonii ortholog also caused poor growth and defective UV tolerance and competence development [PMID 28167518](https://pubmed.ncbi.nlm.nih.gov/28167518/). That is two streptococcal species, so it is still a narrow test. The authors also note that its function differs from that of structure- and sequence-based homologs. Both papers support the caution that short, unannotated genes are not necessarily dispensable, and that length-related measurement and annotation bias may hide function. This bears on the hub's higher essential fraction among truly dark genes, 18.0% versus 13.4%.

On mobile origin, the Klebsiella pneumoniae 342 microarray comparison found that E. coli K-12 open reading frames with little or no identity in strain 342 included hypothetical proteins and genes presumed to come from lateral transfer by phage, plasmids or transposons [PMID 11282649](https://pubmed.ncbi.nlm.nih.gov/11282649/). A nine-isolate Salmonella Typhimurium study, which its authors call exploratory, found over 90% core genome conservation. Variability was concentrated in genomic islands encoding hypothetical proteins [PMID 41471146](https://pubmed.ncbi.nlm.nih.gov/41471146/). Both are consistent with the report's reading that accessory, recently acquired, poorly conserved genes are enriched among the unannotated.

Overall, the corpus's findings are consistent with this literature in direction. Truly dark genes are less often core (43.1% versus 72.7%), have narrower ortholog breadth, and show larger GC deviation. The literature does not test them directly. The corpus's quantified effects (d = −0.432 for length, OR = 0.284 for core status, OR = 0.236 for ortholog presence) have no counterpart in these papers, so they are novel and extend the literature. The length-matched refit is only a proposed analysis in the hub's Open Directions, so no length-adjusted result exists. The candidate papers do not remove the length confound. See [[concepts/reannotation-lag-versus-genuinely-unannotatable-dark-genes]].

## Sequence composition

Truly dark genes are shorter and have lower mean GC than annotation-lag genes, but they deviate more from their host genome's GC. The report states that all structural comparison effects exceed its pre-registered thresholds (Cohen's d ≥ 0.2 or OR, odds ratio, ≥ 1.5). [src: truly_dark_genes]

- Median length is 121 aa versus 194 aa (d = −0.432, p < 1e-100). [src: truly_dark_genes]
- Mean GC content is 0.542 versus 0.584 (d = −0.395, p = 2e-115). [src: truly_dark_genes]
- Mean |ΔGC| from the host genome mean is 0.047 versus 0.038 (d = 0.247, p = 1.3e-43). [src: truly_dark_genes]
- Strong GC deviation (|z| > 2) affects 9.2% of truly dark genes versus 4.0% of annotation-lag genes. The report calls this consistent with recent horizontal gene transfer outpacing annotation databases. [src: truly_dark_genes]

The discoveries digest restates the length, core, ortholog and GC-deviation results of the same project. It is one account, not independent confirmation. [src: discoveries]

## Conservation and ortholog breadth

Truly dark genes are less conserved and have narrower ortholog distributions. Core genome fraction is 43.1% versus 72.7% (OR = 0.284, p < 1e-100). Orthologs exist for 29.3% versus 63.7% (OR = 0.236, p < 1e-100). Median ortholog breadth is 1 organism versus 4 (d = −1.072, p < 1e-100). The report summarises this as 4.2× less likely to have cross-organism orthologs. Only 3 of 65 dark-gene ortholog groups with cross-organism concordance data contain truly dark genes. [src: truly_dark_genes]

The report reads shorter sequences, accessory enrichment, GC deviation, mobile-element proximity and narrow breadth as convergent evidence of recently acquired, rapidly evolving genes rather than annotation lag. [src: truly_dark_genes] This is an interpretation, not a direct measurement of origin. See [[concepts/horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes]].

## Essentiality

Truly dark genes have a higher essential fraction, 18.0% versus 13.4% (OR = 1.420, p < 1e-10). This odds ratio is below the OR ≥ 1.5 threshold that C20 states, so the threshold statement is not shown to cover this comparison. [src: truly_dark_genes] In ADP1, the report flags essential genes without KO (KEGG ortholog) annotations (~8%) as potential novel essential functions. The same ADP1 report finds essential genes more likely to be in the core pangenome. [src: acinetobacter_adp1_explorer] In Fitness Browser (FB) data, essential genes are 86.1% core versus 81.2% for non-essential genes. [src: conservation_vs_fitness] Another report finds a 16-percentage-point gradient (essential 82% core, always-neutral 66% core) across ~194,000 genes from 43 bacteria. [src: fitness_effects_conservation] These support the general link between conservation and essentiality. The dark-gene result differs in direction: dark genes are more often essential but less often core. [src: truly_dark_genes]

ADP1 deletion data show a related pattern. Missing dispensable genes are enriched for completely unannotated proteins (25 genes, q = 2.4×10⁻²⁵). The 313 uncertain-class genes have 361 bp mean length, 42% annotated and 31% core, which the report reads as fragments or pseudogenes rather than true essential genes. [src: adp1_deletion_phenotypes]

## Confounds and limits

- Short genes are harder to annotate and harder to measure fitness for, so the length difference (d = −0.432) may partly explain other differences. [src: truly_dark_genes]
- In DvH, length is confounded with fitness measurement quality and with core status. [src: field_vs_lab_fitness] There, length predicts core status much more strongly than field or lab fitness effects. [src: field_vs_lab_fitness]
- Ortholog data cover only 32 of 48 FB organisms, so truly dark genes from the other 16 lack concordance and breadth data. [src: truly_dark_genes]
- Bidirectional best hit (BBH) orthology can miss paralogs, fusions and distant homologs, so some orphan essentials may have undetected diverged orthologs. [src: essential_genome]
- Core genes have deeper multiple sequence alignments (MSA): the report finds a 2.9× median MSA depth difference between core and accessory genes. It reads this as long-term purifying selection and better database representation. [src: alphafold_msa_annotation] The report expects the MSA-depth and annotation correlation to differ between core and accessory genes. [src: alphafold_msa_annotation]
- Another report finds that condition specificity and pangenome conservation are more complex than a simple stress=accessory, metabolism=core model. [src: functional_dark_matter]

## Open Directions

- Refit the truly dark versus annotation-lag comparisons with gene length as a covariate (or length-matched controls) to see which differences in core fraction, GC and essentiality survive.
- Re-test ortholog breadth with a more sensitive homology search than BBH, to check whether narrow breadth is partly missed distant homologs.
- Extend ortholog coverage to the 16 FB organisms lacking it, to test whether the 3-of-65 concordance result holds.
- Test whether the higher essential fraction in dark genes persists after excluding short genes, where insertion counts are low.
- Stratify MSA depth versus annotation by core/accessory status.
