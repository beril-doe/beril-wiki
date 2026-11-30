---
type: "Concept"
description: "Covers how renamed taxa, differing name formats and non-unique strain names split or falsely merge organisms when matching across cohorts and reference databases; stops at statistical confounding."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/lab_field_ecology__REPORT.md", "summaries/pitfalls.md", "summaries/webofmicrobes_explorer__REPORT.md"]
---
# Taxonomic synonymy and strain-name collisions in cross-database matching

This page covers how renamed taxa, differing name formats and non-unique strain names split or falsely merge organisms when matching across cohorts and reference databases. Renames and format differences split one organism into several rows, for example BacDive "Pseudomonas fluorescens" against GTDB "Pseudomonas fluorescens A". [src: bacdive_metal_validation] Short strain names merge unrelated organisms, for example 12 of 32 ENIGMA pangenome linkages that were genus mismatches. [src: genotype_to_phenotype_enigma, pitfalls] The evidence comes from several projects and the pitfalls digest. Digest entries restate project results, so they are not counted as independent reports.

## Splitting one organism: renames, suffixes and formats

Name differences between databases leave the same organism unmatched, so coverage drops. In bacdive_metal_validation, exact species-name agreement linked 33,535 strains (34.5%). A fallback that removed GTDB suffixes linked 8,692 more (8.9%). [src: bacdive_metal_validation, pitfalls] GTDB adds suffixes such as `_A` and `_B`, adds genus-level splits such as `Pantoea A`, and draws species boundaries differently from LPSN/DSMZ, which BacDive uses. The pitfalls digest says the remaining 56.6% are different species concepts or genera not yet in GTDB r214. [src: pitfalls] See [[entities/gtdb]] and [[entities/bacdive]].

A separate project found a similar ceiling. The bacdive_phenotype_metal_tolerance report states that species-name matching reaches only 38.4% (5,647/27,702 GTDB species). It adds that matching by GCA accession could recover more links but was not implemented. [src: bacdive_phenotype_metal_tolerance] The two figures use different denominators (strains and GTDB species), so they are not directly comparable. The pitfalls digest recommends two-pass matching (exact name, then suffix-stripped base name). For higher coverage it recommends GCA accession to pangenome genome_id matching, which needs `GB_` prefix and version-suffix handling. Small categories can shrink further: BacDive has 31 strains tagged cat3=#Heavy metal contamination, but only 10 match pangenome species with metal tolerance scores. The digest advises computing post-matching sample sizes and power before interpreting results. [src: pitfalls]

> **Erratum.** The report gives 38.4% for two different denominators. 37,368 of 97,334 matched strains is 38.4%; 5,647 of 27,702 GTDB species, the figure this sentence uses, is about one fifth, roughly half what the percentage suggests. [src: bacdive_phenotype_metal_tolerance]

Other projects flag the same naming limits. The cf_formulation_design report uses GTDB species names, which may differ from NCBI names. It uses Pseudomonas_E for a non-aeruginosa Pseudomonas clade distinct from P. aeruginosa. [src: cf_formulation_design] The webofmicrobes_explorer report matches to the pangenome only at genus level. Species-level matching would need strain-to-genome mapping, which it did not attempt. [src: webofmicrobes_explorer] The lab_field_ecology report proposes metagenomic data instead of 16S amplicons, if available in ENIGMA CORAL genome/assembly tables, to match Fitness Browser (FB) organisms at species or strain level. [src: lab_field_ecology]

### Renames and format divergence in cross-cohort microbiome tables

In the [[entities/crohnsphage-data-mart]], cross-cohort pivots split species in two ways. The first is format: a short name (`Faecalibacterium prausnitzii`) against a full lineage string ending in `s__Faecalibacterium_prausnitzii`, within the same database. [src: pitfalls] The ibd_phage_targeting report found three divergent formats in fact_taxon_abundance: CMD_IBD short names, CMD_HEALTHY full MetaPhlAn3 lineage, and KUEHL_WGS Kaiju. [src: ibd_phage_targeting] The second is renaming. CMD_IBD uses modern names and CMD_HEALTHY uses legacy names. Bacteroides vulgatus and Phocaeicola vulgatus share one NCBI taxid after GTDB r214+ genus renaming, yet are treated as separate species. Pivoting on a string key can silently split a species when MetaPhlAn3 database vintages or curatedMetagenomicData processing stages differ. [src: pitfalls]

A naive pivot then gives log₂FC ≈ 28 (≈ 2.68 × 10⁸ fold) for every renamed species, because one cohort's mean abundance collapses to pseudocount. [src: pitfalls, ibd_phage_targeting] The problem applies to any MetaPhlAn3-derived table spanning cohorts processed at different times. It also applies to merging MetaPhlAn output with GTDB-r214+ analyses. [src: pitfalls]

