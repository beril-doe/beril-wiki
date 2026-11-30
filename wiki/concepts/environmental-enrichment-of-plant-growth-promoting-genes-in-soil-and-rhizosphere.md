---
type: "Concept"
description: "Whether PGP genes are over- or under-represented in soil/rhizosphere species versus other environments, including phylum-controlled and sensitivity analyses and label-quality caveats; stops at presence-based species-level enrichment."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/discoveries.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/metal_resistance_global_biogeography__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md", "summaries/t4ss_cazy_environmental_hgt__REPORT.md"]
---
# Environmental enrichment of plant-growth-promoting genes in soil and rhizosphere

Plant-growth-promoting (PGP) genes are not uniformly enriched in soil and rhizosphere species. In the main species-level survey, acdS, pqqC and hcnC are enriched, nifH is depleted, and ipdC shows no raw difference. The survey compares species by gene presence or absence in soil/rhizosphere species versus other environments. It uses noisy environment labels, so its results depend on label quality. [src: pgp_pangenome_ecology] A separate plant-association analysis, which clusters by genus, keeps only some markers as robust and treats others as genus-level cassette signals or as not robust. [src: plant_microbiome_ecotypes]

## Literature Context

The candidate papers are mostly genome-mining or rhizosphere studies of single strains or single fields. They give context for the corpus but do not test soil enrichment of PGP genes across species. Single-strain studies annotate auxin, siderophore, nitrogen fixation, pyrroloquinoline quinone and ACC deaminase genes in rhizosphere isolates: Rahnella perminowiae S11P1 and Variovorax sp. S12S4 from saffron [PMID 38500021](https://pubmed.ncbi.nlm.nih.gov/38500021/), and Pseudomonas aeruginosa NG61 from sunflower [PMID 35460384](https://pubmed.ncbi.nlm.nih.gov/35460384/). Chryseobacterium cucumeris PCH239 was also characterized, with its siderophore, phosphate and IAA activities validated experimentally [PMID 36884102](https://pubmed.ncbi.nlm.nih.gov/36884102/). Bacillus genomes from maize rhizosphere carry auxin, nitrogen fixation and siderophore elements [PMID 34529229](https://pubmed.ncbi.nlm.nih.gov/34529229/). These are descriptive, each covers one or a few genomes, and none has a non-rhizosphere comparison group. They show that PGP genes occur in rhizosphere isolates. They do not show that the genes are enriched there.

A few papers do compare environments. A maize metagenome study found nutrient-mobilization genes, including nifA, fixJ, norB and pstA, significantly more abundant (α = 0.05) in former-grassland rhizosphere soils than in a second field. This shows that land-use history shapes PGP gene composition [PMID 34573413](https://pubmed.ncbi.nlm.nih.gov/34573413/). Two further studies relate to rhizosphere-versus-bulk enrichment. A rhizosphere Pseudomonas study found root-upregulated genes more abundant in rhizosphere communities than in bulk soil and more prevalent in plant-associated Pseudomonas genomes [PMID 41345977](https://pubmed.ncbi.nlm.nih.gov/41345977/). A wheat drought study reported enrichment of drought-response genes and particular Streptomyces and Leifsonia taxa in the rhizosphere [PMID 40446806](https://pubmed.ncbi.nlm.nih.gov/40446806/). Reviews summarize PGPR genomics and genome mining [PMID 38028595](https://pubmed.ncbi.nlm.nih.gov/38028595/), [PMID 39738995](https://pubmed.ncbi.nlm.nih.gov/39738995/).

The corpus's findings are consistent with this literature in direction. The finding that acdS, pqqC and hcnC are enriched in soil/rhizosphere species fits the view that rhizosphere lineages carry PGP traits, and the plant-association markers match it as well. They extend it, because the comparison uses 1,039 soil/rhizosphere species against 10,233 other species, with phylum-controlled and rhizosphere-only sensitivity analyses (acdS OR 6.98 and 10.6). None of the candidates offers a comparison like that. The within-genus shuffle result is also new here. Only 3 of 15 plant-association markers survived it, and the other candidates do not control for phylogeny at all.

The nifH depletion in soil (OR 0.60) is not directly supported by the candidates. The maize study found nifA enriched in one rhizosphere field relative to another, but that is a different gene and a different contrast [PMID 34573413](https://pubmed.ncbi.nlm.nih.gov/34573413/). It is therefore best read as untested rather than contradicted. The ipdC result changed from non-significant in the raw test (OR 0.79) to depletion under phylum control (OR 0.56). No candidate addresses this, so it is novel and rests on one project. The explanations offered for nifH depletion remain interpretations, not tests.

Overall, the candidates give no soil-versus-other-environment tests of these genes. The corpus's species-level enrichment estimates are therefore not confirmed or challenged by this evidence.

## Species-level enrichment in soil/rhizosphere

The pgp_pangenome_ecology report compared 1,039 soil/rhizosphere species with 10,233 species from other environments. Three of five focal genes were enriched in soil at BH-FDR (Benjamini-Hochberg false discovery rate) q < 0.05. [src: pgp_pangenome_ecology] The table gives prevalence in soil/rhizosphere versus other environments.

| Gene | Soil/rhizosphere | Other | OR | q |
|---|---|---|---|---|
| acdS | 15.8% | 2.6% | 7.02 | 5.1e-62 [src: pgp_pangenome_ecology] |
| pqqC | 43.8% | 21.2% | 2.90 | 2.8e-53 [src: pgp_pangenome_ecology] |
| hcnC | 11.3% | 6.4% | 1.85 | 6.1e-08 [src: pgp_pangenome_ecology] |
| nifH | 12.9% | 19.7% | 0.60 | 5.5e-08, depleted [src: pgp_pangenome_ecology] |
| ipdC | 1.5% | 1.9% | 0.79 | 0.47, ns [src: pgp_pangenome_ecology] |

The discoveries digest repeats the acdS and pqqC odds ratios (7.0 and 2.9) across 27K GTDB species. [src: discoveries] See [[entities/hcnc]].

The ipdC result is a null that changes under phylum control. Raw ipdC soil enrichment is not significant, but the phylum-controlled logistic model gives OR = 0.56, p = 0.027, which indicates soil depletion. [src: pgp_pangenome_ecology]

## Robustness of acdS enrichment

The acdS enrichment survives the controls the report applied. ACC (1-aminocyclopropane-1-carboxylate) deaminase is 7× more prevalent in soil/rhizosphere species, and the effect holds with phylum-level fixed effects in logistic regression (OR = 6.98, p = 4.8e-61). In a strict rhizosphere-only analysis, using genomes with "rhizosphere" or "root nodule" in their isolation source, the OR was 10.6 (q = 7.6e-38). The report relates the result to Manter et al. (2023), who used direct acdS sequencing to show ACCD+ bacteria are more abundant in soil. It also cites the model of Glick (1998) and Ravanbakhsh et al. (2017), in which ACC deaminase helps in ethylene-rich root environments. [src: pgp_pangenome_ecology]

## Plant association: genus-clustered tests

A separate report tested plant association rather than soil. A genus-cluster-robust generalized linear model (GLM) found 8/14 plant-association markers significant at BH-FDR q < 0.05, with 95% Wald confidence intervals excluding zero. Phase 2b used this model, with no L1 shrinkage, to close the earlier question, and complemented it with within-genus permutation. An earlier L1-regularized logit with top-20 genus dummies and log₁₀(genome size) covariates (NB14) gave convergent fits, with 9/17 markers having bootstrap 95% CIs excluding zero. [src: plant_microbiome_ecotypes]

ACC deaminase was the strongest (OR=8.01, 95% CI [4.19, 15.32], q 2.1×10⁻⁹). The other odds ratios were T3SS (type III secretion system) 2.71, nitrogen fixation 2.71 (q 1.3×10⁻³), phenazine 2.12, CWDE (cell wall degrading enzyme) cellulase 1.87, phosphate solubilization 1.68, CWDE pectinase 1.59 and effector 1.35 (q 1.2×10⁻²). [src: plant_microbiome_ecotypes]

Within-genus label shuffling, the strictest species-level null, retained 3/15 markers: nitrogen fixation, ACC deaminase and T3SS. The combined verdict was 3 markers species-level robust, 5 cassette-level (genus-acquired but not species-distinguishing) and 6 not robust under any test. The report reads phenazine, CWDE cellulase, CWDE pectinase, phosphate solubilization and effector as genus-acquired cassette-level plant-adaptation signals: real after accounting for within-genus correlation, but not species-level distinguishers. Twelve markers failed the within-genus shuffle: these five plus IAA biosynthesis, DAPG biocontrol, hydrogen cyanide, siderophore, acetoin/butanediol, T4SS and phytotoxin. [src: plant_microbiome_ecotypes]

The six not-robust markers are DAPG biocontrol, T4SS (type IV secretion system), hydrogen cyanide, IAA biosynthesis, siderophore and acetoin/butanediol. [src: plant_microbiome_ecotypes] In the cluster-robust GLM their results were:
- dapg_biocontrol: OR 0.98, q 0.96. [src: plant_microbiome_ecotypes]
- t4ss: coef −0.02, OR 0.98, 95% CI [0.72, 1.34], q 0.96. [src: plant_microbiome_ecotypes]
- hydrogen_cyanide: coef −0.04, OR 0.96, 95% CI [0.52, 1.76], q 0.96. [src: plant_microbiome_ecotypes]
- iaa_biosynthesis: coef −0.09, OR 0.91, 95% CI [0.40, 2.06], q 0.96, labeled an L1 false positive. [src: plant_microbiome_ecotypes]
- siderophore: coef −0.33, OR 0.72, 95% CI [0.44, 1.17], q 0.26. [src: plant_microbiome_ecotypes]
- acetoin_butanediol: coef −0.38, OR 0.69, 95% CI [0.46, 1.03], q 0.11. [src: plant_microbiome_ecotypes]

Under the cluster-robust model 8/14 markers survived BH-FDR q < 0.05 with |coef| > 0.2, and 13 of 14 agreed with the earlier L1 verdict. The exception was IAA biosynthesis (L1 coef = 0.61, significant; cluster-robust coef = −0.09, p = 0.82), which the report calls an L1-shrinkage artifact. [src: plant_microbiome_ecotypes] Also see [[concepts/phylogenetic-confounding-of-gene-co-occurrence]].

## nifH depletion and its explanation

Diazotrophs are depleted in soil-classified genomes relative to aquatic and host-associated environments. [src: pgp_pangenome_ecology] The digest describes nifH as a separate ecological guild, negatively associated with pqqC and hcnC. [src: discoveries] The report interprets this as consistent with nitrogen fixation being energetically expensive and most relevant in oligotrophic aquatic environments and specific symbioses, not bulk soil. It attributes the overall depletion to the database's nitrogen fixers being mostly aquatic/marine (cyanobacteria, Azotobacter) or host-associated (rhizobia). It also relates the result to Wardell et al. (2022), who describe nif gene mobility on symbiosis islands as mainly relevant in legume-associated Rhizobiales, not free-living soil diazotrophs. The phylum-stratified analysis found an exception: in Bacillota_A, nifH was soil-enriched (OR = ∞, q = 2.5e-4), attributed to soil-specific anaerobic diazotrophs such as clostridia. [src: pgp_pangenome_ecology] These explanations are the reports' interpretations. In the plant-association model, nitrogen fixation is nonetheless enriched in plant-associated genomes. [src: plant_microbiome_ecotypes] See [[entities/bacterial-nitrogen-fixation-nif-genes]].

## Other gene classes enriched in soil

Soil enrichment also appears outside PGP genes, though with different methods and units. Glycoside hydrolase (GH) genes were 3–4× more abundant in fiber-rich environments than in marine (9.0): sheep-rumen 28.9, tomato-rhizosphere 31.9, barley-rhizosphere 37.7 and soil 23.5 mean genes. Glycosyl transferase (GT) genes were enriched in soil (22.8) and rhizosphere (20–25) relative to gut biomes (~11–13). [src: cazyme_pangenome_ecology] The environmental T4SS–CAZy analysis reports biome enrichment of OR=10.4 for barley rhizosphere and OR=4.1 for maize rhizosphere. [src: t4ss_cazy_environmental_hgt] Soil metagenome-assembled genomes (MAGs) were enriched for metal resistance (n=7,939, prevalence 5.8%, OR=5.05, q=1.8e-82). Rhizosphere MAGs were not (n=422, OR=0.66, NS). [src: metal_resistance_global_biogeography] For xoxF, the environmental signal in the pangenome is dominated by soil/sediment (OR=1.92 for any-xoxF, p_BH=6×10⁻³⁹). [src: lanthanide_methylotrophy_atlas] In dark-gene clusters, within-species carrier versus non-carrier tests controlling for phylogeny found significant environmental enrichment in 10/137 clusters (FDR < 0.05). [src: functional_dark_matter] See [[concepts/environmental-biome-enrichment-of-mobile-cazy-gene-content]] and [[concepts/environmental-association-of-lanthanide-dependent-methanol-oxidation-genes]].

## Label quality and sampling caveats

The label-quality caveats below come from specific reports and limit those reports' results. The PGP analysis uses noisy ncbi_isolation_source labels, and NCBI is heavily biased toward clinical and host-associated isolates. Only 1,637 species (5.9% of species with an environment label) are classified as soil/rhizosphere dominant. The report therefore considers the acdS and pqqC odds ratios (7.0 and 2.9) likely underestimates, because many soil isolates carry broader "environmental" labels. [src: pgp_pangenome_ecology] Majority-vote species classification, as in the AMR resistome work, collapses within-species variation and can label species with environmental strains as clinical. A sensitivity analysis at 60–90% thresholds mitigates this. [src: amr_environmental_resistome] In the ecotype reanalysis, of 224 selected species 47 (21%) were majority environmental (Soil, Marine, Freshwater, Extreme, Plant). That report calls its genome-level classification the first test of whether this approach, rather than species-level manual assignment, changes the ecotype conclusion. [src: ecotype_env_reanalysis]

Overlapping labels also limit classification. The Pseudomonas carbon-ecology report attributes its moderate ecology-classification accuracy to small class sizes, overlap between related environment types such as soil and rhizosphere, and the coarse resolution of 62 GapMind pathways. [src: pseudomonas_carbon_ecology]

Two further caveats concern inference. In the ENIGMA carbon census, soil-versus-freshwater enrichment p/q-values are exploratory and uncalibrated, because rank tests treat each metagenome as independent. Significance is inflated, and all 83 genera reach q<0.05. [src: enigma_carbon_census_1] NMDC studies are biased toward terrestrial/soil environments. In the PHB (polyhydroxybutyrate) granule report, environmental enrichment is robust to genome size stratification, but the report says phylogenetically controlled analyses would strengthen it. [src: phb_granule_ecology] See [[concepts/clinical-and-human-associated-sampling-bias-in-genome-collections]] and [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

## Open Directions

- Re-run the soil/rhizosphere versus other contrast with genus-clustered inference for acdS, pqqC, hcnC and nifH. The plant-association GLM used this and the species-level PGP test did not, so it would show which enrichments are species-level and which are cassette-level.
- Rebuild the soil label from broader "environmental" isolation sources and rerun it. This would test the report's expectation that the odds ratios are underestimates.
- Run the nifH test within Bacillota_A and within rhizobial lineages separately. This would check the host-associated versus free-living explanation for depletion.
- Explain the ipdC reversal under phylum control, for example by stratifying by phylum and listing which phyla drive the depletion.
- Check the soil/rhizosphere PGP results against metagenome-based abundance, as the acdS sequencing study did. This would show whether presence-based enrichment reflects abundance.
- Apply the within-genus shuffle to the soil/rhizosphere label for hcnC and pqqC, to see whether they behave like the three species-level plant markers or like the cassette-level ones.
