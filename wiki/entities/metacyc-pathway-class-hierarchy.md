---
type: "Dataset"
description: "Curated pathway class hierarchy from ModelSEEDDatabase used to categorize HUMAnN3 pathways into IBD themes."
sources: ["summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md"]
aliases: ["MetaCyc", "MetaCyc_Pathways.tbl"]
---
# MetaCyc pathway class hierarchy

This page covers the MetaCyc pathway class hierarchy (also MetaCyc, MetaCyc_Pathways.tbl), which was used to categorize HUMAnN3 pathways into IBD themes. ModelSEEDDatabase ships it, and the ibd_phage_targeting v1.8 categorization used it with a 12-theme overlay. [src: discoveries] Evidence comes from one project and the central discoveries digest, which restates that project's result. See [[concepts/ontology-versus-name-pattern-categorization-in-pathway-enrichment-tests]].

## Key facts

- ModelSEEDDatabase provides the hierarchy at /global_share/KBaseUtilities/ModelSEEDDatabase/Biochemistry/Aliases/Provenance/MetaCyc_Pathways.tbl, with 90 %+ coverage of HUMAnN3 outputs. [src: discoveries]
- The ibd_phage_targeting report gives 90 % coverage of 575 HUMAnN3 pathways. [src: ibd_phage_targeting]
- The v1.8 themes include iron/heme acquisition, fat metabolism / glyoxylate, anaerobic respiration, purine/pyrimidine recycling, and aromatic AA / chorismate / indole. [src: ibd_phage_targeting]
- In the digest's v1.8 count, 357/409 (87 %) of pathways had MetaCyc class data. [src: discoveries] 262/409 (64 %) were assigned to ≥ 1 IBD theme. [src: discoveries]
- The report's own comparison states 514/575 pathways categorized in 12 themes. The report and digest give different denominators, and both are stated here. [src: ibd_phage_targeting]
- The digest names KEGG BRITE and the Gene Ontology (GO) biological-process subontology as analogous resources for KEGG / EC-level data. [src: discoveries]

## Why it replaced regex

The v1.7 regex scheme categorized only 44/409 pathways in 7 themes. On the same data and differential-abundance pipeline it gave H3a (b) "FAIL — degenerate". The hierarchy gave "SUPPORTED". The report says the same data gave the opposite verdict, driven by ontology choice, and encoded the lesson as plan norm N17. [src: ibd_phage_targeting]

The H3a (b) failure arose because only 44 / 409 background pathways matched the 7 a-priori categories under the v1.7 regex patterns. The 7 categories were bile-acid, mucin, sulfide, TMAO, eut/pdu, polyamine and AA-decarb. The combined NB07a and NB07b conclusion is that they are too narrow to capture HUMAnN3 MetaCyc Crohn's disease (CD) signal at either unstratified or species-resolved level. The report limits the refutation to the v1.7 category set. It does not conclude that no compositional themes exist, and it says a broader schema derived programmatically from MetaCyc taxonomy is needed. [src: ibd_phage_targeting]

Regex also hid pathways. The v1.7 "0_other" bucket hid 15+ heme/iron pathways. [src: discoveries] MetaCyc places PWY-5920 under HEME-SYN, Heme-b-Biosynthesis, Cofactor-Biosynthesis and Tetrapyrrole-Biosynthesis. [src: discoveries, ibd_phage_targeting]

## Result obtained with it

The v1.8 test found iron/heme acquisition the dominant CD-up theme (OR = odds ratio 8.1, FDR = false discovery rate 7e-6; 15 of 52 CD-up pathways). [src: ibd_phage_targeting] See [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]] and [[summaries/ibd_phage_targeting__REPORT]].

## Recommendation

Plan norm N17 in ibd_phage_targeting prefers curator-validated ontologies or class hierarchies over name-pattern regex for category enrichment. Regex stays as a sensitivity check. [src: discoveries] The report recommends this hierarchy as the default for pathway category-enrichment tests in BERIL projects. [src: ibd_phage_targeting] The digest is summarized at [[summaries/discoveries]].
