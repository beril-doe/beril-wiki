---
type: "Concept"
description: "How the choice of detection evidence (eggNOG descriptions, specific or broad Pfam/InterPro domains, versioned domain IDs) changes marker-gene and defense prevalence estimates or produces false absences, and how to detect and recover them."
sources: ["summaries/alphafold_msa_annotation__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/pitfalls.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_ecology__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Domain-based marker detection and annotation-method bias

Detection evidence changes marker-gene and defense prevalence estimates. Permissive eggNOG description matching over-counts CRISPR, and a broad helicase Pfam anchor distorts DISARM. [src: phage_defense_arsenal] Versioned Pfam IDs and incomplete tables produce false absences. [src: plant_microbiome_ecotypes] In the SNIPE case, the choice of Pfam accession decides which proteins a search finds, and PF01541 was found to be the wrong family for the SNIPE nuclease. [src: snipe_defense_system] The CRISPR over-count and the bakta Pfam gaps are each reported with direct counts from one project. [src: phage_defense_arsenal, plant_microbiome_ecotypes]

## Over-counting from broad evidence

Permissive eggNOG description matching inflates CRISPR prevalence relative to a specific domain. A broad Pfam anchor can also distort results, as the DISARM case shows. [src: phage_defense_arsenal]

In phage_defense_arsenal, eggNOG description-based CRISPR detection gave 96 % species prevalence, versus ~55 % with the specific Cas1 Pfam (PF01867). The report calls this a ~40 percentage point over-count. It warns that CRISPR prevalence comparisons must state their detection method, because the gap on the same pangenome is an interpretation trap. Its prevalence numbers are upper bounds. The combined eggNOG OR Pfam presence set favors recall, so CRISPR-Cas syndrome specificity may be slightly underestimated, but significance is not. [src: phage_defense_arsenal]

Broad Pfam markers need extra filtering:
- Retron RVT_1, DISARM PLD/SNF2 and Gabija UvrD needed anchor+context filtering at species level. [src: phage_defense_arsenal]
- CRISPR Cas1, CBASS SAVED, BREX PglZ and Gabija OLD_TOPRIM_C worked as single-marker calls. [src: phage_defense_arsenal]
- DISARM's accessory-enrichment result is unreliable. Its DrmB SNF2 helicase anchor (PF00176) is a widespread housekeeping-helicase family, and it adds non-DISARM hits that bias the distribution toward core. [src: phage_defense_arsenal]
- The report calls DISARM's near-baseline core fraction almost certainly a detection artefact. [src: phage_defense_arsenal]
- Retron detection uses only the broad reverse-transcriptase Pfam RVT_1 (PF00078). [src: phage_defense_arsenal]
- The stringent retron variant adds a defense-context filter, not a retron-specificity filter. [src: phage_defense_arsenal]
- That filter is essentially a no-op (15,109 → 15,098; 11 species dropped). [src: phage_defense_arsenal]
- Retron results should therefore be read as reverse-transcriptase candidates in defense-syndrome context. [src: phage_defense_arsenal]

The same pattern appears for prophages. The eggNOG-description prophage classifier is deliberately broad. It also matches host integrases and cell-wall lysins. As a result, n_prophage_modules saturates at 7 for 35 % of species and is not a specific prophage count. [src: phage_defense_arsenal] The prophage_ecology report proposes running geNomad or VIBRANT on representative genomes to estimate false positive/negative rates of the annotation-based approach and calibrate module prevalence estimates. [src: prophage_ecology]

Some other methods share the problem. The eggNOG OG (ortholog group) breadth classification does not discriminate among dark gene candidates: 99.9% of dark gene clusters (30,721 of 30,756) map to universal breadth. [src: functional_dark_matter] Gene-name-only PGP (plant growth promoting) detection misses genes annotated only by product description or variant names. [src: pgp_pangenome_ecology] GapMind does not detect non-canonical or poorly characterized pathways. [src: essential_metabolome]

## Sensitivity limits of eggNOG Pfam annotation: the SNIPE case

In snipe_defense_system, domain-level detail decides what a marker call means. The report specifies PF13250 (or the domain names DUF4041 / T5orf172) for the SNIPE binding domain and PF13455 for the nuclease. It identified SNIPE homologues by the DUF4041 (PF13250 / IPR025280) Pfam domain in eggNOG annotations. DUF4041 is the report's diagnostic SNIPE domain; it was detected in 4,572 gene clusters across 1,696 species spanning 33 bacterial and archaeal phyla. A domain-assignment table gives DUF4041 as PF13250 and IPR025280, renamed "SNIPE associated domain", with 1,612 proteins and 2,466 species. The report notes that DUF4041 is strongly associated with SNIPE, but some hits may be non-SNIPE proteins. [src: snipe_defense_system]

The original SNIPE paper (Saxton et al. 2026) refers to "DUF4041" and "GIY-YIG" by name without citing Pfam accessions. The SNIPE nuclease is Pfam PF13455 (Mug113), in GIY-YIG clan CL0418 but not the canonical GIY-YIG family. The report queried GIY-YIG (PF01541) independently and found it was the wrong family for the SNIPE nuclease. InterPro/UniProt analysis of the Escherichia coli SNIPE protein A0A0A1A5Z2 shows its nuclease domain is PF13455 (Mug113, "Meiotically up-regulated gene 113"), not PF01541. The protein is 558 aa, with PF13250 at positions 232–333 (DUF4041 / SNIPE, DNA/TMP binding) and PF13455 at positions 443–520 (nuclease). The two Pfam families both sit in the GIY-YIG clan, which explains the paper's superfamily-level description. [src: snipe_defense_system] See [[entities/mug113-nuclease-domain-pf13455]] and [[entities/canonical-giy-yig-nuclease-family-pf01541]].

The consequence is that a canonical GIY-YIG search finds the wrong proteins. The 74,686 PF01541 clusters are not SNIPE nucleases; they are restriction enzymes, DNA repair enzymes and other family members. Canonical GIY-YIG (PF01541, IPR000305) covers 68,148 proteins and is not the SNIPE nuclease. No gene cluster carried both DUF4041 and PF01541 in eggNOG Pfam annotations. The co-occurrence analysis found zero DUF4041+PF01541 overlaps, and the output named for the original "both domains" strategy contains all DUF4041 hits. The report treats the absence as genuine, not an annotation artifact, because they are different Pfam families. [src: snipe_defense_system]

The reverse problem is missed nuclease domains. Only 54 of 4,572 DUF4041 clusters carry the "Meiotically up-regulated gene 113" description, consistent with full-length SNIPE proteins. The report suggests many SNIPE nuclease domains go undetected, and warns that eggNOG Pfam annotations may miss divergent SNIPE homologues. [src: snipe_defense_system]

The description-level check also estimates false positives within the DUF4041 set. The top two descriptions, T5orf172 (2,109) and DUF4041 (1,566), account for 3,675/4,572 clusters (80.4%) and are judged bona fide SNIPE-family proteins. The remaining ~20% (897 clusters) have unrelated primary annotations, such as Histidine kinase (319) and seryl-tRNA aminoacylation (238). The report suggests DUF4041 is a secondary domain there and that these are likely annotation noise. A stricter description filter would retain ~80% of clusters without substantially affecting the 86.7% accessory rate or taxonomic patterns. The COG (clusters of orthologous groups) categories of DUF4041 clusters were D (cell cycle) 1,533, T (signal transduction) 1,118, J (translation) 1,066 and M (cell wall/membrane) 834. InterPro renamed IPR025280 from "Domain of unknown function DUF4041" to "SNIPE associated domain". The co-occurrence analysis used eggnog_mapper_annotations Pfam columns, with the E. coli architecture checked by InterPro and UniProt REST (representational state transfer) APIs. [src: snipe_defense_system]

## False absences from the wrong table or identifier

Pfam identifier format and table choice can return zero rows for a marker that is abundant elsewhere. [src: plant_microbiome_ecotypes] See [[concepts/reference-database-table-choice-and-pfam-versioning-in-lakehouse-queries]] and [[entities/bakta-pfam-domains]].

### Versioned IDs and domain names

- In plant_microbiome_ecotypes, the exact-ID query returned zero rows because bakta_pfam_domains stores versioned IDs such as PF00771.22. [src: plant_microbiome_ecotypes] The report gives the example PF13629.12 versus bare PF00771, and says this caused zero hits in the original NB02 query. [src: plant_microbiome_ecotypes]
- NB02 therefore found no Pfam hits, likely from the query format, and classified by gene name, KEGG KO and product keywords instead. [src: plant_microbiome_ecotypes] Its data/pfam_marker_hits.csv has 0 rows. [src: plant_microbiome_ecotypes]
- Earlier, the pitfalls digest recorded 0 hits across all 11 domains tested. It only hypothesized domain names, versioned accessions or different join logic, and left the correct format unresolved. [src: pitfalls] The plant_microbiome_ecotypes report later identified versioned IDs as the cause. [src: plant_microbiome_ecotypes]
- NB13 Cell 3 resolved this with a LIKE 'PF00771%' pattern that recovers the versioned IDs. [src: plant_microbiome_ecotypes] Prefix matching on the 10 Phase 2b marker Pfams recovered 19,364 domain hits across 7,962 species. [src: plant_microbiome_ecotypes] The hits are in data/pfam_recovery_hits.csv and the cohort impact in data/pfam_recovery_impact.csv. [src: plant_microbiome_ecotypes]
- Five of the 10 Pfam IDs produced hits. NifH PF00142 had 6,632 hits, 4,040 species and 32.4% core. GH5 PF00150 had 6,898 / 3,234 / 25.9%. [src: plant_microbiome_ecotypes]
- Pectate lyase 3 PF12708 had 4,149 / 2,283 / 24.6%. Pectate lyase PF00544 had 1,115 / 546 / 20.8%. T6SS VgrG PF05943 had 570 / 343 / 10.9%. The remaining five returned 0 hits. [src: plant_microbiome_ecotypes]
- Domain names cause the reverse mismatch. In phb_granule_ecology, all phaC clusters were classified "other_pfam" because eggNOG PFAMs use domain names, not accession IDs. [src: phb_granule_ecology]
- The report proposes mapping PF00561 to Abhydrolase_1 and PF07167 to PhaC_N. [src: phb_granule_ecology] This would allow Class I-IV classification of the 11,792 phaC clusters. [src: phb_granule_ecology]
- In snipe_defense_system, searching PFAMs for PF13250 returned 0 rows, while DUF4041 returned 2,962. [src: pitfalls] Wrong accession lookups can also show up as missing expected co-occurrences. [src: pitfalls] See [[entities/snipe]].
- The correct accessions are DUF4041 = PF13250 (IPR025280), not PF13291 (ACT_4). [src: pitfalls] The SNIPE nuclease is PF13455 (Mug113, GIY-YIG clan CL0418), not PF01541. [src: pitfalls]

### Silent gaps in bakta_pfam_domains

The bakta table misses whole families. A full audit of all 22 marker Pfams queried across NB02 and NB10 is stored in data/pfam_bakta_ips_audit.csv (22 rows, dated 2026-04-25). It found 12 of the 22 completely absent from bakta_pfam_domains despite being abundant in interproscan_domains, mostly T3SS/T4SS/T6SS markers. The silent-gap set is dominated by secretion-system components. T3SS (type III secretion system) examples with their InterProScan hit counts: PF00771 (18.6K), PF01313 (13.6K), PF01514 (15.0K), PF02579 (16.8K), PF04610 (15.6K), PF07916 (8.4K), PF09599 (0.3K) and PF01312 (22.0K). T4SS (type IV secretion system) examples are PF03135 (11.0K) and PF03743 (17.5K). T6SS (type VI secretion system) examples are PF05936 (7.5K, Hcp tube) and PF04183 (7.5K). [src: plant_microbiome_ecotypes]

Even the 10 marker Pfams present in bakta, mostly nitrogen fixation and CWDE (cell wall degrading enzyme) markers, return only 10–35% of the InterProScan hit count, so they are systematically undercounted but non-zero. The report proposes that bakta uses a reduced "core" Pfam HMM profile set while InterProScan uses the full Pfam-A release. [src: plant_microbiome_ecotypes]

### What the gap did and did not change

The plant microbiome report's biological claims are unaffected. NB10 already used interproscan_domains (signature_acc) for T3SS, T4SS, T6SS and CWDE markers, so its 280,193-hit recovery was correct. Phase 1 NB02's fallback to gene-name keyword matching was also unaffected. InterProScan found 280,193 marker domain hits across 24,595 species, including 2,804 additional species with CWDE cellulase/pectinase domains (PF00150, PF00544) missed by the Phase 1 bakta-only search. [src: plant_microbiome_ecotypes]

For secretion systems, the NB13 Pfam LIKE recovery confirmed rather than expanded the InterProScan numbers. For nitrogen fixation and CWDEs it added 4,217 species gaining at least one new marker: 2,872 for nitrogen fixation, 1,082 for CWDE pectinase and 811 for CWDE cellulase. These are cases where bakta and InterProScan diverge and InterProScan missed some that bakta found. The report recommends treating bakta_pfam_domains as a supplement to, not a substitute for, interproscan_domains, and cross-checking Pfam queries before concluding a function is absent. [src: plant_microbiome_ecotypes]

phage_defense_arsenal found the same for defense markers: CRISPR Cas1 PF01867 returns 0 hits in bakta_pfam_domains but ~25K in InterProScan. It tested 19 markers across 7 systems against both tables. [src: phage_defense_arsenal]

gene_function_ecological_agora reproduced the pitfall. Its plan used bakta_pfam_domains, with HMMER recomputation as a fallback for the 12/22 missing markers seen in the earlier audit. Its audit found 7 of 33 marker Pfams with zero clusters in bakta_pfam_domains. These included all 4 critical PSII (photosystem II) Pfams: PsbA/PF00124, PsbB/PF02530, PsbC/PF02533 and PsbD/PF00421. interproscan_domains had only 1 zero-coverage marker, PF13415, a minor HATPase variant. The report calls it the authoritative Pfam source. Median bakta/IPS coverage ratio was 0.102, so IPS has ~10× higher coverage on average. The report therefore chose interproscan_domains for all Phase 3 architectural work, which removed the need for HMMER recomputation. The Cyanobacteria PSII hypothesis test would have been structurally impossible on bakta. [src: gene_function_ecological_agora] See [[entities/interproscan-domain-annotation]].

## Source-specific unreliability for individual markers

In lanthanide_methylotrophy_atlas, calibration found eggNOG Preferred_name='lanM' unusable and KO (KEGG ortholog) K02030 non-specific for xoxJ. bakta product is the trustworthy lanmodulin source. In the hit-bearing genome matrix, for lanmodulin, 0 genomes were called by both sources, 505 by eggNOG only and 62 by bakta only. The report trusts bakta only because the eggNOG name is noise. [src: lanthanide_methylotrophy_atlas]

Domain annotation reaches further than structure. The alphafold_msa_annotation report interprets domain annotation coverage above the AlphaFold bridge coverage (29.3%) as showing that sequence-profile annotation reaches further into sequence space than structural homology. [src: alphafold_msa_annotation] A KEGG REST → UniProt → InterPro audit of 140 primary KOs confirmed metal-binding clan membership or metal-binding singleton Pfams in 10/140 KOs (7.1%). [src: comprehensive_metal_ecology]

## Remedies

- Use specific domains as single-marker calls. Add anchor+context filtering for broad ones. [src: phage_defense_arsenal]
- Query versioned Pfam IDs by prefix (LIKE 'PF00771%') and cross-check against interproscan_domains. [src: plant_microbiome_ecotypes]
- Search by the specific accession for the domain of interest (PF13250 and PF13455 for SNIPE), not the family named in a paper. [src: snipe_defense_system]
- Refine Retron, DISARM and Gabija detection with PADLOC's MacSyFinder-style operon-level rules (multi-Pfam plus gene-order constraints). [src: phage_defense_arsenal] These rules should remove the housekeeping-helicase false positives that inflate DISARM and reduce retron specificity. [src: phage_defense_arsenal] The report predicts this would fix DISARM enrichment without changing qualitative conclusions. [src: phage_defense_arsenal]
- Apply a Millman-2020-Table-S1 retron-effector Pfam filter. This design deviation is recorded in RESEARCH_PLAN.md Revision History v2. [src: phage_defense_arsenal]

## Open Directions

- Rerun the defense prevalence survey with operon-level rules (multi-Pfam plus gene order) for Retron, DISARM and Gabija. This would test whether DISARM's core fraction stops being near-baseline.
- Run one audit that compares every marker Pfam across bakta_pfam_domains and interproscan_domains, using prefix matching for versioned IDs. This would turn the per-project gap lists into a general rule for which markers bakta misses.
- Rebuild the phaC Pfam-to-domain-name map and reclassify the 11,792 clusters into PHA (polyhydroxyalkanoate) synthase Class I-IV.
- Compare eggNOG-description and specific-Pfam detection for other families beyond CRISPR, such as prophage modules, using geNomad or VIBRANT as a reference. This would show how far the ~40-point gap generalizes.
- Search DUF4041 clusters with a PF13455 profile directly, rather than relying on eggNOG Pfam calls. This would test how many SNIPE nuclease domains the 54/4,572 co-annotation misses.
