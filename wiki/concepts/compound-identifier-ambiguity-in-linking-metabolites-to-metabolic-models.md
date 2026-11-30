---
type: "Concept"
description: "How exact-name versus formula-only matching of measured metabolites to biochemistry databases and pathway tools yields definitive, ambiguous or failed links; stops at the matching step, not model predictions."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/discoveries.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pitfalls.md", "summaries/webofmicrobes_explorer__REPORT.md"]
---
# Compound identifier ambiguity in linking metabolites to metabolic models

Exact-name matching of measured metabolites gives definitive links, formula-only matching gives ambiguous ones, and name matching can fail outright. In Web of Microbes (WoM), 69 of 257 identified compounds have definitive ModelSEED links by exact name, and 107 more match by formula alone. [src: webofmicrobes_explorer, discoveries] Evidence is strongest for WoM–ModelSEED and otherwise comes from single projects and digest entries. This page stops at the matching step.

## Literature Context

The candidate papers touch the corpus's topic only indirectly. None of them tests exact-name against formula-only matching of measured metabolites to a biochemistry database, so none directly confirms or contradicts the hub's match rates.

The closest paper is [PMID 32933023](https://pubmed.ncbi.nlm.nih.gov/32933023/). It builds compound coloring identifiers from atom-level graph coloring to harmonize compounds across metabolic databases. With these identifiers it detects 8865 correspondences between KEGG and MetaCyc compounds. Of these, 5451 are confirmed by other identifiers provided by the two databases. A further 1848 unconfirmed pairs are validated by commonality in reaction Enzyme Commission (EC) numbers. The authors also report issues and errors in compound representation in KEGG and MetaCyc. The paper does not compare name-based with ID-based linking and does not say either is unreliable. Its relevance is that it takes a structure-derived identifier route to cross-database compound matching. That is the kind of route the hub proposes with InChIKey and CHEBI in place of names. It also shows that database-side representation problems can affect linking. The hub likewise lists database-side gaps, such as sparse SMILES and InChIKey and missing EC mapping on `reaction`.

[PMID 27983783](https://pubmed.ncbi.nlm.nih.gov/27983783/) addresses a different problem, which is identifying metabolites that are absent from databases. Its metabolic pathway extension approach matches mass differences between metabolite pairs to typical metabolic reactions. In a mouse carnitine dosing study, it putatively identified 93 of 97 altered metabolites, while only half of them could be traced from currently available online databases. This is a mouse study with putative identifications. It shows that database lookup alone can leave many measured metabolites unidentified. That is loosely consistent with the 81 unmatched compounds (31.5%) in the hub. The hub does not attribute those failures to database coverage, so the parallel is only suggestive.

Several other candidates map measured metabolites to pathways or databases as a routine step. [PMID 41323972](https://pubmed.ncbi.nlm.nih.gov/41323972/) identified metabolites with HMDB and Metlin in a study of 89 pregnant women, then mapped 528 differential metabolites to KEGG pathways. [PMID 34617154](https://pubmed.ncbi.nlm.nih.gov/34617154/) mapped 39 altered metabolites onto a KEGG-derived human metabolic network. [PMID 40718131](https://pubmed.ncbi.nlm.nih.gov/40718131/) retrieved KEGG pathways for differential metabolites. [PMID 35387615](https://pubmed.ncbi.nlm.nih.gov/35387615/) built disease-metabolite associations from database mappings. These abstracts do not say how metabolites were matched or how ambiguity was handled. They therefore neither support nor contradict the hub's confidence grading. The osteoarthritis NMR review [PMID 33290503](https://pubmed.ncbi.nlm.nih.gov/33290503/) calls for standardization of metabolite identifications under the Metabolomics Standards Initiative. This is consistent with the hub's caution that formula-only matches are candidate sets, not definitive identifications.

Overall, the corpus's findings are largely novel relative to these candidates. They include the 26.8% exact-name rate, the 1:8.4 formula expansion, the leucine/isoleucine substring collision and the failed GapMind link. The candidates give only general context, in the form of structure-based harmonization and calls for standardized identification.

## Exact-name versus formula-only matching

Exact-name matching gives definitive links, but it covers only a minority of compounds. Formula-only matching reaches more compounds and gives ambiguous links. [src: webofmicrobes_explorer]

Of 257 identified (non-unknown) WoM compounds, 69 (26.8%) match ModelSEED molecules by exact name, and the report rates these as high-confidence 1:1 mappings. Another 107 (41.6%) match by formula only. Those 107 expand to 900 ModelSEED molecules, an average of 1:8.4, which the report rates as low confidence. The total is 176 compounds (68.5%) with a link of mixed confidence, and 81 (31.5%) stay unmatched. [src: discoveries, webofmicrobes_explorer]

The formula ambiguity is concrete. C5H11NO2 matches valine, norvaline, betaine, 5-aminopentanoate and other molecules. The report therefore treats formula matches as candidate sets for manual curation, not definitive identifications. It rates the overall WoM–ModelSEED linkage as moderate. The generated match files hold 75 exact-name rows and 900 formula rows. The matching uses the molecule table of the `kbase_msd_biochemistry` collection. [src: webofmicrobes_explorer] See [[entities/modelseed-biochemistry]] and [[entities/web-of-microbes]].

## Failed links: names that do not carry the identity

Simple name matching failed to link WoM metabolites to GapMind pathways. GapMind pathway names are internal IDs and do not contain simple metabolite names. The report says a pathway-to-metabolite lookup table would enable this link. It proposes building one from the GapMind documentation, mapping each pathway to its substrate and product metabolites. [src: webofmicrobes_explorer] See [[entities/gapmind]].

In the FW300-N2E3 comparison, low matching rates reflect nomenclature differences between WoM, Fitness Browser (FB) and BacDive. They also reflect scope: many WoM metabolites, such as N-acetylated amino acids and nucleotide derivatives, were not tested in FB, BacDive or GapMind. The report cautions that further matches may exist but were missed because of nomenclature. It proposes InChIKey and CHEBI identifiers instead of name matching to expand the WoM–BacDive overlap beyond 8 metabolites. [src: fw300_metabolic_consistency] See [[concepts/matching-exometabolite-profiles-to-gene-fitness-experiments]].

The genotype_to_phenotype_enigma report makes a parallel point. Its condition alignment is string-based and gives 42 molecular matches. It suggests ChEBI-ID canonicalization would likely expand this to 60-80 matches. [src: genotype_to_phenotype_enigma] This is an estimate, not a measured result.

## Approximate matches

The FW300-N2E3 crosswalk includes two approximate FB matches, Cytosine→Cytidine and Uracil→Uridine. These are base-to-nucleoside mappings flagged `fb_match_quality=approximate`. Excluding them reduced testable metabolites from 21 to 19 and shifted mean concordance from 0.937 to 0.930. The report calls this negligible because both matches were already fully concordant. [src: fw300_metabolic_consistency] This is a null result for that one crosswalk. See [[concepts/cross-database-concordance-of-metabolite-evidence]].

## Sparse identifiers and substring matching

Where database IDs are sparse, matching falls back on compound names, which brings its own errors. Only ~2% of compounds in `nmdc_arkin.metabolomics_gold` have KEGG compound IDs populated. [src: discoveries, nmdc_community_metabolic_ecology] The table has kegg, chebi, name, inchi, inchikey and smiles fields. [src: pitfalls] The NMDC community metabolic ecology analysis therefore matched metabolites to pathways by compound-name substrings, not KEGG-based ontologies. [src: discoveries, nmdc_community_metabolic_ecology]

Substring matching risks collisions: 'leucine' matches inside 'isoleucine'. The digest recommends first-match-wins ordering with longer, more specific patterns first. [src: discoveries] In the NMDC analysis, automated review found isoleucine compounds matching the leucine pattern. The fix used first-match-wins in NB04 cell-14, and reported results reflect the corrected run. Three misassigned isoleucine compounds had near-zero completeness-versus-metabolite correlation and diluted the leucine signal. The fix strengthened it from r −0.326 → −0.390 and q 0.045 → 0.022. [src: nmdc_community_metabolic_ecology] Chorismate is rarely detected, so shikimic acid and 3-dehydroshikimic acid serve as proxies. They reflect precursor availability, not chorismate pool size. [src: discoveries] Cysteine, histidine and lysine remain untestable because no compounds were detected. [src: nmdc_community_metabolic_ecology] See [[concepts/genome-predicted-pathway-completeness-and-community-metabolite-chemistry]] and [[entities/leucine-biosynthesis]].

## Gaps on the biochemistry side

The KBase Data Lakehouse biochemistry tables also limit matching. [[concepts/join-key-validity-and-identifier-format-mismatches]] covers related join problems.

- **Reaction IDs:** `reaction.abbreviation` holds KEGG R-numbers for only ~80% of reactions (44,904 / 56,012). The other 20% have no external ID. [src: pitfalls]
- **EC numbers:** There is no EC (Enzyme Commission) column or EC-to-reaction mapping. The digest suggests bridging via eggNOG KEGG_ko/KEGG_Reaction to reaction.abbreviation, or using GapMind pathways. [src: pitfalls]
- **BiGG:** BiGG_Reaction appears in eggNOG annotations but not in ModelSEED tables, so there is no biochemistry-side BiGG mapping. [src: pitfalls]
- **ID format:** ModelSEED IDs use a prefix-colon form, such as seed.reaction:rxn00001 and seed.compound:cpd00001, not bare rxnNNNNN. [src: pitfalls]
- **Structures:** Many molecule rows lack SMILES or InChIKey, so structure joins should be LEFT JOINs. [src: pitfalls]

By contrast, the ADP1 connection scan matched all 230 database compounds (100%) and 1,210 of 1,330 reactions (91%) to biochemistry. [src: acinetobacter_adp1_explorer] In the ENIGMA Carbon Census, all 83 compounds resolved to structures via PubChem InChIKeys, but only 54 linked to KEGG. Of its 74 organism-dark compounds, 33 are KEGG-linked with no reaction in any queried genome and 29 are fully orphan, with no KEGG link. The orphans skew toward necromass: 13/24 necromass versus 16/59 groundwater compounds. [src: enigma_carbon_census_1] See [[concepts/resource-darkness-of-compound-catabolism]].

## Open Directions

- Resolve ChEBI IDs programmatically for the 42 string-matched ENIGMA conditions to test the estimated 60-80 matches.
- Re-run the WoM–BacDive overlap using InChIKey and CHEBI to see whether it exceeds 8 metabolites.
- Build and test the GapMind pathway-to-metabolite lookup table, then measure how many WoM metabolites it links.
- Use structure or reaction context to rank the 107 formula-only WoM matches. Check the top-ranked candidates against the 69 exact-name links.
- Check whether the 29 orphan ENIGMA compounds gain KEGG-independent links through InChIKey or ChEBI.
