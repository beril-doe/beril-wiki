---
type: "Concept"
description: "How keyword scanning, eggNOG OG tiers, and wrong or unavailable KO markers cause missed or spurious functional signals, and how multi-signal detection (PFAM plus motif counting) corrects them."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/discoveries.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/pitfalls.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md", "summaries/respiratory_chain_wiring__REPORT.md", "summaries/snipe_defense_system__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Limits of keyword and marker-based functional annotation

Keyword scans and KEGG ortholog (KO) markers can miss a real functional signal or substitute an unrelated one, and eggNOG orthologous-group (OG) tiers can be too coarse to resolve a lineage. Keyword scans miss signals encoded in gene-family or domain names. Wrong or unavailable KO markers substitute unrelated genes. Some enriched Bacillota_B OGs sit at coarse root level because eggNOG has no Bacillota_B-specific tier. The evidence is a set of project-level caveats and corrections, mostly from single projects. The one worked fix is multi-signal detection, which combines PFAM domains with sequence-motif counting. [src: bacillota_b_subsurface_accessory]

## Literature Context

The one candidate paper bearing on this page is the update of the Clusters of Orthologous Groups (COG) database. It describes an orthology-based approach to annotation, in which the function of characterized members of a protein family is transferred to the carefully identified orthologs of that family. The approach depends on complete microbial genomes and on careful manual curation of each COG, aimed at avoiding annotation errors and overprediction [PMID 25428365](https://pubmed.ncbi.nlm.nih.gov/25428365/). The update expanded genome coverage to representative complete genomes from all bacterial and archaeal lineages down to the genus level. The authors report that the original COG assignments had an error rate below 0.5% [PMID 25428365](https://pubmed.ncbi.nlm.nih.gov/25428365/). This is a statement about curated COG assignments. It is not a measure of keyword scanning or of KO-marker substitution. The paper also notes that functions of many previously uncharacterized COGs have since been elucidated, including several widespread conserved proteins involved in translation, rRNA maturation and tRNA modification [PMID 25428365](https://pubmed.ncbi.nlm.nih.gov/25428365/). The evidence is an abstract only, so the details of the curation are not available here.

The corpus is consistent with this literature in one respect. Curated, family-level annotation is the stronger signal, and its value depends on curation that avoids overprediction. The hub's cases of failure involve labels that lack this specificity. K02030 is a generic amino acid ABC transporter substrate-binding family. Filtering eggNOG by it returns 46,369 hits, almost none of them xoxJ, whereas the specific bakta product call matches 61 genomes. The ribosomal KO range K02860-K02899 + K02950-K02998 mixes universal and accessory variants. Both cases show what happens when a coarse or stale label is used as a proxy for a specific function, which is the overprediction that the COG curation aims to prevent [PMID 25428365](https://pubmed.ncbi.nlm.nih.gov/25428365/). The corpus's cautions about the 462-OG "other_or_unannotated" bucket also fit the paper's point that annotation of many families is still incomplete.

The corpus extends the literature but does not test it. The COG paper does not address keyword scanning of free-text descriptions, KO markers that are absent from KEGG (such as omcS and mtr multi-heme cytochromes), or the lack of a Bacillota_B tier in eggNOG. The corpus findings on these points are novel relative to this candidate, and they rest mostly on single projects. The hub itself says they illustrate failure modes and do not measure an error rate. The Bacillota_B project's corrected iron-reduction rates of 40–56% drew on PFAM hits and CXXCH motif counting. The reusable triple-signal detector that combines curated PFAMs (PF02085, PF22678) with CXXCH counting is a proposal in the report, not an established or validated method. The COG paper's error rate below 0.5% should not be read as support for the corpus's detection methods, and nothing in it is in tension with the corpus.

## Keyword scanning misses and misclassifies

A pre-registered keyword list misses signals that are encoded in gene-family or domain names. In Bacillota_B enriched OGs, the scanner left a 462-OG "other / unannotated" bucket that held substantial anaerobic-respiration and electron-transfer signal. The missed items included COG1977 molybdopterin, DsrEFH and 2-oxoglutarate ferredoxin oxidoreductase. The report proposes an LLM-based pass over eggNOG Description and bakta product text to count categories more accurately. [src: bacillota_b_subsurface_accessory]

The same failure appears elsewhere.
- In aromatic_catabolism_network, ACIAD1710 (4-carboxymuconolactone decarboxylase) was classified "Other". The keyword list had "muconate" but not "muconolactone". [src: pitfalls] Co-fitness analysis recovered pcaC (r=0.978 with the Aromatic pathway). The report advises validating keyword classifiers against known category members. [src: pitfalls]
- Environment harmonization leaves 17% in "Other", because keyword matching misses site-specific labels and non-English terms. [src: env_embedding_explorer]
- PGP (plant growth promoting) gene detection that relies on exact gene names (nifH, acdS, pqqC) misses genes annotated only by product description or variant names. [src: pgp_pangenome_ecology]
- Prophage identification by keyword/Pfam matching may include false positives such as phage-defense systems and miss divergent prophages. [src: prophage_amr_comobilization]
- A gene-name search for NDH-2 may miss orthologs because annotation varies. [src: respiratory_chain_wiring]

A keyword tier can still hold up. Tier 1 bakta_amr genes (N=110) and Tier 2 keyword-annotated genes (N=691) had indistinguishable fitness distributions (KS p = 0.17). That result shows the keyword expansion did not dilute or bias the signal in that case. [src: amr_fitness_cost]

## Sparse or coarse annotation tiers

Gene-name matching can be far less sensitive than orthology-based calls. For Psl detection, KOs K20997–K21005 in eggnog_mapper_annotations gave ~95% prevalence versus <1% by gene name alone. [src: pitfalls]

Missing or incorrect KEGG annotations can underestimate genes per pathway. [src: pathway_capability_dependency] eggNOG Pfam annotations may miss divergent SNIPE homologues, and no gene cluster held both DUF4041 and canonical GIY-YIG (PF01541). [src: snipe_defense_system]

Coarse tiers limit resolution. Some enriched Bacillota_B OGs sit at root level. eggNOG has no Bacillota_B-specific tier, because Bacillota_B is GTDB-defined while eggNOG uses NCBI taxonomy. [src: bacillota_b_subsurface_accessory]

Some genes resist annotation altogether. Only 4.0% of truly dark genes have Pfam hits and only 4.6% have KEGG KOs. eggNOG-mapper gives partial signal for 43.5% of truly dark clusters, but 55.4% of COG (clusters of orthologous groups) assignments are category S, function unknown. [src: truly_dark_genes]

Annotation coverage also matters for cofitness. One report concludes that genome-wide cofitness analyses need high-coverage, uniformly computed annotations, and that InterProScan on pangenome cluster representatives provides them. [src: amr_cofitness_networks] See also [[concepts/annotation-coverage-and-resolution-in-genome-wide-cofitness-analysis]].

## Wrong or unavailable KO markers

The clay_confined_subsurface project used K07811, K17324 and K17323 as iron-reduction markers. These KOs encode TMAO reductase, glycerol ABC (ATP-binding cassette) ATP-binding protein and glycerol ABC permease. KEGG has no canonical KO for Geobacter omcS or the Shewanella mtr multi-heme outer-surface cytochromes, so the analysis substituted unrelated genes. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] A sister project independently flagged this as systematic: KEGG-based marker mining for niche genes without canonical KOs silently substitutes unrelated functions. [src: clay_confined_subsurface]

