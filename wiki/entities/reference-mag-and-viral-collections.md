---
type: "Dataset"
description: "refdata collections of SPIRE and JGI GEM MAGs and IMG/VR and MetaVR viral sequences."
sources: ["summaries/berdl_data_atlas__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md"]
aliases: ["GEM-MAGs", "IMG-VR", "IMG/VR", "MetaVR", "SPIRE", "refdata"]
---
# Reference MAG and viral collections

Reference MAG and viral collections are the refdata collections of SPIRE and JGI GEM metagenome assembled genomes (MAGs) and of IMG/VR and MetaVR viral sequences.

The atlas report gives their record counts. [src: berdl_data_atlas] The IBD phage-targeting report treats IMG/VR as a priority external resource. [src: ibd_phage_targeting]

## Key facts

The collections `refdata_jgi_gem_mags`, `refdata_spire` and `refdata_jgi_virus` supply reference MAGs and viral sequence catalogs through the tables `genome_metadata`, `imgvr_sequence_info` and `metavr_main`. [src: berdl_data_atlas] See [[summaries/berdl_data_atlas__REPORT]] for the atlas.

| Collection | Records in refdata |
|---|---|
| SPIRE MAGs | 1,158,553 [src: berdl_data_atlas] |
| JGI GEM-MAGs | 52,515 [src: berdl_data_atlas] |
| MetaVR viral sequences | 24,435,662 [src: berdl_data_atlas] |
| IMG/VR viral sequences | 15,677,623 [src: berdl_data_atlas] |

For how these counts compare with other entity classes, see [[concepts/entity-class-depth-and-data-volume-of-a-biological-data-platform]].

## Use in phage targeting

The IBD phage-targeting report ([[summaries/ibd_phage_targeting__REPORT]]) describes IMG/VR as holding about 3M UViGs. It says IMG/VR, together with INPHARED (about 25K phages), covers gut-anaerobe phage-discovery space that the Data Lakehouse's internal `ref_phage_biology` literature curation does not. [src: ibd_phage_targeting]

The report ranks INPHARED and IMG/VR queries for the 3 gut-anaerobe phage-coverage gaps as its highest-priority extension, ahead of Pillar 5 cocktail drafts. It also states that these queries are out of scope under its plan v1.9, which keeps the work inside the Data Lakehouse. It calls them the highest-priority external-data extension before clinical translation. [src: ibd_phage_targeting]

Its HMP2 viromics data has no CRISPR-spacer-derived phage-host predictions. Finding phage for Tier-A hosts would need an IMG/VR cross-reference. [src: ibd_phage_targeting] See [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]] for the wider question.
