---
type: "Concept"
description: "Convergent pathway, gene-cluster and correlation evidence that iron acquisition and genotoxin loci mark adherent-invasive E. coli rather than all Crohn's pathobionts, with comparator caveats; stops at strain-resolved diagnostics."
sources: ["summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md"]
---
# Iron acquisition as an AIEC-specific genomic specialization in Crohn's disease

Iron acquisition and genotoxin biosynthetic gene clusters (BGCs) in the ibd_phage_targeting report mark adherent-invasive Escherichia coli (AIEC) rather than all Crohn's disease (CD) pathobionts. The evidence is convergent: six lines of analysis point the same way. The report states this as a genomic-level confirmation that iron biology in CD pathobionts is essentially an E. coli (AIEC) phenomenon. [src: ibd_phage_targeting] All of it comes from one project, and its comparators and strain resolution are limited, as the caveats below show. The evidence reaches the species level and the AIEC subset only by inference. See [[entities/escherichia-coli]] and [[summaries/ibd_phage_targeting__REPORT]].

## Convergent evidence

The chain of evidence runs from a per-actionable MIBiG lookup through sample-level pathway–species attribution, cohort-level pathway-class enrichment, species–pathway covariation and genomic BGC content, and ends with AIEC literature. [src: discoveries] The report describes the AIEC iron-acquisition claim as supported by five independent streams across three analytical granularities. It reports iron acquisition for the E. coli AIEC subset as OR=8.1 for pathway evidence and OR=44 for BGC evidence, with six independent evidence streams. [src: ibd_phage_targeting] The pathway enrichment converged with NB05 Yersiniabactin/Enterobactin matches, NB07a heme-biosynthesis attribution to E. coli and AIEC literature. [src: discoveries] The report places this narrative beside a bile-acid 7α-dehydroxylation narrative as orthogonal sub-mechanisms. [src: ibd_phage_targeting] See [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]].

### Pathway enrichment
Iron/heme acquisition was the dominant CD-up pathway theme: OR = 8.1 (odds ratio), FDR 7e-6 (false discovery rate), with 15 of 52 CD-up pathways. [src: discoveries, ibd_phage_targeting] This supports hypothesis H3a (b), that CD-up pathways concentrate in IBD-mechanism MetaCyc class themes. The cohort-level enrichment table reports the same values. The detailed row gives background 32 / 409, expected 4.07, OR 8.11, p 5.8e-7 and FDR 7.4e-6. The 15 pathways include heme biosynthesis, heme degradation and siderophore-related pathways. [src: ibd_phage_targeting] See [[entities/fisher-s-exact-test-with-benjamini-hochberg-fdr]].

Caveat: 8 of the 15 iron pathways are menaquinol biosynthesis, which are canonical bacterial respiratory quinones and not strictly E. coli-specific. The strongest signature pathways, ENTBACSYN-PWY and HEMESYN2-PWY, are E. coli-canonical. [src: ibd_phage_targeting]

### Attribution and covariation
NB07a associated heme biosynthesis with E. coli at ρ=0.640 at the sample level. In the same E. coli attribution, rank 1 was GLYOXYLATE-BYPASS (ρ_meta = 0.797), contextualized as fat utilization in the fasting/inflamed gut and AIEC adaptation to the bile-acid environment. See [[entities/glyoxylate-cycle-isocitrate-lyase-and-malate-synthase]]. NB07c found iron-pathway covariation concentrated on E. coli, with mean ρ=0.45 against 0.13 for Anaerostipes caccae. Other Tier-A species correlated weakly with the iron-pathway set: Hungatella hathewayi +0.20, Mediterraneibacter gnavus +0.16 and Eggerthella lenta +0.03. NB07c therefore narrowed the earlier reading. The report's framing became that CD's E. coli (AIEC subset) drives the iron theme, and other Tier-A pathobionts have non-iron specializations. The report ties this to its H. hathewayi purine and trimethylamine (TMA)/choline themes. This **refines** the report's earlier statement that CD pathobionts systematically over-invested in iron acquisition. [src: ibd_phage_targeting]

NB07a attributes E. coli's dominance to three factors: a specialized AIEC repertoire matching MetaCyc, higher relative-abundance variance, and better HUMAnN3 genome-content representation than obligate anaerobes such as E. lenta and E. bolteae. [src: ibd_phage_targeting] Part of the dominance may therefore reflect database representation.

### Gene-cluster content
NB05 flagged Yersiniabactin, Enterobactin and Colibactin matches in E. coli. The first two are iron siderophores, and Colibactin comes from the same pks pathogenicity island. NB05 counted 93 BGCs with MIBiG matches for E. coli. NB08a found 146 BGCs in Tier-A core E. coli, including 54 iron MIBiG and 25 genotoxin MIBiG matches. The 54 iron matches are 19 Yersiniabactin, 16 Enterobactin and 19 siderophore-class, with some redundant per-strain assemblies. The 25 genotoxin matches are 8 Colibactin and 15 Microcin B17, plus 2 Microcin J25. [src: ibd_phage_targeting]