The Bacillota_B report attributes the clay project's "Mitzscherling rock-attached signature in shallow clay" to this artefact. Mismatched gene IDs combined with an eggNOG-mapper threshold that filters sequence similarity, not KO identity, produced it. [src: bacillota_b_subsurface_accessory] See [[concepts/reliability-of-kegg-ortholog-markers-for-multi-heme-cytochrome-iron-reduction]].

KO K02030 is a second case. It is the generic amino acid ABC transporter substrate-binding protein family. Filtering eggNOG for it returns 46,369 hits across nearly every phylum, almost none of them xoxJ. The specific bakta product call matches just 61 genomes. [src: discoveries] The lanthanide atlas found 41 genomes called by both sources, 46,369 by eggNOG only and 20 by bakta only, and it trusts bakta only. [src: lanthanide_methylotrophy_atlas] The discoveries digest says to use bakta product or eggNOG Preferred_name='xoxJ' and never K02030. [src: discoveries]

Labels can fail too. eggNOG Preferred_name='lanM' returned 505 false positives in unrelated gut Bacillota. The report suggests the seed-ortholog labelling is stale or propagated from a misannotation. [src: lanthanide_methylotrophy_atlas]

Ribosomal classes show the same problem. The description-matched neg_ribosomal class in NB09b was dominated by clade-restricted accessory proteins and false matches. NB09c kept its Pfam-accession positive controls unchanged, as more specific than description matching. The strict KO range K02860-K02899 + K02950-K02998 is a pre-2000 numbering approximation that mixes universal and accessory r-proteins, so 3 ribosomal_strict pairs still fail. Its neg_ribosomal_strict class had n 83 and median Sankoff/n_present 18.83 (q25=0.11, q75=23.13, bimodal). Description-match class detection that was mostly clean at UniRef50 did not survive KO aggregation, because the 50% majority-vote threshold admits accessory members. The report recommends KEGG's modern bacterial r-protein KO list, or relying on tRNA-synth and RNAP (RNA polymerase) core only. [src: gene_function_ecological_agora]

