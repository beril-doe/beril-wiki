---
type: "Concept"
description: "Evidence that type IV secretion system (T4SS) and conjugative machinery co-localise with carbohydrate-active enzyme (CAZy) genes, especially GT2 glycosyltransferases, and that this reflects cross-phylum horizontal gene transfer; stops at mechanism, which is untested experimentally."
sources: ["summaries/gene_function_ecological_agora__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/t4ss_cazy_environmental_hgt__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Horizontal transfer of carbohydrate-active enzymes via conjugative machinery

This page covers the evidence that type IV secretion system (T4SS) and conjugative machinery sit next to carbohydrate-active enzyme (CAZy) genes, especially GT2 glycosyltransferases, and that this reflects cross-phylum horizontal gene transfer (HGT). The main evidence is one preliminary, observational report on environmental metagenome assembled genomes (MAGs). Mechanism is untested experimentally. [src: t4ss_cazy_environmental_hgt]

## Literature Context

The candidate papers give only indirect context for the hub's claim that T4SS and conjugative machinery sit next to CAZy genes and that this reflects cross-phylum transfer. None of them tests T4SS-mediated CAZy transfer. They do show that mobile genetic elements (MGEs), conjugative elements and carbohydrate-active enzymes can be linked in other settings.

The closest match is a metagenomic survey of ruminant gut microbiomes. It identified 4,764,110 MGEs across 2,458 metagenomic samples from eight ruminant species. These included integrative and conjugative elements, integrons, insertion sequences, phages and plasmids, and the authors report that mobilisation patterns were largely confined to closely related microbial lineages [PMID 40652256](https://pubmed.ncbi.nlm.nih.gov/40652256/). In a validation cohort, GH1-carrying plasmids enriched in CAZymes predominated in the stomach and responded to forage-based diets [PMID 40652256](https://pubmed.ncbi.nlm.nih.gov/40652256/). This shows that MGEs can carry CAZyme cargo. It is a different setting from the hub's environmental MAGs, and it points to plasmids, whereas the hub's ICEfinder analysis found no plasmid-borne CAZy genes. The restriction to related lineages also sits uneasily with the hub's cross-phylum events, such as the 8-phylum Node_4915. The two studies differ in habitat and method, so this is a contrast and not a direct conflict.

A human gut study of 37 patients with Wilson's disease and 33 healthy controls links the same classes of features. CAZyme dysregulation, differentially abundant type IV secretion system genes (aec19, pilB) and 60 enriched functional MGEs, including conjugative transfer categories, were all reported, and the authors suggest heightened horizontal gene transfer potential [PMID 41623619](https://pubmed.ncbi.nlm.nih.gov/41623619/). These are co-occurrences in a disease cohort. They do not show that T4SS moves CAZymes. This is consistent with the hub's association of T4SS and MGEs with CAZy content, and it adds no mechanistic evidence.

Other papers show only that conjugative elements are present. A Brevibacterium comparative genomic study reports horizontal transfers of siderophore-related genes and a bacteriocin cluster in a probable conjugative transposon found only in cheese-associated strains. This is a genomic inference, and transfer was not demonstrated [PMID 29216827](https://pubmed.ncbi.nlm.nih.gov/29216827/). A study of bla NDM-1 in Enterobacter cloacae used conjugation experiments to show plasmid transfer of resistance into E. coli transconjugants [PMID 28830556](https://pubmed.ncbi.nlm.nih.gov/28830556/). That is the kind of experiment the hub lists as an open direction for a GT2 cassette. The Vibrio cholerae work shows that an ICE-encoded DNase, IdeA, inhibits natural transformation [PMID 26240317](https://pubmed.ncbi.nlm.nih.gov/26240317/). This shows ICEs can shape gene flow, but not that they transfer CAZy genes.

Overall, the hub's findings are consistent with the literature that MGEs, conjugative machinery and CAZymes co-occur. The cross-phylum GT2 signal and the T4SS-GT2 syntenic co-localisation are novel relative to these candidates. The integrative mechanism remains an untested hypothesis. See [[concepts/environmental-biome-enrichment-of-mobile-cazy-gene-content]].

## Prevalence and co-localisation

T4SS and conjugative machinery is common in environmental MAGs, and it is significantly co-localised with GT2 glycosyltransferase cassettes. The report finds it in 21.8% of 30,497 high-quality environmental MAGs (6,652 MAGs), using a multi-marker definition. The markers are VirB4/6/8/9/10/11, VirD4, TraI/D, TrwB and TraG. [src: t4ss_cazy_environmental_hgt] See also [[entities/type-iv-secretion-system]] and [[entities/glycosyl-transferases]].

In the same report, 92 CAZy families show elevated co-occurrence with T4SS loci at ≤10 kb, and the threshold validation is pending. GT2 is the top hit, with 767 genomes and an average of 5,041 bp. Neighbourhood parsing finds T4SS in 503 GT2 neighbourhood entries and GT2 in 495. The report reads this as confirming contig-level syntenic co-localisation. GH23 (murein lytic transglycosylase) is the second most common CAZy family in these neighbourhoods, with 106 occurrences. The report suggests that cell wall remodelling genes cluster with GT2–T4SS syntenic loci. [src: t4ss_cazy_environmental_hgt] See [[entities/glycoside-hydrolases]].

## Phylogenetic evidence for cross-phylum transfer

Incongruence in the GT2 gene tree gives positive evidence for 32 cross-phylum HGT events. The tree contains 77 detected events, and 32 are high-confidence cross-phylum events (normalised). [src: t4ss_cazy_environmental_hgt]

In Detected_HGT_Events.csv, 65 events span 2 phyla and 12 span ≥3 phyla (15.6%). The strongest event is Node_4915, which spans 8 phyla at max divergence 4.843. It contains 35 genes, 82.9% of them syntenic. The phyla are WOR-3, Desulfobacterota, Patescibacteria, Bacteroidota, Firmicutes_A, Methanobacteriota, Bdellovibrionota and Acidobacteriota. BLAST validation of Node_4915 against NCBI nr is still pending. [src: t4ss_cazy_environmental_hgt]

The most-involved phyla across events are Firmicutes_A (27), Pseudomonadota (22), Bacillota_A (19) and Actinomycetota (10). [src: t4ss_cazy_environmental_hgt]

Divergence and syntenic percentage are negatively correlated (Spearman ρ = −0.615, p<0.001). The report calls this the expected biological pattern, consistent with sequence divergence after transfer. [src: t4ss_cazy_environmental_hgt]

## Which transfer mechanism

T4SS+ genomes have 10× higher MGE density (p<0.001). ICEfinder found no plasmid-borne CAZy genes. The report reads these two results together as consistent with chromosomal or integrative transfer (IMEs/ICEs) rather than plasmid mobilisation. The report concludes that its results support the hypothesis that T4SS machinery mediates environmental dissemination of CAZy diversity across distant bacteria. [src: t4ss_cazy_environmental_hgt]

Two other reports touch on related ideas, but neither tests the GT2–T4SS link. One deferred a PUL (polysaccharide utilization locus) gene-neighborhood scan because of scale. It cited literature consensus on Integrative Conjugative Element-mediated transfer. [src: gene_function_ecological_agora] Another hypothesises that cultured genomes keep genomically integrated conjugation machinery while episomal MGEs are lost during cultivation. [src: oak_ridge_cultivation_gap] See [[concepts/mobile-genetic-element-retention-in-cultured-isolates-versus-episomal-loss]].

A third report interprets elevated phaC accessory rate in phylogenetically discordant species (60.1% vs 32.3%) as pangenome-scale evidence for ongoing HGT. That is a different gene class, but the inference is similar. [src: phb_granule_ecology] See [[concepts/horizontal-transfer-of-storage-pathway-genes-inferred-from-pangenome-core-accessory-status]].

## Caveats

The environmental analysis is preliminary. Core analyses (NB01–NB04) are complete, but threshold validation (NB05) and manuscript figures (NB06) are pending. All associations are observational, and mechanistic confirmation requires experimental validation. [src: t4ss_cazy_environmental_hgt] A separate report notes that GC deviation is an imperfect HGT proxy. It can also reflect gene-specific composition biases, such as membrane proteins, or amelioration over time. [src: truly_dark_genes]

## Open Directions

- Run the pending BLAST of Node_4915 against NCBI nr. This would test whether the 8-phylum event holds up outside the MAG set.
- Finish the NB05 threshold validation. Vary the ≤10 kb window to see whether the 92 CAZy families and the GT2 top hit survive.
- Test the integrative-element model directly. Map IME/ICE boundaries around GT2–T4SS loci, since ICEfinder found no plasmid-borne CAZy genes.
- Check whether GH23 and other cell wall remodelling genes fall inside the same mobile units as GT2–T4SS loci.
- Test the mechanism experimentally, for example by transferring a GT2 locus in a conjugation assay. All current associations are observational.
