---
type: "Concept"
description: "How the choice of category schema (regex on pathway names versus a curated class hierarchy) can reverse a pathway-enrichment verdict on identical data; stops at the specific biology of the enriched themes."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/caulobacter_fur_lipida_loss__REPORT.md", "summaries/discoveries.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/harvard_forest_warming__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Ontology versus name-pattern categorization in pathway enrichment tests

The choice of category schema can reverse a pathway-enrichment verdict on identical data. In the ibd_phage_targeting project, a regex on pathway names gave a degenerate FAIL for hypothesis H3a (b). A curated MetaCyc class hierarchy then gave SUPPORTED on the same data and pipeline. [src: ibd_phage_targeting] The evidence for a full reversal is one project, with a cross-project digest restating it. Other reports supply side evidence on regex false positives, annotation-source effects, annotation-field choice and category resolution, but not a second reversal. See also [[entities/metacyc-pathway-class-hierarchy]] and [[summaries/ibd_phage_targeting__REPORT]].

## Literature Context

The two candidate papers address the same broad problem as this page: the category or background definition used in an enrichment test can shape what the test reports. Neither paper tests regex-on-names against a curated class hierarchy, so neither is a direct precedent for the ibd_phage_targeting reversal.

The first paper concerns bias in the test itself. It reports that the standard hypergeometric enrichment test gave significant P-values for the targets of randomly selected microRNAs. The authors attribute this to an underlying bias in the predicted gene targets of miRNAs as a whole. They built an empirical sampling approach and reanalysed Gene Ontology classes for miRNA lists from 44 published studies. The vast majority of those target sets were not significantly enriched in any functional category after bias correction [PMID 25609791](https://pubmed.ncbi.nlm.nih.gov/25609791/). This is a different setting from microbial pathway data, and it concerns miRNA target sets only. It still supports a general caution on this page: an enrichment verdict depends on how the gene universe and categories are built, and it should be checked against a null. The hub's own v1.7 result fits this caution. Its null also sat at 100% top-3 concentration, so the test was degenerate.

The second paper is the pathDIP 5 database description. It was built to increase functional annotation coverage and reduce bias in pathway enrichment analysis. It maps all curated pathways to 53 pathway ontology-based categories and to seven representative types. It also lets users restrict analyses to selected sources or pathway types, which reduces generic or unrelated pathways, and it offers knowledge-based consolidation of results [PMID 37994706](https://pubmed.ncbi.nlm.nih.gov/37994706/). The abstract describes these design goals. It reports no comparison showing that a verdict changes with the category schema.

The corpus findings sit as follows. The page's preference for a curated hierarchy, plan norm N17, is consistent with the direction of pathDIP 5. That resource also treats ontology-based categories and consolidation as a way to make enrichment more interpretable. The hub's caution about regex false positives, such as "ceramidase" matching "amidase" in Caulobacter, and about broad-substrate enzymes driving module enrichment, is consistent with the bias concern raised for miRNA targets. The hub's core claim is a verdict reversal on identical data. It rests on one project, ibd_phage_targeting, where a regex on pathway names gave FAIL and the MetaCyc class hierarchy gave SUPPORTED for iron/heme acquisition (OR 8.1, FDR 7e-6). The candidate papers do not show such a reversal, so that claim is novel relative to this evidence. It extends the literature with a concrete case, but it is not independently replicated here. Neither paper contradicts the page, and the literature gap leaves the open directions above untested, including a regex that includes heme and iron terms, and a pre-registered theme list.

## The reversal in ibd_phage_targeting

The test asked whether Crohn's disease (CD)-up pathways concentrate in inflammatory bowel disease (IBD)-mechanism themes. It gave opposite verdicts under different category schemas, with the same differential-abundance outputs, statistical test and nulls. [src: discoveries]

### v1.7: regex on pathway names

Regex categorization into 7 a-priori IBD categories matched 44 of 409 prevalence-filtered pathways. [src: discoveries] Only 3 of 52 CD-up pathways fell in the 7-category set. [src: discoveries, ibd_phage_targeting] The test had about zero power, and its null also sat at 100% top-3 concentration. [src: ibd_phage_targeting] The verdict was FAIL, described as structurally degenerate. [src: discoveries, ibd_phage_targeting] NB07a judged H3a v1.7 partially supported: 2 of 3 clauses passed, and clause (b) was degenerate, not a fundamental refutation. The report also re-verified substudy meta-viability for the pathway modality and rejected the "4 meta-viable" framing inherited from taxonomic-modality counts. [src: ibd_phage_targeting]

Species-resolved testing (NB07b) asked whether per-species CD-up pathways in HUMAnN3 stratified-pathway data concentrate in the a-priori categories. It did not rescue the test. H3a (b) was NOT SUPPORTED for all 6 Tier-A core species, but the report calls this verdict structural, because the 7 categories are sparse in per-species pathway repertoires. [src: ibd_phage_targeting] Example rows:

| Species | CD-up | CD-down | Status |
|---|---|---|---|
| Hungatella hathewayi | 16 | 17 | underpowered; 1 of 16 CD-up in the 7-category set [src: ibd_phage_targeting] |
| Mediterraneibacter gnavus | 0 | 0 | untestable; background only 4 pathways in the set [src: ibd_phage_targeting] |
| Escherichia coli | 2 | 18 | underpowered; 0 of 2 CD-up in the set [src: ibd_phage_targeting] |
| Eggerthella lenta | 0 | 0 | untestable; background 3 pathways in the set [src: ibd_phage_targeting] |
| Flavonifractor plautii | 0 | 2 | underpowered [src: ibd_phage_targeting] |
| Enterocloster bolteae | 1 | 3 | untestable; background 3 pathways in the set [src: ibd_phage_targeting] |

The combined conclusion was that the 7 categories are too narrow to capture HUMAnN3 MetaCyc CD signal at either level. The 7 categories were bile-acid, mucin, sulfide, TMAO, eut/pdu, polyamine and AA-decarb. The CMD_IBD unstratified MetaCyc pathway differential-abundance signal did not load preferentially on these classical categories. The report instead described broader themes outside the constructed set: heme/iron, glyoxylate, fat metabolism and allantoin/purines. It also says CD-associated pathways are dominated by biosynthesis and niche-shift signals. [src: ibd_phage_targeting]

The report offered two hypotheses at that stage. Broadening the literature-derived set to alternative-electron-acceptor metabolism, iron acquisition and fat-utilization-in-inflammation might recover the clause (b) signal. Unstratified pathways may also be dominated by housekeeping pathways shared across genera, so species-stratified NB07b was proposed as the next test. [src: ibd_phage_targeting]

### v1.8: curated class hierarchy

v1.8 used the MetaCyc class hierarchy from ModelSEEDDatabase MetaCyc_Pathways.tbl, with a 12-theme IBD overlay. [src: discoveries, ibd_phage_targeting] 357/409 (87 %) of pathways had MetaCyc class data, and 262/409 (64 %) were assigned to at least one IBD theme. [src: discoveries] A separate statement gives 514/575 pathways categorized in 12 themes. The report also gives the hierarchy's coverage as 90 % of 575 HUMAnN3 pathways. [src: ibd_phage_targeting] I cannot reconcile these coverage figures from the claims.

The test was a per-theme Fisher's exact test (CD-up × in-theme) with BH-FDR (Benjamini-Hochberg false discovery rate) across 12 themes. [src: discoveries] A theme counted as supported at FDR < 0.10 and odds ratio (OR) > 1.5. [src: ibd_phage_targeting] See [[entities/fisher-s-exact-test-with-benjamini-hochberg-fdr]].

Iron/heme acquisition emerged as the dominant CD-up theme, with 32/409 background pathways and 15/52 CD-up (29 %), expected 4.07, OR 8.11, p 5.8e-7, FDR 7.4e-6. [src: ibd_phage_targeting] The summary figures are OR = 8.1, FDR 7e-6. [src: discoveries, ibd_phage_targeting] The report says this completely reverses the v1.7 FAIL, driven entirely by schema choice and not by any change in the underlying data. [src: ibd_phage_targeting] The finding converged with E. coli Yersiniabactin/Enterobactin MIBiG matches, NB07a heme-biosynthesis attribution to E. coli, and adherent-invasive E. coli (AIEC) iron-acquisition literature. [src: discoveries] See [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease]].

Seven other themes were not supported, each with FDR 1.0, as the table shows. [src: ibd_phage_targeting]

| Theme | Background | CD-up | OR |
|---|---|---|---|
| anaerobic respiration | 50 | 8 | 1.36 [src: ibd_phage_targeting] |
| mucin/glycan/host | 83 | 11 | 1.06 [src: ibd_phage_targeting] |
| aromatic AA/chorismate/indole | 22 | 3 | 1.09 [src: ibd_phage_targeting] |
| fat metabolism/glyoxylate | 111 | 13 | 0.88 [src: ibd_phage_targeting] |
| AA decarboxylation | 62 | 7 | 0.85 [src: ibd_phage_targeting] |
| purine/pyrimidine recycling | 78 | 7 | 0.63 [src: ibd_phage_targeting] |
| polyamine/urea | 90 | 6 | 0.42 [src: ibd_phage_targeting] |

Among the themes whose rows are given here, only iron/heme acquisition met the support criteria. The claims give no rows for the remaining themes. Fat metabolism/glyoxylate was among the broader themes the report said the CD signal captured outside the constructed category set. It was not supported at cohort level in v1.8. [src: ibd_phage_targeting]

## Why regex missed it

The v1.7 regex did not match "iron" in "PWY-5920: superpathway of heme biosynthesis from glycine". [src: discoveries] Such pathways were silently placed in "0_other", because "heme" and "iron" were not in the regex set. [src: ibd_phage_targeting] The 0_other bucket hid 15+ heme/iron pathways. MetaCyc places PWY-5920 under HEME-SYN, Heme-b-Biosynthesis, Cofactor-Biosynthesis and Tetrapyrrole-Biosynthesis. [src: discoveries]

Regex errors can also add false members. In Caulobacter crescentus, CCNA_01833 glucosylceramidase is a likely false positive in a peptidoglycan set, because "ceramidase" contains "amidase". [src: caulobacter_fur_lipida_loss] See [[summaries/caulobacter_fur_lipida_loss__REPORT]].

## The rule that followed

The report encodes plan norm N17: prefer curator-validated ontologies or class hierarchies over name-pattern regex for category enrichment, and keep regex as a sensitivity check. [src: discoveries, ibd_phage_targeting] It names KEGG BRITE and the GO biological-process subontology as analogous resources for KEGG/EC-level data. ModelSEEDDatabase's MetaCyc table has 90 %+ coverage of HUMAnN3 outputs. [src: discoveries] The report's lesson is that regex on pathway names is a poor substitute for a curator-validated class hierarchy when one exists. It recommends the ModelSEEDDatabase hierarchy as the default for any pathway category-enrichment test in BERIL projects. [src: ibd_phage_targeting]

The report treats the v1.7 verdict as technically correct for its schema but not a scientific refutation. [src: discoveries] It limits the refutation to the v1.7 category set and says a broader, programmatically derived schema was needed. [src: ibd_phage_targeting] It says a structurally degenerate verdict should prompt schema repair, not a scientific conclusion. [src: discoveries] It frames H3a (b) as a follow-up question, not a current refutation. [src: ibd_phage_targeting]

## Related schema and annotation effects

A parallel case of a resource change altering test yield appears in amr_cofitness_networks. There, 0 / 280 enrichment tests were significant at FDR<0.05 with the old annotation, versus 35 / 3,193 with InterProScan GO. [src: amr_cofitness_networks] This compares annotation sources, not category schemas, so I treat it as related, not as a second reversal. See [[concepts/annotation-source-disagreement-and-coverage]].

Two further reports show that the label source and the category resolution also matter. The lanthanide_methylotrophy_atlas calibration found that the curated product field of bakta outperforms eggNOG's Preferred_name for specialty markers such as lanmodulin and XoxJ. The report calls this generalizable beyond rare-earth-element biology. [src: lanthanide_methylotrophy_atlas] See [[entities/bakta]]. The plant_microbiome_ecotypes report notes that complementarity could exist at finer metabolic resolution than its 80 GapMind pathway categories can detect. [src: plant_microbiome_ecotypes] This is a caveat on category resolution, not a measured reversal.

Category sets can also mislead through the members they share. The neon_mag_functional_discovery report warns that module-level enrichment should be cross-checked with per-KO step assignment. A broad-substrate housekeeping enzyme, here an aldehyde dehydrogenase shared by dozens of pathways, can drive spurious module enrichment by itself. [src: neon_mag_functional_discovery] See [[concepts/module-level-enrichment-artifacts-from-broad-substrate-enzymes]].

Two other reports reach conclusions about curated category sets. gene_function_ecological_agora concludes that the substrate-hierarchy claim survives at KO (KEGG ortholog) resolution. [src: gene_function_ecological_agora] harvard_forest_warming concludes that H3 holds genome-wide, but curated C-cycling categories are not the primary driver of the horizon × warming interaction. [src: harvard_forest_warming] The claims do not say whether schema choice affected these results.

## Tensions

- The report's treatment of the v1.7 verdict has two sides. v1.7 FAIL was technically correct under its schema. [src: discoveries] The report also says it should not have been read as a refutation. [src: discoveries, ibd_phage_targeting]
- Coverage figures differ by denominator: 357/409 with class data [src: discoveries], 514/575 categorized [src: ibd_phage_targeting] and 90 % of 575. [src: ibd_phage_targeting] The claims do not explain the difference.

## Open Directions

- Re-run v1.7 with a regex that includes heme and iron terms. Compare it to the v1.8 hierarchy result to separate schema coverage from schema type.
- Run the v1.8 hierarchy test species-resolved (NB07b). Check whether the iron/heme theme appears per species, where the v1.7 test was untestable.
- Audit regex-defined gene sets elsewhere, such as the Caulobacter peptidoglycan set, against a curated hierarchy. Count false positives and false negatives.
- Apply KEGG BRITE or the GO biological-process subontology to KEGG/EC-level data. Test whether any verdict flips.
- Check whether the 12-theme overlay was fitted after seeing the data. A pre-registered theme list would test that.
- Re-run the iron/heme test after per-KO step assignment, to check that no broad-substrate enzyme drives a theme. This addresses the housekeeping-enzyme caveat.
- Repeat a GapMind-based complementarity test at finer than 80-category resolution. This would test whether the plant_microbiome_ecotypes null reflects category coarseness.