## Multi-signal detection as a correction

A Pfam audit shows what a second signal can recover. Pfam LIKE recovery added 4,217 species that gained at least one marker InterProScan had missed (2,872 nitrogen fixation, 1,082 CWDE (cell wall degrading enzyme) pectinase, 811 CWDE cellulase). The gene-name keyword fallback in Phase 1 NB02 was unaffected by that audit. [src: plant_microbiome_ecotypes]

For multi-heme cytochromes the Bacillota_B report proposes triple-signal detection. It combines curated PFAMs (PF02085, PF22678) with CXXCH heme-motif counting on gene_cluster.faa_sequence, for use when KEGG KO assignment is unreliable. The report says the pattern applies across the pangenome for iron-reduction or extracellular-electron-transfer questions. [src: bacillota_b_subsurface_accessory] See [[entities/multi-heme-cytochrome-detector]].

Within Bacillota_B the cytochrome PFAMs are sparse, with only ~6 clusters across all four PFAMs. [src: bacillota_b_subsurface_accessory] The list gives hits and clusters per PFAM.
- PF02085.21 (Cytochrom_CIII): 4 hits, 4 clusters. [src: bacillota_b_subsurface_accessory]
- PF00034.26 (Cytochrom_C): 1 hit, 1 cluster. [src: bacillota_b_subsurface_accessory]
- PF13442.11 (Cytochrome_CBB3): 1 hit, 1 cluster. [src: bacillota_b_subsurface_accessory]
- PF22678.1 (Cytochrom_c_NrfB-like): 1 hit, 1 cluster. [src: bacillota_b_subsurface_accessory]
- PF14537 (Cytochrom_NNT): 0 hits, 0 clusters. [src: bacillota_b_subsurface_accessory]

PF14537 is silently absent, matching the documented plant_microbiome_ecotypes pitfall. CXXCH motif counting carried most of the NB06 iron-reduction (IR) signal, so the corrected IR rates (40–56%) are far higher than PFAM-only detection would yield. [src: bacillota_b_subsurface_accessory]

## Open Directions

- Run the proposed LLM pass over eggNOG Description and bakta product text for the 462-OG "other / unannotated" Bacillota_B bucket. Recount categories against the keyword scan to measure the undercount.
- Re-run the clay_confined_subsurface iron-reduction comparison with PFAM plus CXXCH detection in place of K07811, K17324 and K17323. This would test whether the rock-attached signature survives.
- Rebuild the ribosomal housekeeping class from KEGG's modern bacterial r-protein KO list. Check whether the bimodal Sankoff/n_present distribution disappears.
- Audit other generic KOs for specificity, as was done for K02030, by comparing KO hit counts with bakta product matches.
- Check which PFAMs in other marker panels are silently absent, as PF14537 is, before relying on PFAM-only detection.
