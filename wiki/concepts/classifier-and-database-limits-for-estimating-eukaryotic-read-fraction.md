---
type: "Concept"
description: "Which read classifiers and reference databases can measure eukaryotic fraction, and how far values are calibrated or comparable across data sources."
sources: ["summaries/euk_in_prok_correlates__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/lignin_community_enrichment__REPORT.md"]
---
# Classifier and database limits for estimating eukaryotic read fraction

This page covers which read classifiers and reference databases can measure eukaryotic read fraction, and how comparable the values are across data sources. In the NMDC prokaryote-targeted metagenomes, only GOTTCHA2 gives a usable eukaryotic fraction, and its values are relative, not calibrated. [src: euk_in_prok_correlates] The evidence comes mainly from one report, with three smaller classifier- or database-limit caveats from other projects.

## Literature Context

The candidate papers show that classifier output depends strongly on the reference database and the algorithm. In a benchmark of bloodstream pathogens and common blood-culture contaminants, Bracken with a standard database performed best. Its median species-level correct assignment was 97.8% (IQR 92.7:99.0) across Illumina and Nanopore data. Kraken2 with a mini database had a median of 86.4% (IQR 50.5:93.7). Human read misclassification was negligible [PMID 36269282](https://pubmed.ncbi.nlm.nih.gov/36269282/). That work used simulated and real data on clinical bacterial species, not environmental eukaryotes, so it speaks to database effects in general and not to eukaryotic fraction.

Other work shows that database coverage limits what k-mer classifiers can report. Kaiju uses protein-level matching and was reported to classify up to 10 times more reads in real metagenomes than k-mer-based classifiers. Its advantage is greatest in genera that are underrepresented in reference databases [PMID 27071849](https://pubmed.ncbi.nlm.nih.gov/27071849/). Kun-peng, run against a 4.3 TB pan-domain database of 204,477 genomes, classified 69.8%-94.3% of reads across 586 metagenomic samples. That was a 20%-60% gain over the standard Kraken2 database with 62,026 genomes. The authors attribute the gain to expanded reference coverage and note that a small fraction of false positives is inherent to k-mer methods [PMID 41838875](https://pubmed.ncbi.nlm.nih.gov/41838875/). MetageNN reports higher sensitivity than Kraken2 when the reference database is incomplete. It is described as proof-of-concept work on long reads [PMID 38627615](https://pubmed.ncbi.nlm.nih.gov/38627615/). KRANK reports that k-mer libraries are taxonomically imbalanced and that novel and poorly sampled groups are hurt most by subsampling [PMID 39209553](https://pubmed.ncbi.nlm.nih.gov/39209553/).

The corpus finding is consistent with this literature. In NMDC prokaryote-targeted metagenomes, Kraken2 and Centrifuge show domain-level Eukaryota signals of about 0. The report attributes this to NMDC reference databases restricted to prokaryotes. Separately, the Kraken database's only eukaryotic kingdom is Metazoa/human. The benchmarks above support the general point that a classifier cannot report taxa its database lacks, and that wider references raise classified fractions. The null Eukaryota signal is therefore a database limitation and not evidence of absent eukaryotes. The corpus extends the literature by applying this reasoning to eukaryotic read fraction, which these papers do not measure. It also treats GOTTCHA2 as the only usable estimator, with values read as relative or ordinal rather than calibrated. None of the candidates evaluates GOTTCHA2, so that recommendation is not tested by this literature.

The proposed remedies, calibration against a spike-in or SPF estimate and a many-study raw-read resource, have no direct counterpart in the candidates. Kun-peng suggests that pan-domain databases are becoming feasible with modest memory, so a broader eukaryote-aware reference for [[entities/kraken2]]-style classification may be attainable. That remains a hypothesis here, and the reported 586-sample evaluation does not show eukaryotic accuracy. A virome assembly comparison was also retrieved, but it concerns assembly and not read classification, so it does not bear on this page [PMID 30691529](https://pubmed.ncbi.nlm.nih.gov/30691529/).

## Which classifiers work

GOTTCHA2 is plastid- and eukaryote-aware, and the euk_in_prok_correlates report recommends it for measuring NMDC eukaryotic fraction. Its response variable is GOTTCHA2 relative eukaryotic abundance (Eukaryota + plastid) at superkingdom rank, per ReadbasedAnalysis run. [src: euk_in_prok_correlates]

Other classifiers fail for database reasons. Kraken's only eukaryotic kingdom is Metazoa/human. Kraken2 (see [[entities/kraken2]]) and Centrifuge show domain-level Eukaryota signals of ≈0, because their NMDC reference databases are prokaryote-restricted. This leaves GOTTCHA2 as the only usable estimator there. [src: euk_in_prok_correlates]

## Calibration and comparability

GOTTCHA2 values depend on the database. The report says to read them as relative/ordinal, not as calibrated absolute contamination. It proposes calibrating against a spike-in or an SPF estimate to move to calibrated estimates. [src: euk_in_prok_correlates]

No on-system source supplies per-sample eukaryotic read fraction across many studies. MGnify is a MAG (metagenome assembled genomes) catalog, SPIRE, GEM and Tara are MAG collections, and EMP (Earth Microbiome Project) is 16S. The report therefore suggests the SPF corpus, with 136K metagenomes across thousands of studies, as a possible many-study raw-read resource. [src: euk_in_prok_correlates] See [[summaries/euk_in_prok_correlates__REPORT]] and [[entities/kbase-data-lakehouse]].

## Similar limits in other projects

These are separate caveats on classifier or database coverage, not eukaryote measurements.

- In HMP2, VirMAP classifies 80 % of phages as Unknown family. This limits per-family differential-abundance and correlation power. [src: ibd_phage_targeting]
- A Kaiju versus MetaPhlAn3 classifier mismatch limits confidence in UC Davis ecotype calls. LDA is more trustworthy than GMM (Gaussian mixture model) there. [src: ibd_phage_targeting] See [[summaries/ibd_phage_targeting__REPORT]].
- In the lignin project, the standard ITS (internal transcribed spacer) database UNITE could not be downloaded. The NCBI RefSeq alternative gives reliable genus-level classification but may miss rare or novel taxa. [src: lignin_community_enrichment] See [[summaries/lignin_community_enrichment__REPORT]].

## Open Directions

- Compute GOTTCHA2 eukaryotic fraction on a many-study raw-read collection such as SPF. This would break the batch confound and allow a cross-study correlate analysis.
- Calibrate GOTTCHA2 eukaryotic fraction against spike-in samples or SPF estimates. This would turn ordinal values into absolute contamination estimates.
- Run the same samples through a classifier with a eukaryote-inclusive database. This would test how database-dependent the GOTTCHA2 values are.