The other Tier-A core species have 0 iron and 0 genotoxin matches. M. gnavus has 58 BGCs with 0 and 0, and E. bolteae has 18 BGCs with 0 and 0. Flavonifractor plautii has 10 BGCs with 0 iron and 0 genotoxin MIBiG matches. [src: ibd_phage_targeting] See [[entities/mediterraneibacter-gnavus]] and [[entities/flavonifractor-plautii]].

Enrichment against background gives iron_siderophore OR=44.4 (54 / 286 against 51 / 9,774; FDR 6.5e-56) and genotoxin OR=234. Both are E. coli-only within the Tier-A core. Bacteriocin_RiPP sits at background rate (OR 1.02, FDR 0.90), a null result. The report rates H3c only partially supported. [src: ibd_phage_targeting]

### Literature
Dalmasso 2021, Prudent 2021 and Dogan 2014 flag iron acquisition as a central AIEC fitness mechanism. [src: ibd_phage_targeting]

## Strain-level interpretation

NB07b found E. coli per-pathway abundance lower in CD within carriers, opposite to its cohort-level CD-up direction. The report reads this as AIEC strain-level specialization. Together with the NB08a iron and genotoxin BGCs, it attributes the E. coli CD association to strain content in an AIEC subset. [src: ibd_phage_targeting] This is an interpretation, not a direct strain measurement.

## Caveats on comparators and resolution

- The OR of 44 is partly inflated by the catalog-wide rarity of iron MIBiG matches (51 / 9,774 = 0.5 %). A matched-niche comparator (gut Proteobacteria plus CD-associated Firmicutes) would be more conservative, and the number is not a precise effect size. [src: ibd_phage_targeting]
- NB08a Test 3 uses a CD-vs-HC main-effect table, so it cannot separate a species-by-BGC interaction from main effects. [src: ibd_phage_targeting] The interaction test needs raw reads and was dropped as a structural scope limitation. [src: ibd_phage_targeting]
- HUMAnN3 species-stratified attribution was dropped for the same reason. NB08a genomic BGC content is the substitute within the no-raw-reads scope. [src: ibd_phage_targeting]
- PhageFoundry lacks explicit AIEC-vs-commensal annotation. Its 188 strains include LF82, LF73, 536, NIC06 and BCH953 as phage isolation hosts, but accurate AIEC coverage needs a literature cross-reference. [src: ibd_phage_targeting] See [[entities/phagefoundry]].
- The UC Davis cohort lacks per-patient AIEC diagnostics. The 8 / 23 Kaiju E. coli-positive patients are assumed to carry an AIEC subset at the prevalence given in Dogan 2014 / Dubinsky 2022. [src: ibd_phage_targeting] See [[entities/uc-davis-kuehl-wgs-crohn-s-disease-cohort]].
- Oral iron supplementation can exacerbate disease activity in a subset of IBD patients. [src: ibd_phage_targeting]

## Implications for targeting

The AIEC-versus-other annotation axis informs whether to target a species broadly or its AIEC subset. [src: discoveries] For the E. coli phage-cocktail component, the report recommends targeting the AIEC subset specifically: Yersiniabactin-, Enterobactin- and Colibactin-positive strains. It proposes Tier-1 phage targeting of E. coli AIEC with the EcoActive cocktail or its own 5-phage cocktail. It requires a strain-resolution diagnostic based on pks-island, Yersiniabactin and Enterobactin gene presence. It dropped the raw-reads strain-resolution test as infeasible. It proposes instead a kbase_genomes survey of pks, Yersiniabactin and Enterobactin co-occurrence, cross-referenced with fact_strain_competition Kumbhari strain-frequency data. [src: ibd_phage_targeting] See [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]].

## Open Directions

- Run the proposed kbase_genomes survey of pks, Yersiniabactin and Enterobactin co-occurrence. Cross-reference it with Kumbhari strain frequencies to estimate how much of E. coli carries the AIEC signature.
- Recompute the iron_siderophore enrichment against a matched-niche comparator (gut Proteobacteria plus CD-associated Firmicutes). This would replace the inflated OR of 44 with a defensible effect size.
- Annotate PhageFoundry E. coli strains against literature AIEC isolates to estimate AIEC phage coverage.
- Repeat the pathway enrichment with menaquinol pathways excluded, to test whether the iron/heme signal holds on E. coli-specific pathways alone.
- Where cohort data allow, test a species × BGC interaction on data with species-stratified BGC abundance, to separate it from the main effects.