Renames are not limited to one genus. The pitfalls digest lists these:

- Bacteroides dorei, coprocola, plebeius, salanitronis, sartorii, massiliensis and coprophilus, all now Phocaeicola. [src: pitfalls]
- Eubacterium rectale to Agathobacter rectalis. [src: pitfalls]
- E. eligens to Lachnospira eligens. [src: pitfalls]
- E. hallii to Anaerobutyricum hallii. [src: pitfalls]
- Ruminococcus gnavus to Mediterraneibacter gnavus. [src: pitfalls]
- Clostridium bolteae, clostridioforme, symbiosum, innocuum, asparagiforme, hathewayi, citroniae and aldenense to Enterocloster, Hungatella or Erysipelatoclostridium. [src: pitfalls]
- Lactobacillus mucosae and ruminis to Limosilactobacillus or Ligilactobacillus. [src: pitfalls]

### Fixes: normalization and synonymy layers

Format normalization parses the `s__Genus_species` component from lineage strings and strips brackets from short names, giving a canonical "Genus species". A 23-entry hand-curated SYNONYM_MAP in NB00 of ibd_phage_targeting covers the major renames for a targeted species battery. The digest says a systematic layer is mandatory before full-taxonomy cross-cohort aggregation. That layer must be backed by NCBI taxid and use GTDB-version-aware rename tables. [src: pitfalls] ibd_phage_targeting built it as `data/species_synonymy.tsv`. The file maps 2,417 aliases to 1,848 canonical species, using ref_taxonomy_crosswalk NCBI taxid matching supplemented with GTDB r214+ genus renames. The report calls it the project-wide reconciliation backbone that made CMD pooling and Kaiju → MetaPhlAn3 projection tractable. It also calls it a reusable artifact for multi-cohort work. [src: ibd_phage_targeting]

Taxid joins have a limit. The committed ref_taxonomy_crosswalk does not fully resolve the problem, because legacy `Bacteroides_X` rows have `ncbi_taxid = NaN` (not a number) and are orphaned in taxid joins. It also lists B. vulgatus and P. vulgatus as separate rows with different canonical_name values. [src: pitfalls]

## Merging unrelated organisms: strain-name collisions

Short strain names are not unique, so name-based linkage can attach the wrong organism. ENIGMA field isolates have names such as MT20, MT42, GW460-LB6 and FW507-14TSA. Matching them through `ncbi_strain_identifiers` in the GTDB metadata can hit completely unrelated NCBI organisms. [src: pitfalls] The genotype_to_phenotype_enigma report documents this as a systematic hazard for any project linking field isolates to reference databases by short strain identifiers. Its pitfall entry says it affects any project linking ENIGMA strains to the pangenome by name. [src: genotype_to_phenotype_enigma] See [[entities/enigma]].

The scale was large. Matching ENIGMA strains to the pangenome via `ncbi_strain_identifiers` caused 12 of 32 genus-level mismatches. [src: genotype_to_phenotype_enigma, pitfalls] ENIGMA MT20 is Rhodanobacter glycinis from groundwater (Xanthomonadales), but GTDB's MT20 is clinical Streptococcus pneumoniae (Lactobacillales). That match represents 8,434 genomes, 1,751 of them clinical. [src: pitfalls] The collision injected 1,751 spurious clinical genomes into environmental profiles. [src: genotype_to_phenotype_enigma] It contaminated genus-environment profiles with spurious clinical data. [src: pitfalls]

The fix used CORAL brick 522 (GTDB-Tk assignments) for authoritative taxonomy and checked genus consistency. It cut verified linkages from 32 to 20 and eliminated all false matches. [src: genotype_to_phenotype_enigma] The pitfalls digest generalises this. It says to reject linkages where the source genus (for example `enigma.genome_depot_enigma.browser_taxon`) and the GTDB genus disagree. It also says to prefer assembly accession (GCF_*) matching where possible, because it is unambiguous. [src: pitfalls] Related pages: [[concepts/join-key-validity-and-identifier-format-mismatches]] and [[concepts/linking-isolate-and-strain-records-to-reference-genome-databases]].

## Open Directions

- Implement the GCA-accession route that bacdive_phenotype_metal_tolerance left undone. Then compare its recovered links with the 38.4% species-name baseline, to see how much of the unmatched share is naming and how much is truly absent species.
- Check whether ref_taxonomy_crosswalk can fill the NaN taxids of legacy `Bacteroides_X` rows. Then rerun the CrohnsPhage pivot to confirm that the log₂FC ≈ 28 artifacts disappear.
- Apply the genus-consistency check retroactively to other ENIGMA-to-pangenome linkages, and count how many pass beyond the 20 verified.
- Test whether the 2,417-alias synonymy layer transfers to cohorts outside ibd_phage_targeting, and record which renames it misses.
