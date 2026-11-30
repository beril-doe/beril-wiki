---
type: "Summary"
description: "Summary of the project Functional Dark Matter — Experimentally Prioritized Novel Genetic Systems."
doc_type: "short"
full_text: "sources/functional_dark_matter__REPORT.md"
---
# Functional Dark Matter — Experimentally Prioritized Novel Genetic Systems

This report asks how many bacterial genes are functionally dark, which of them have measurable phenotypes, and which should be tested first. It finds that 57,011 of 228,709 genes (24.9%) across 48 [[entities/fitness-browser]] (FB) organisms initially lacked functional annotation in the Fitness Browser, and that 17,344 of them have strong fitness effects or are essential. This is the initial Fitness Browser classification, not the report's final annotation state. It then scores and ranks these genes and proposes organisms and experiments. The census integrates four earlier projects with direct Fitness Browser queries. The lab–field and metagenome checks are modest, and the report says so. [src: functional_dark_matter]

## Key Findings

### Dark genes are common, and many have measurable phenotypes
The census gives the scale of the problem: about one in four genes is dark, and 17,344 dark genes have strong fitness defects (|fit| ≥ 2 in at least one condition) or are essential. The report says the count of 57,011 likely overestimates the truly uncharacterized genes, because databases it did not check may annotate some of them. [src: functional_dark_matter] See [[concepts/census-and-evidence-depth-classification-of-functionally-dark-genes]].

### Dark-gene phenotypes look real, but field support is modest
Cross-organism concordance gives 65 ortholog groups with reproducible phenotypes. Dark groups were statistically indistinguishable from annotated ones (Mann-Whitney p=0.17). The report concludes the phenotypes are reproducible, not single-species artifacts. [src: functional_dark_matter] See [[concepts/cross-organism-fitness-concordance-of-dark-gene-orthologs]].

Field-facing tests are weaker. Within species, 10 of 137 clusters show environmental enrichment and 1 of 67 shows AlphaEarth embedding divergence. [src: functional_dark_matter] The lab–field concordance is 29/47 (61.7%). The one-sided binomial test against 0.5 is marginal (p = 0.072), while Fisher's combined probability gives p = 0.031. NMDC metagenome checks confirmed all 4 testable abiotic predictions and all 7 trait predictions. The report calls the abiotic confirmations independent, because the NMDC samples are separate from the pangenome-based carrier analysis. It also says compositional coupling inflates this signal, and the trait correlations show co-occurrence, not causal gene–phenotype links. [src: functional_dark_matter] See [[concepts/concordance-between-laboratory-fitness-phenotypes-and-field-environments-of-gene-carriers]] and [[concepts/compositional-coupling-in-metagenomic-validation-of-carrier-abundance]].

### Function hypotheses are leads, ranked by converging evidence
Pathway gaps, operon context and reannotation supply hypotheses. GapMind found 1,256 organism-pathway pairs, but these are organism-level co-occurrences. Operon predictions gained cross-species synteny and co-fitness checks, which gave 998 double-validated pairs. Bakta reclassified 33,105 (83.7%) of 39,532 pangenome-linked dark genes as not hypothetical. The report ranked 17,344 dark genes on 6 evidence axes. Its "high confidence" label means evidence convergence, not experimental proof. It judges H1 partially supported and H0 partially rejected, and it rejected H1b. Rankings stay highly correlated across weightings (ρ > 0.93), but specific top-50 lists are moderately sensitive (64% retention under conservation-dominant weighting). [src: functional_dark_matter]

### Conservation shows the gaps are broad, not minor
A full-pangenome analysis found that 55.9% of dark-gene ortholog groups are kingdom-level. The report reads this as a fundamental limit on understanding conserved biology. Its earlier eggNOG breadth classification, 99.9% "universal", could not separate candidates. [src: functional_dark_matter] See [[concepts/phylogenetic-breadth-and-pangenome-conservation-of-dark-genes]].

### Experiments depend on organism choice and on essential genes
Two covering-set routes each select 42 organisms from 28 genera and share 39. The report calls them complementary. Both draw only from the 48 FB organisms, 37 of which are Pseudomonadota. Adding 16 non-FB organisms gives a 50-organism set covering 98.7% of ortholog groups across 6 phyla, versus 41 organisms across 4 phyla for FB-only. The report flags the genus-level coverage estimate as an overestimate. Essential dark genes are 55% of the actionable dark matter but score poorly on fitness, so the report ranks them separately and proposes CRISPR interference. [src: functional_dark_matter] See [[concepts/organism-selection-and-taxonomic-coverage-bias-for-experimental-characterization-of-dark-genes]] and [[concepts/essential-genes-as-a-blind-spot-of-transposon-fitness-screens]].

## Census of functionally dark genes in the Fitness Browser

The report's census asks how many genes in the [[entities/fitness-browser]] lack functional annotation and how many of those have measurable phenotypes. It finds that about one in four genes is dark and that 17,344 dark genes have a strong fitness effect or are essential. The counts come from a direct integration of Fitness Browser data with four earlier projects. [src: functional_dark_matter]

### Size of the dark set

Across 48 Fitness Browser organisms (228,709 genes), 57,011 genes (24.9%) lacked functional annotation in the original Fitness Browser annotations, meaning they are labelled "hypothetical protein," DUF, or "uncharacterized". [src: functional_dark_matter] The census built one table of every dark gene across all 48 organisms. It integrated fitness_modules, essential_genome, conservation_vs_fitness and module_conservation with direct Fitness Browser queries. The report says this integration was needed because earlier projects answered different questions and stored results in different formats, so no unified catalog existed. [src: functional_dark_matter]

Dark genes are not spread evenly. Some species have >35% hypothetical genes and others <15%. The report attributes this to differences in annotation depth rather than true functional content. [src: functional_dark_matter]

### Dark genes with measurable phenotypes

Of the 57,011 dark genes, 17,344 have experimentally measurable phenotypes. These are either strong fitness defects (|fit| ≥ 2 in at least one condition) or essentiality (no viable transposon mutants). The report treats these as the experimentally actionable dark matter, with clear biological importance but unknown function. [src: functional_dark_matter]

- 7,787 dark genes (13.7%) show strong fitness effects (|fit| ≥ 2). [src: functional_dark_matter]
- 9,557 dark genes (16.8%) are essential. [src: functional_dark_matter]

Stress conditions (metals, oxidative, osmotic) dominate among dark genes with strong fitness effects. Carbon source utilization and nitrogen source utilization follow. [src: functional_dark_matter]

### Pangenome and module links

The report concludes that the problem is tractable: 17,344 dark genes have measurable phenotypes and 39,532 connect to the pangenome. The 39,532 are 69.3% of the 57,011 dark genes, linked through the conservation_vs_fitness project. Of these, 12,686 are accessory, which the report describes as environment-specific. Of the pangenome-linked dark genes, 511 are both accessory and strongly fitness-affecting. The report calls these the prime candidates for biogeographic analysis and the intersection that matters most for it. [src: functional_dark_matter]

Separately, 6,142 dark genes (10.8%) belong to ICA fitness modules from the fitness_modules project. These modules give guilt-by-association function predictions. [src: functional_dark_matter]

### Limits on the census

- The count of 57,011 likely overestimates the truly uncharacterized genes. The report's later Bakta cross-check bears this out: of the 39,532 pangenome-linked dark genes, Bakta reclassifies 33,105 (83.7%) as not hypothetical, which is 58.1% of all dark genes. [src: functional_dark_matter]
- Module-based function predictions (6,691 from fitness_modules) are guilt-by-association inferences, not direct experimental validation. [src: functional_dark_matter]

## GapMind metabolic gaps and domain-compatible dark gene candidates

GapMind pathway analysis finds many nearly-complete metabolic pathways in species that also carry dark genes with strong fitness effects. The evidence is organism-level co-occurrence plus annotation-based domain matching. It does not assign any gene to a specific missing step. [src: functional_dark_matter]

### Organism-pathway co-occurrence

GapMind pathway gap-filling asks whether dark genes encode missing enzymatic steps in nearly-complete metabolic pathways. Across 44 Fitness Browser-linked species, the analysis found 1,256 organism-pathway pairs. Each pair has a nearly-complete pathway (scored `steps_missing_low`) in a species where dark genes with strong fitness effects co-occur. The query covered 305M GapMind pathway rows, filtered to those 44 species. [src: functional_dark_matter] See [[entities/gapmind]] and [[concepts/metabolic-pathway-gap-filling-by-unannotated-genes]] for background.

Carbon source utilization pathways are the most frequently gapped. [src: functional_dark_matter] The report lists these pathways, with example organisms:

| Pathway | Type | Organisms | Examples |
|---|---|---|---|
| Fucose utilization | carbon | 32 | Marinobacter, P. stutzeri RCH2, D. vulgaris [src: functional_dark_matter] |
| Rhamnose utilization | carbon | 31 | Marinobacter, P. putida, Phaeo [src: functional_dark_matter] |
| Sorbitol utilization | carbon | 30 | D. desulfuricans, D. vulgaris, Miyama [src: functional_dark_matter] |
| Myoinositol utilization | carbon | 28 | P. putida, P. syringae, WCS417 [src: functional_dark_matter] |
| Gluconate utilization | carbon | 26 | Marinobacter, D. desulfuricans [src: functional_dark_matter] |
| Asparagine biosynthesis | amino acid | 24 | across diverse phyla [src: functional_dark_matter] |

Three organisms have the most gapped pathways: Marinobacter (49), D. desulfuricans ME-23 (45) and P. stutzeri (45). The report notes that these organisms also have the largest dark gene complements and the most specific fitness phenotypes. It suggests their "missing steps" may be encoded by functionally dark genes. This is a suggestion, not a tested result. [src: functional_dark_matter]

### Domain-compatible candidates

To go beyond organism-level co-occurrence, the report used curated pathway-enzyme mappings. These combine EC prefixes, PFam families and functional keywords. They identify dark genes whose annotations are compatible with gapped pathways. Of the 1,256 organism-pathway pairs, domain matching gave 42,239 gene-pathway candidates across 3,186 unique dark genes. The report's hypothesis assessment puts the 3,186 genes among 57,011 dark genes. [src: functional_dark_matter]

The candidates split by confidence level:

- 5,398 high-confidence hits, from EC prefix matches. [src: functional_dark_matter]
- 4,687 medium-confidence hits, from PFam family matches. [src: functional_dark_matter]
- 32,154 low-confidence hits, from keyword matches. [src: functional_dark_matter]

Most candidates are therefore low-confidence keyword matches. The report says these candidates narrow the search from all dark genes in a gapped organism to genes with enzymatically plausible annotations. It rates hypothesis H1e (pathway integration) as suggestive, with partial domain-level support. The report describes this matching as a partial answer to the co-occurrence limitation. [src: functional_dark_matter]

### Caveats

- The pairs are organism-level co-occurrences. Each pair is a species with a nearly-complete pathway and dark genes. No direct gene-to-gap enzymatic matching was performed. [src: functional_dark_matter]
- Co-occurrence suggests dark genes could encode missing steps. Confirming this needs EC number matching, structure prediction or experimental validation. [src: functional_dark_matter]
- Full confirmation of gene-to-step assignments requires AlphaFold structure prediction or experimental enzymology. [src: functional_dark_matter]
- GapMind covers amino acid biosynthesis and carbon utilization but not all metabolic functions. [src: functional_dark_matter]
- Dark genes with signaling, regulatory or structural roles are not captured. [src: functional_dark_matter]

## Cross-organism fitness concordance of dark gene ortholog groups

The report found 65 dark gene ortholog groups (OG) present in 3+ Fitness Browser (FB) organisms with measurable cross-organism fitness concordance. Concordance means the orthologs show fitness effects under the same condition classes in different species. A matched comparison found no significant difference in concordance between dark and annotated genes, and the report reads this as support for the claim that dark-gene phenotypes are real and reproducible. [src: functional_dark_matter] The evidence is descriptive concordance scores plus two non-significant tests. See also [[concepts/cross-organism-fitness-concordance-of-dark-gene-orthologs]].

### What concordance shows

The report concludes that concordance confirms reproducible dark-gene phenotypes rather than single-species artifacts. It also says these 65 groups have conserved phenotypes that no single organism could identify. The strongest concordance is in carbon-source genes (spanning 3–8 organisms) and motility genes (3 organisms each). The report reads these as conserved but unannotated carbohydrate-metabolism and chemotaxis components. In its hypothesis assessment it states that motility-related dark genes show the strongest concordance, consistent with incompletely annotated chemotaxis machinery. The report supports H1c (cross-organism concordance) for the 65 testable groups. [src: functional_dark_matter]

### Top ortholog groups

Each group below has a concordance of 1.00. [src: functional_dark_matter]

| Group | Condition class | Organisms | Domain | Where found / notes |
|---|---|---|---|---|
| OG11386 | carbon source | 8 | DUF5064 | P. putida, P. syringae, P. stutzeri RCH2 [src: functional_dark_matter] |
| OG15006 | carbon source | 7 | none listed | Ralstonia spp. [src: functional_dark_matter] |
| OG05812 | stress | 8 | Peptidase_M50 | MR-1, SB2B; module-predicted TIGR01730 [src: functional_dark_matter] |
| OG05815 | stress | 8 | ParE_toxin | S. meliloti [src: functional_dark_matter] |
| OG14628 | carbon source | 5 | none listed | Ralstonia spp. [src: functional_dark_matter] |
| OG12530 | carbon source | 4 | DUF2844 | B. thailandensis, Burkholderia sp. 376 [src: functional_dark_matter] |
| OG03384 | stress | 6 | Metallophos | module-predicted glutathione S-transferase [src: functional_dark_matter] |
| OG10428 | motility | 3 | ThiS | S. meliloti; max \|fit\| = 2.2 [src: functional_dark_matter] |
| OG10455 | motility | 3 | MS_channel | S. meliloti; mechanosensitive channel domains [src: functional_dark_matter] |

The report says the Peptidase_M50 domain (site-2 protease family) in stress-concordant OG05812 hints at a conserved regulatory protease under stress. [src: functional_dark_matter]

### Null control: dark versus annotated genes

In a Mann-Whitney comparison of 65 dark and 490 annotated ortholog groups, dark genes reached concordance levels indistinguishable from annotated genes (p=0.17). The NB06 matched comparison, restricted to genes with orthologs in 3+ organisms, also found no significant difference: Mann-Whitney p=0.17 and KS p=1.0. Both groups have a median of 1.0, and the means are 0.976 for dark and 0.985 for annotated genes. The report reads this null as support for H1, that dark genes behave like real functional genes and not noise. [src: functional_dark_matter]

### Caveats

Only the 65 groups present in 3+ FB organisms were testable, so H1c is supported only for them. The dark-versus-annotated comparison is a null result: it found no significant difference, which is not a demonstration that the groups are equal. [src: functional_dark_matter]

## Within-species biogeographic enrichment of dark gene carriers

Within species, the report compared genomes that carry a dark gene cluster with genomes that lack it. It asked whether carriers come from environments that match the gene's lab phenotype. Ten clusters show significant environmental enrichment, but only one shows AlphaEarth embedding divergence. The report notes that sparse environmental metadata limits the power of these tests. [src: functional_dark_matter]

Biogeographic analysis was used to test whether lab phenotypes are ecologically relevant, that is, whether genomes carrying stress-responsive dark genes come from stressful environments. [src: functional_dark_matter] For the concept-level discussion, see [[concepts/concordance-between-laboratory-fitness-phenotypes-and-field-environments-of-gene-carriers]].

### Scope and overall result

Carrier versus non-carrier comparisons could test 151 accessory dark gene clusters across 31 species. Of these, 10 showed significant environmental category enrichment (FDR, false discovery rate, < 0.05) and 1 showed significant AlphaEarth embedding divergence. The report's methods overview gives the denominators as 10/137 clusters for environmental enrichment and 1/67 for embedding divergence. Those tests control for phylogeny. [src: functional_dark_matter] The report gives 151 clusters in one place and 137 in another. I do not reconcile them here.

The report counts this as support for hypothesis H1d (biogeographic pattern). The strongest within-species signals are in Pseudomonas and P. syringae. [src: functional_dark_matter]

### The ten enriched clusters

"Universal" is the breadth label where the report gives one.

| Organism | Gene | Phenotype | \|fit\| | Carrier environment | Odds ratio | FDR | Notes |
|---|---|---|---|---|---|---|---|
| P. putida | PP_0025 | stress | 4.8 | human_clinical | 27.5 | 7e-6 | module prediction PF13193 [src: functional_dark_matter] |
| P. putida | PP_3434 | nitrogen | 3.1 | human_clinical | 28.6 | 7e-6 | [src: functional_dark_matter] |
| P. putida | PP_0642 | nitrogen | 2.8 | human_clinical | 11.6 | 0.001 | universal [src: functional_dark_matter] |
| P. putida | PP_3105 | stress | 3.7 | human_assoc | inf | 0.004 | [src: functional_dark_matter] |
| B. thetaiotaomicron | 354052 | stress | 2.4 | human_assoc | 0.17 | 0.005 | universal [src: functional_dark_matter] |
| P. syringae B728a | Psyr_0167 | in planta | 4.6 | plant_assoc | 11.9 | 0.005 | universal [src: functional_dark_matter] |
| B. thetaiotaomicron | 350920 | stress | 2.2 | human_assoc | 0.37 | 0.031 | universal [src: functional_dark_matter] |
| P. putida N2C3 | AO356_11255 | nitrogen | 3.4 | freshwater | inf | 0.031 | universal; module prediction D-Ala-D-Ala carboxypeptidase [src: functional_dark_matter] |
| K. oxytoca | BWI76_RS15640 | carbon | 2.1 | human_assoc | 0.14 | 0.031 | universal; module prediction Phage tail tape-measure [src: functional_dark_matter] |
| P. syringae B728a | Psyr_2830 | stress | 3.4 | plant_assoc | 10.9 | 0.031 | universal [src: functional_dark_matter] |

### Patterns

The report describes two patterns. P. putida dark genes with stress or nitrogen phenotypes are enriched in clinical isolates (human_clinical or human_associated). The report suggests this points to roles in host-associated niche adaptation, which is an interpretation and not a tested result. P. syringae dark genes with in-planta or stress phenotypes are enriched in plant-associated genomes, consistent with their lab phenotypes. [src: functional_dark_matter]

The project's top-ranked candidate, P. putida N2C3 AO356_11255, shows the clearest lab-field signal. In the report's lab-field concordance results, 80.0% of carrier genomes come from soil, freshwater or wastewater environments, against 8.3% of non-carriers (OR = 44, FDR = 0.093). This matches its nitrogen utilization lab phenotype. [src: functional_dark_matter] The table above gives the within-species enrichment values for this gene (carrier environment freshwater, FDR 0.031). The 0.093 FDR comes from the lab-field concordance analysis. [src: functional_dark_matter]

Some odds ratios are below 1: 0.17 and 0.37 for the two B. thetaiotaomicron loci, and 0.14 for K. oxytoca. [src: functional_dark_matter]

### Caveats

AlphaEarth embeddings cover only 28% of genomes (83K/293K). NCBI isolation-source metadata is inconsistent. Both limit the power of the biogeographic tests. [src: functional_dark_matter]

## Lab-field concordance of dark gene phenotypes

In the report's lab–field analysis, 29 of 47 testable dark gene clusters (61.7%) matched pre-registered predictions linking lab fitness conditions to field environments. The evidence is modest in strength. The binomial test against chance is marginal, the combined test is stronger, and equivalent null controls were not run. [src: functional_dark_matter] See [[concepts/concordance-between-laboratory-fitness-phenotypes-and-field-environments-of-gene-carriers]] for the wider concept.

### Overall concordance rate

Genomes that carry a dark gene were enriched in the environments predicted by the gene's lab fitness phenotype in 29/47 (61.7%) testable clusters. The mapping from Fitness Browser (FB) condition classes to environment categories was pre-registered. The report states that this exceeds chance. It also presents the framework as a new way to connect lab fitness phenotypes to environmental biogeography through pangenome carrier analysis. [src: functional_dark_matter]

Two statistical tests give different strengths of support:
- A one-sided binomial test of 29/47 against p = 0.5 gave p = 0.072. The report calls this marginal, and the Wilson score 95% CI of [0.474, 0.742] includes 0.50. [src: functional_dark_matter]
- Fisher's combined probability across all 47 individual Fisher's exact tests gave p = 0.031. The report says this is stronger aggregate evidence that the concordance is non-random. [src: functional_dark_matter]

By class, concordance was strongest for pH-related genes (100%, n=4) and nitrogen-source genes (78%, n=9). [src: functional_dark_matter]

### Individual clusters reaching FDR < 0.2

Six clusters reached FDR < 0.2. [src: functional_dark_matter] Each row gives |fit|, the expected environments, the share of carriers and of non-carriers in those environments, the odds ratio (OR), and the FDR.

| Organism | Gene | Phenotype | \|fit\| | Expected environments | Carriers | Non-carriers | OR | FDR |
|---|---|---|---|---|---|---|---|---|
| K. oxytoca | BWI76_RS15525 | carbon | 2.3 | soil, freshwater, plant | 14.3% | 2.5% | 6.6 | 0.069 [src: functional_dark_matter] |
| K. oxytoca | BWI76_RS15535 | carbon | 2.2 | soil, freshwater, plant | 14.3% | 2.5% | 6.6 | 0.069 [src: functional_dark_matter] |
| P. putida N2C3 | AO356_12450 | carbon | 2.1 | soil, freshwater, plant | 62.5% | 0% | inf | 0.093 [src: functional_dark_matter] |
| P. putida N2C3 | AO356_11255 | nitrogen | 3.4 | soil, freshwater, wastewater | 80.0% | 8.3% | 44.0 | 0.093 [src: functional_dark_matter] |
| P. putida N2C3 | AO356_25185 | anaerobic | 2.7 | soil, freshwater, animal | 55.6% | 0% | inf | 0.178 [src: functional_dark_matter] |
| P. putida N2C3 | AO356_24150 | nitrogen | 3.0 | soil, freshwater, wastewater | 55.6% | 0% | inf | 0.178 [src: functional_dark_matter] |

AO356_11255 is the project's top candidate and shows the clearest signal. Its strong nitrogen-utilization fitness matches the soil, freshwater and wastewater origin of its carrier genomes. [src: functional_dark_matter] See [[entities/pseudomonas-putida]].

### Condition–environment mappings

The research plan specified 7 condition–environment mappings, including osmotic, temperature and oxidative stress. The implementation used 6 mappings: stress (consolidating metal, osmotic and oxidative), carbon source, nitrogen source, pH, motility and anaerobic. Stress was consolidated because the FB `expGroup` field records broad stress and does not subdivide it. Motility and anaerobic classes were added because they were prominent among dark genes with strong fitness effects. [src: functional_dark_matter]

### Interpretation

The report reads the 61.7% concordance, together with 4/4 confirmed predictions from the NMDC data, as showing that genes important under stress in the lab tend to come from organisms found in stressful environments. It concludes that this validates fitness data as a proxy for ecological function. It also says the NMDC signal is inflated by compositional coupling, and it rests the inference on directional concordance across independent datasets. [src: functional_dark_matter] See [[concepts/compositional-coupling-in-metagenomic-validation-of-carrier-abundance]].

### Limits

Equivalent null controls were not run for the biogeographic and lab–field concordance analyses. A full null comparison with annotated accessory genes through the same biogeographic pipeline would further strengthen rejection of the null hypothesis (H0). It requires Spark carrier-genome queries. [src: functional_dark_matter]

## NMDC independent validation of abiotic and trait predictions

The report tested its lab-field concordance result against independent NMDC metagenomes. All 4 testable pre-registered abiotic predictions and all 7 pre-registered trait predictions were confirmed. The report treats the abiotic confirmations as independent, but it says compositional coupling inflates the broader signal. [src: functional_dark_matter] The pre-registered directional tests are the strongest evidence here. See [[concepts/compositional-coupling-in-metagenomic-validation-of-carrier-abundance]] and [[concepts/concordance-between-laboratory-fitness-phenotypes-and-field-environments-of-gene-carriers]].

### Taxonomy bridge

The validation used a two-tier taxonomy bridge, gtdb_metadata ncbi_taxid with a taxonomy_dim fallback. It mapped 5 of 6 dark-gene carrier genera to 47 NMDC taxon columns across 6,365 metagenomic samples. The mapping works at genus level and may miss species-specific dark-gene signals. [src: functional_dark_matter]

### Abiotic predictions

All 4 testable pre-registered predictions were confirmed. The report calls these independent because the NMDC samples are entirely separate from the pangenome-based carrier analysis. [src: functional_dark_matter] Each correlation was in the expected direction:

| Carrier class | NMDC variable | Spearman rho | n | FDR |
|---|---|---|---|---|
| nitrogen source | total nitrogen content | +0.109 | 1,231 | 2.3e-4 [src: functional_dark_matter] |
| nitrogen source | ammonium nitrogen | +0.231 | 1,230 | 8.0e-16 [src: functional_dark_matter] |
| pH | pH | +0.157 | 4,366 | 7.4e-25 [src: functional_dark_matter] |
| anaerobic | dissolved oxygen | -0.298 | 272 | 1.5e-6 [src: functional_dark_matter] |

Beyond these, 76 of 105 total Spearman tests reached FDR < 0.05 (72.4%). The report attributes this high rate likely to confounding. The carrier genera (Pseudomonas, Klebsiella, Bacteroides) are abundant and ubiquitous, so they correlate broadly with abiotic variables whatever the condition class. It calls the 4/4 pre-registered rate the more meaningful metric, because it tests specific directional hypotheses. A further limit is that only 5 of 6 carrier genera matched, and common genera dominate both datasets. [src: functional_dark_matter]

### Trait-condition predictions

Using the same genus bridge, the report correlated carrier-genus abundance with community functional trait scores from NMDC trait_features (76 functional_group columns across 6,365 samples). All 7 pre-registered predictions were confirmed at FDR < 10⁻²¹. [src: functional_dark_matter] The quotes name six of the correlations (the list is partial):

- Nitrogen-source carriers correlated with nitrogen_fixation (ρ=0.60) [src: functional_dark_matter] and nitrate_denitrification (ρ=0.52). [src: functional_dark_matter]
- Carbon-source carriers correlated with aerobic_chemoheterotrophy (ρ=0.73) [src: functional_dark_matter] and fermentation (ρ=0.59). [src: functional_dark_matter]
- Anaerobic carriers correlated with fermentation (ρ=0.59) [src: functional_dark_matter] and iron_respiration (ρ=0.45). [src: functional_dark_matter]

An additional 441/449 exploratory tests reached FDR < 0.05. The report says these correlations likely reflect compositional coupling, not independent gene-phenotype validation. Genera abundant in a sample contribute to both carrier abundance and community trait scores. They show ecological co-occurrence, not causal gene-phenotype links. [src: functional_dark_matter]

### Null approximations

The report's NB10 analysis gives partial null approximations:
- A sign test on 7/7 correct trait directions gives p = 0.0078, supporting non-random directional hypotheses. [src: functional_dark_matter]
- A sign test on 4/4 abiotic directions gives p = 0.0625. [src: functional_dark_matter]
- Fisher's combined probability across all 11 pre-registered tests gives p ≈ 0. [src: functional_dark_matter]
- An inflation factor of ~20× for the exploratory tests (441/449 significant vs. 22.5 expected) quantifies the compositional coupling. [src: functional_dark_matter]

### Overall reading

The report says the NMDC correlations provide community-level corroboration across 6,365 metagenomic samples. It says they independently validate the lab-field concordance, with 4/4 pre-registered predictions confirmed. It also states that, although compositional coupling inflates the signal, the directional concordance across independent datasets supports the inference that lab fitness phenotypes reflect real ecological function. [src: functional_dark_matter]

### Caveats and open work

- The 4/4 abiotic sign test (p = 0.0625) is not below 0.05. [src: functional_dark_matter]
- A full NMDC permutation test that shuffles sample labels remains future work. It needs Spark access to raw per-sample matrices. [src: functional_dark_matter]
- The report did not use NMDC proteomics (346K observations) or metabolomics (3.1M observations). [src: functional_dark_matter] It proposes correlating carrier abundance with metabolite or protein profiles, which could give more direct functional evidence than abiotic correlations alone. [src: functional_dark_matter]
- Genus-level mapping may miss species-specific signals. [src: functional_dark_matter]

## Top 100 prioritized fitness-active dark gene candidates

The report scored 17,344 dark genes on 6 evidence axes (fitness importance, cross-organism conservation, functional inference quality, pangenome distribution, biogeographic signal and experimental tractability) and ranked them. Its "high confidence" label reflects evidence convergence, not experimental proof. [src: functional_dark_matter]

### Scoring and composition of the top 100

The composite score used 6 weighted dimensions, each scored 0–1. The top 100 candidates have scores of 0.624–0.715 and come from 22 organisms. Shewanella MR-1 contributes 25 candidates, Pseudomonas putida N2C3 contributes 18 and Marinobacter contributes 9. [src: functional_dark_matter]

Of the top 100, 82 have high-confidence functional hypotheses supported by 3+ evidence types. Also, 85 have module-based function predictions and 97 have domain annotations. The report says 82% have testable functional hypotheses with specific experimental protocols. [src: functional_dark_matter]

The report cross-checked the top 100 against Paramvir Dehal's prior module-based predictions. Existing predictions covered 85 of the 100, and all agreed with the report's independent inference, which the report calls strong orthogonal validation. The report says that convergence of fitness phenotype, conservation, co-regulation, domain structure, gene neighborhood and cross-organism concordance picks out dark genes that are both important and interpretable. [src: functional_dark_matter]

### The top 20

| Rank | Organism | Gene | \|fit\| (condition) | Module prediction | Domains | Status | Score |
|---|---|---|---|---|---|---|---|
| 1 | P. putida N2C3 | AO356_11255 | 3.4 (nitrogen) | D-Ala-D-Ala carboxypeptidase | EamA | accessory | 0.715 [src: functional_dark_matter] |
| 2 | Shewanella MR-1 | 202463 | 6.4 (stress) | PF01145 | YGGT | core | 0.698 [src: functional_dark_matter] |
| 3 | Shewanella MR-1 | 199738 | 5.5 (nitrogen) | K03306 | Gcw_chp, TIGR02001 | core | 0.698 [src: functional_dark_matter] |
| 4 | Shewanella MR-1 | 203545 | 4.0 (nitrogen) | K03306 | DUF4124 | core | 0.694 [src: functional_dark_matter] |
| 5 | Shewanella MR-1 | 202450 | 3.9 (nitrogen) | K03306 | Gly_transporter | core | 0.693 [src: functional_dark_matter] |
| 6 | P. putida N2C3 | AO356_18320 | 3.8 (motility) | PF00460 | MotY_N, OmpA | core | 0.689 [src: functional_dark_matter] |
| 7 | P. fluorescens N1B4 | Pf1N1B4_3696 | 3.7 (pH) | PF00361 | DUF3108 | core | 0.687 [src: functional_dark_matter] |
| 8 | Shewanella MR-1 | 201124 | 5.0 (nitrogen) | PF01144 | HgmA_N, HgmA_C | core | 0.685 [src: functional_dark_matter] |
| 9 | P. putida N2C3 | AO356_15270 | 5.6 (carbon) | PF02589 | LrgB | core | 0.685 [src: functional_dark_matter] |
| 10 | Shewanella MR-1 | 203247 | 4.6 (stress) | PF01145 | GBBH-like_N | core | 0.685 [src: functional_dark_matter] |
| 11 | Shewanella MR-1 | 203720 | 4.5 (nitrogen) | none | Ser_hydrolase | core | 0.680 [src: functional_dark_matter] |
| 12 | Marinobacter | GFF2506 | 3.4 (stress) | ArnT/PqaB | AsmA_2, DUF3971 | core | 0.678 [src: functional_dark_matter] |
| 13 | Shewanella MR-1 | 203026 | 3.5 (carbon) | none | AFG1_ATPase | core | 0.677 [src: functional_dark_matter] |
| 14 | Marinobacter | GFF1827 | 3.7 (stress) | PF01145 | Bax1-I | core | 0.676 [src: functional_dark_matter] |
| 15 | Shewanella MR-1 | 201809 | 4.4 (stress) | none | PG_binding_3, Glyco_hydro_108 | core | 0.674 [src: functional_dark_matter] |
| 16 | Shewanella MR-1 | 201731 | 4.0 (motility) | TIGR00254 | ZapC | core | 0.674 [src: functional_dark_matter] |
| 17 | Marinobacter | GFF1367 | 5.7 (stress) | PF00270 | IMS | core | 0.672 [src: functional_dark_matter] |
| 18 | Shewanella MR-1 | 202474 | 7.1 (carbon) | PF00460 | YggL_50S_bp | core | 0.672 [src: functional_dark_matter] |
| 19 | P. putida N2C3 | AO356_17245 | 3.6 (stress) | K00763 | Biotin_lipoyl, HlyD | core | 0.671 [src: functional_dark_matter] |
| 20 | P. putida N2C3 | AO356_08210 | 4.0 (stress) | K03808 | DUF3426, zinc_ribbon | core | 0.670 [src: functional_dark_matter] |

### Patterns among the leaders

Three patterns stand out in the top 10. [src: functional_dark_matter]

- MR-1 genes 199738, 203545 and 202450 all carry K03306 module predictions with different domain architectures. The report reads them as paralogous members of a conserved nitrogen-responsive system. [src: functional_dark_matter]
- MR-1 genes 202463 and 203247 both predict PF01145 under stress. The report reads this as a stress-responsive membrane protein family (YGGT/GBBH-like). [src: functional_dark_matter]
- AO356_11255 is the only accessory gene in the top 10. It has the strongest biogeographic signal, with lab-field OR = 44 (odds ratio) and an NMDC nitrogen correlation. [src: functional_dark_matter]

The report's candidate table adds a hypothesis for each leader:

- AO356_11255 is hypothesized to be a D-alanyl-D-alanine carboxypeptidase (EC 3.4.16.4), supported by a module prediction, the EamA domain and the biogeographic signal. [src: functional_dark_matter]
- Gene 202463 is hypothesized to be a stress-responsive membrane protein. Its |fit| is 6.4 under stress, and it has a YGGT domain and a co-regulated module. [src: functional_dark_matter]
- Gene 199738 is hypothesized to belong to the K03306 family (nitrogen metabolism). Comparing its mutants with those of paralogs 203545 and 202450 would test functional redundancy. [src: functional_dark_matter]
- Gene 203545 shares a module with 199738 but has a different domain, which suggests subfunctionalization. [src: functional_dark_matter]
- Gene 202450 is the third K03306 paralog, and its glycine transporter domain suggests a nitrogen/amino acid link. [src: functional_dark_matter]

### Caveats

MR-1's 25 of 100 top candidates reflect its deep condition coverage (121 conditions), which the report treats as a consequence of coverage rather than inherent biology. More generally, not all 48 Fitness Browser organisms were tested under the same conditions. Organisms with more conditions produce more specific phenotypes, so the scoring is biased toward them. The "high confidence" label reflects evidence convergence, not experimental proof. [src: functional_dark_matter]

## Hypothesis tests and robustness of dark gene rankings to scoring weights

The report tested its main hypotheses about dark genes and checked how far its gene rankings depend on arbitrary scoring weights. It judges H1 partially supported and H0 partially rejected, because dark genes with strong fitness effects show non-random patterns across several evidence dimensions. [src: functional_dark_matter] One sub-hypothesis (H1b) was rejected. Rankings are stable in overall order but less stable in their specific top lists, so only some candidates are robust.

### H1a: functional coherence

The report calls H1a supported. 6,142 dark genes co-regulate with annotated genes in ICA modules. The report also states that 85/100 top candidates have module-based function predictions. It identifies the guilt-by-association approach from the `fitness_modules` project as its single strongest inference layer. [src: functional_dark_matter] See [[concepts/function-prediction-for-uncharacterized-genes-by-guilt-by-association-and-ortholog-transfer]].

### H1b: stress genes and accessory status

H1b predicted that stress-condition dark genes would be more accessory than carbon/nitrogen genes. Fisher's exact test (n=7,491 dark genes) rejected this. The effect ran the opposite way: 23.0% of stress genes were accessory, against 25.5% of carbon/nitrogen genes (OR=1.15, p=0.013). The report reads this as showing that condition specificity and pangenome conservation are related in a more complex way than a simple stress=accessory, metabolism=core model. [src: functional_dark_matter] See [[concepts/phylogenetic-breadth-and-pangenome-conservation-of-dark-genes]].

### Robustness to scoring weights

Overall rankings are robust to weights, but specific top lists are only moderately so. Rank correlations stayed high (ρ > 0.93) across 6 alternative weight configurations. The report's limitations section gives the same result for the NB05 and NB07 sensitivity analyses. Both prioritization frameworks use arbitrary expert-assigned weights. Top-50 lists are moderately sensitive, with 64% retention under conservation-dominant weighting. The report advises treating rankings as approximate and focusing on genes that stay in the top tier across weight schemes. [src: functional_dark_matter]

| Analysis | Configuration | Original top-50 retained |
|---|---|---|
| NB05 (fitness-active) | conservation-dominant | 32/50 (64%) [src: functional_dark_matter] |
| NB05 (fitness-active) | drop tractability | 32/50 (64%) [src: functional_dark_matter] |
| NB07 (essential) | drop tractability | 18/50 (36%) [src: functional_dark_matter] |
| NB07 (essential) | drop neighbor context | 24/50 (48%) [src: functional_dark_matter] |

The reported retention rates are for NB05 (fitness-active) and NB07 (essential), respectively. [src: functional_dark_matter] See [[concepts/essential-genes-as-a-blind-spot-of-transposon-fitness-screens]].

### Always-top candidates

Some genes stay at the top whatever the weights. Across all 6 fitness-active weight configurations in NB10, 18 genes remain in the top 50 and 35 remain in the top 100. For essential genes, 6 are always in the top 50 and 19 always in the top 100. The report calls these "always-top" candidates the most defensible targets for experimental follow-up. [src: functional_dark_matter]

## Essential dark genes and CRISPRi-oriented prioritization

The report found that essential dark genes, those with no viable transposon mutants, make up 55% of the experimentally actionable dark matter but score poorly in its fitness-centric framework. It therefore ranked them separately using evidence that does not depend on fitness data. It proposed CRISPRi knockdown as an experimental path that transposon mutagenesis cannot provide. The rankings and functional hypotheses are leads from genomic proximity, not validated assignments. [src: functional_dark_matter] See also [[concepts/essential-genes-as-a-blind-spot-of-transposon-fitness-screens]].

### Why essential dark genes need their own ranking

Of the 17,344 scored dark genes, 9,557 (55%) are essential. They are invisible to standard RB-TnSeq, because no viable mutants exist and they have zero rows in genefitness. The report calls them the majority (55%) of phenotype-bearing dark genes and says fitness-based scoring systematically misses them. [src: functional_dark_matter]

None of them appear in the NB05 top 100. With no fitness rows, fitness importance sits at the essentiality bonus floor. The experimental tractability dimension also penalizes them as non-knockable. The report therefore scored them separately, so that they are not penalized for fitness data they structurally cannot have. This separate scoring is NB07. [src: functional_dark_matter]

### The five-dimension scoring

NB07 ranked all 9,557 essential dark genes on five dimensions that do not need fitness magnitudes. The weights are gene neighbor context (0.25), cross-organism conservation (0.20), phylogenetic breadth (0.20), domain annotations (0.15) and CRISPRi tractability (0.20). [src: functional_dark_matter]

The top 50 candidates score 0.740–0.875 and span 15 organisms. These scores exceed the fitness-active top 100 scores of 0.624–0.715. The report attributes this to stronger conservation and neighborhood signals. [src: functional_dark_matter]

### Gene neighborhood evidence and its limits

Of 57,011 dark genes, 30,190 (52.9%) share a predicted operon with an annotated gene, using the same strand and a gap under 300 bp. This supports guilt-by-association hypotheses. [src: functional_dark_matter] See [[concepts/function-prediction-for-uncharacterized-genes-by-guilt-by-association-and-ortholog-transfer]].

In the same set, 97.2% have an annotated gene within a 5-gene window. The report notes this rate is expected for any gene given the 75% genome-wide annotation rate, with P(≥1 annotated in 10 neighbors) > 99% by chance. [src: functional_dark_matter]

The report calls the mean annotated neighbor fraction of 63.6% more informative. It is below the 75% baseline, which the report reads as dark genes co-localizing with other dark genes, consistent with unannotated operonic clusters. [src: functional_dark_matter]

Proximity gives leads for experimental testing, not validated assignments. Published operon predictors (DOOR, ProOpDB) use signals beyond strand and gap distance. [src: functional_dark_matter]

### Top candidates

All top-50 candidates have high-confidence functional hypotheses derived from operon context. The report attributes their high scores to converging evidence. They have detectable domains and belong to widely conserved ortholog groups. They sit in conserved neighborhoods with annotated partners. They are in organisms amenable to CRISPRi. [src: functional_dark_matter]

The top ten in the NB07 table:

| Rank | Organism | Locus | Score | Domains | Operon context |
|---|---|---|---|---|---|
| 1 | E. coli Keio | 14796 | 0.875 | YbeY, TIGR00043 | ion transport + NTP hydrolase [src: functional_dark_matter] |
| 2 | Shewanella MR-1 | 200382 | 0.874 | RimP_N, DUF150_C | tRNA-Met + NusA [src: functional_dark_matter] |
| 3 | K. oxytoca | BWI76_RS08540 | 0.865 | OmpA, TIGR02802 | TolB + CpoB (cell division) [src: functional_dark_matter] |
| 4 | P. putida N2C3 | AO356_29395 | 0.838 | Peptidase_M20 | ABC transporter + peptidase [src: functional_dark_matter] |
| 5 | Shewanella MR-1 | 201473 | 0.835 | EarP, TIGR03837 | EF-P + flavodoxin [src: functional_dark_matter] |
| 6 | E. coli Keio | 14768 | 0.833 | DUF493 | lipoate biosynthesis + PBP5 [src: functional_dark_matter] |
| 7 | Shewanella MR-1 | 200359 | 0.833 | YbeY, TIGR00043 | CorC + PhoH [src: functional_dark_matter] |
| 8 | P. putida | PP_1910 | 0.828 | YceD | 50S ribosomal L32 + PlsX [src: functional_dark_matter] |
| 9 | P. putida | PP_5002 | 0.828 | GBBH-like_N | HslVU protease + PhaC1 [src: functional_dark_matter] |
| 10 | E. coli Keio | 11474 | 0.825 | DUF4109 | tRNA-Met + translation [src: functional_dark_matter] |

Each of these was assigned high hypothesis confidence in the table. [src: functional_dark_matter] A second table in the report gives the same top three with predicted roles:

- **E. coli K-12 gene 14796:** conserved in 5+ phyla, in a synteny-confirmed operon, and predicted to mediate ion transport. [src: functional_dark_matter]
- **S. oneidensis MR-1 gene 200382:** predicted to be a ribosome assembly factor in a conserved neighborhood. [src: functional_dark_matter] See [[entities/shewanella-oneidensis-mr-1]].
- **K. oxytoca gene BWI76_RS08540:** predicted to act in cell division and conserved across Enterobacteriaceae. [src: functional_dark_matter]

The report names these three as its highest-priority CRISPRi targets. [src: functional_dark_matter]

### CRISPRi designs

The report proposes CRISPRi knockdown for essential dark genes that lack viable knockouts, using neighborhood context, cross-species conservation and domain structure. [src: functional_dark_matter] See [[entities/crispr-interference-knockdown]].

Each top candidate carries a design with target organism, sgRNA target, growth condition, expected phenotype and validation strategy. For the #1 candidate, Keio:14796, the report predicts ion transport from its operon with an annotated ion transport gene. It proposes CRISPRi knockdown in E. coli Keio on varied carbon and nitrogen sources, monitoring OD600 for growth defects. [src: functional_dark_matter]

The covering set assigns 8,900 essential genes to specific organisms for CRISPRi-based approaches. [src: functional_dark_matter] See [[entities/greedy-weighted-set-cover-organism-selection]].

## Gene neighborhood synteny and co-fitness validation of operon predictions

Operon predictions in this report began as a single-genome positional heuristic. The report added two independent checks: cross-species synteny and co-fitness. Together they give 998 "double-validated" pairs. The synteny analysis uses only Fitness Browser (FB) organisms (48 genomes), and the report treats its conservation scores as lower bounds. [src: functional_dark_matter]

### Why validation was added

The earlier operon predictions (NB07) used a single-genome positional heuristic: a 5-gene window, same strand, and a gap of at most 300 bp. The next step (NB08) added two layers. Cross-species synteny asks whether the dark-gene/annotated-gene neighborhood is conserved across organisms. Co-fitness validation asks whether predicted operon partners have correlated fitness profiles across conditions. The report states that a pair seen together in 10 species is unlikely to be an accident. [src: functional_dark_matter] See [[concepts/function-prediction-for-uncharacterized-genes-by-guilt-by-association-and-ortholog-transfer]] for the wider inference framework.

### Synteny results

Most testable pairs have conserved neighborhoods, and conservation is nearly always intact when both orthologs are present. The test covered 21,011 dark gene–operon partner pairs. These are pairs with ortholog groups assigned to both genes, across up to 47 FB organisms. Of these, 17,058 pairs show conserved neighborhoods in at least one other organism. Of these, 10,150 pairs are conserved in ≥3 organisms, which the report calls STRING-like evidence of functional linkage. The median conservation score is 0.95. The report reads this to mean that when orthologs of a dark gene and its operon partner co-occur in another genome, they almost always remain neighbors. [src: functional_dark_matter]

### Co-fitness results

The co-fitness test used 32,075 non-essential operon pairs and the FB cofit table (top-20 partners, 13.6M rows). [src: functional_dark_matter] Scoring is tiered:

| Evidence | Score |
|---|---|
| Mutual top-5 cofit | 1.0 [src: functional_dark_matter] |
| One-directional top-5 | 0.75 [src: functional_dark_matter] |
| Mutual top-20 with cofit > 0.5 | 0.50 [src: functional_dark_matter] |
| One-directional top-20 | 0.25 [src: functional_dark_matter] |

In total, 2,899 pairs show co-fitness evidence at rank ≤ 20. Of these, 1,129 are mutual top-5 cofit pairs, which the report calls the strongest possible co-expression signal from the FB. The report states that co-fitness-confirmed operons give the strongest functional inference for essential genes that lack direct fitness data. This sits awkwardly with a limit the report states: co-fitness is unavailable for essential genes, because with no viable mutants there are no fitness profiles. [src: functional_dark_matter] See [[concepts/essential-genes-as-a-blind-spot-of-transposon-fitness-screens]].

### Combined evidence and re-ranking

The report identifies 998 pairs as "double-validated", with both conserved synteny (>30%) and strong co-fitness (score ≥ 0.5). It calls these its highest-confidence functional predictions. It describes genes with conserved neighborhoods and correlated partner fitness as having the strongest guilt-by-association evidence. [src: functional_dark_matter]

Adding this evidence improved scores for 10,757 fitness-active dark genes and 4,028 essential dark genes. Some candidates rose significantly in rank. The report states that re-scoring all 17,344 phenotype-bearing dark genes, which include 9,557 essential genes, produced 300 improved candidates (200 fitness-active and 100 essential) with evidence-weighted experimental recommendations. [src: functional_dark_matter]

The evidence-weighted roadmap ranks [[entities/shewanella-oneidensis-mr-1|MR-1]] first, with 61 candidates (47 fitness-active and 14 essential), 83 synteny-validated pairs and 31 cofit-validated pairs. *P. putida* N2C3 follows with 35 candidates. *P. putida* follows with 24 candidates. Four experiments now achieve 45% coverage of the top 300 candidates. [src: functional_dark_matter]

### Limits

The synteny analysis uses a 5-gene window and FB organisms only (48 genomes). The report contrasts this with STRING v12 and EFI-GNT, which analyze thousands of genomes and use more sophisticated scoring, including gene fusion and shared phylogenetic profiles. STRING v12 combines genomic neighborhood, gene fusion, phylogenetic co-occurrence, co-expression and text mining across >14,000 organisms. EFI-GNT provides interactive genome neighborhood diagrams across all sequenced genomes with SSN-guided filtering. DOOR v2.0 uses intergenic distance, neighborhood conservation, phylogenetic distance and experimentally validated training sets across thousands of genomes. [src: functional_dark_matter]

NB08 therefore still falls short of industry-standard tools. The report says its analysis lacks gene-fusion detection, regulatory-element analysis and broad taxonomic sampling that would improve prediction accuracy. It says its conservation scores should be treated as lower bounds, because true conservation rates are likely higher with broader taxonomic sampling. [src: functional_dark_matter]

## Darkness spectrum tiers and Bakta reannotation of dark genes

The report classifies all 57,011 dark genes into five darkness tiers and cross-references them against Bakta annotations of pangenome cluster representatives. Most dark genes carry some evidence, and Bakta gives product descriptions to most of the dark genes that have pangenome links. These are counts from a census and a database cross-reference. See [[concepts/census-and-evidence-depth-classification-of-functionally-dark-genes]] and [[entities/bakta]]. [src: functional_dark_matter]

### Darkness spectrum tiers

The tiers come from 6 binary evidence flags: domain annotation, ortholog group, function prediction, co-fitness partner, fitness/essentiality phenotype, and pangenome context. The spectrum classifies all 57,011 dark genes by evidence depth. Only 7.5% of dark genes are truly unknown, and the report concludes that most need targeted experiments rather than broad screens. It also reports that 92.5% of dark genes have at least some evidence and 39.5% have 3–4 converging evidence lines. [src: functional_dark_matter]

| Tier | Name | Genes | Share | Meaning |
|---|---|---:|---:|---|
| T1 | Void | 4,273 | 7.5% | no evidence of any kind [src: functional_dark_matter] |
| T2 | Twilight | 12,282 | 21.5% | single clue (domain or ortholog only) [src: functional_dark_matter] |
| T3 | Dusk | 16,103 | 28.2% | two converging hints [src: functional_dark_matter] |
| T4 | Penumbra | 22,500 | 39.5% | substantial evidence, testable hypotheses; 3–4 evidence lines [src: functional_dark_matter] |
| T5 | Dawn | 1,853 | 3.3% | 5–6 evidence lines, nearly characterized [src: functional_dark_matter] |

The report proposes this as a resource-allocation framework: T5 Dawn genes need confirmation, T4 Penumbra genes need targeted experiments, and T1 Void genes need broad screens. It claims the framework is absent from prior metagenomic surveys, which typically treat uncharacterized proteins as a single class. [src: functional_dark_matter]

### Bakta reannotation

The report cross-referenced Bakta v1.12.0 (DB v6.0) annotations for 132.5M pangenome cluster representatives against the 57,011-gene catalog. Of 39,532 dark genes with pangenome links, Bakta's PSC/PSCC pipeline reclassifies 33,105 (83.7%) as not hypothetical, assigning product descriptions where the Fitness Browser (FB) had only "hypothetical protein." This represents 58.1% of all dark genes. [src: functional_dark_matter]

All 100 top prioritized candidates gain Bakta product descriptions. [src: functional_dark_matter] Examples:
- Homogentisate 1,2-dioxygenase HmgA (MR-1 rank 8). [src: functional_dark_matter]
- Cell division proteins ZapE/ZapC (MR-1 ranks 13/16). [src: functional_dark_matter]
- N-acetylglucosamine kinase (MR-1 rank 26). [src: functional_dark_matter]
- BolA family iron metabolism protein IbaG (Keio rank 31). [src: functional_dark_matter]

The report interprets these annotations as independent validation of the experimental prioritization, which is an interpretation and not a measurement. Its explanation is that the dark genes with the strongest fitness effects tend to be annotated in UniProt but absent from the Fitness Browser's annotation vintage. [src: functional_dark_matter]

Bakta's AMRFinderPlus assigns AMR annotations to 5 dark genes. [src: functional_dark_matter] They are:
- MerF mercury resistance transport in Marinobacter. [src: functional_dark_matter]
- YbtP yersiniabactin transporter in *K. oxytoca*. [src: functional_dark_matter]
- Asr acid resistance protein in *K. oxytoca*. [src: functional_dark_matter]
- HdeD-GI heat resistance membrane protein in *P. stutzeri*. [src: functional_dark_matter]
- An S8 family peptidase in PV4. [src: functional_dark_matter]

Among the 6,427 genes that remain hypothetical in both FB and Bakta, 79.4% gain UniRef50 links, 69.1% gain UniParc/UniRef100 links, and 62.4% gain RefSeq links. The report says these links give cross-reference paths for literature mining even without a product description. [src: functional_dark_matter]

Adding `has_bakta_annotation` as a 7th evidence flag changes the darkness tier of 18,019 genes. The largest shifts are from T4 Penumbra to T5 Dawn, as genes gain their final missing evidence line. The tier counts in the table above use the 6-flag scheme. [src: functional_dark_matter]

### Caveats and proposed next steps

The 83.7% figure covers only the 39,532 dark genes with pangenome links. Across all dark genes the reclassified share is 58.1%. The T1 Void genes lack all evidence. The report says they would particularly benefit from structure-based function prediction, the only remaining computational inference strategy. It proposes AlphaFold2 structure predictions for the top 100 candidates and especially the 1,853 T5 Dawn genes, which could confirm functional hypotheses and distinguish DUF families. It also proposes publishing the census (`dark_gene_census_full.tsv`) and the experimental action plan as a community resource, so that other labs can target organisms, tiers, or condition classes that match their expertise. [src: functional_dark_matter]

## Pangenome-scale conservation, phylogenetic breadth and hypothesis classes

It prioritizes widespread families because they are conserved yet unannotated, and it ranks ortholog groups by a conservation × ignorance score. Its early eggNOG-based breadth classification could not separate candidates. A later analysis over the full 27,690-species GTDB r214 pangenome showed that over half of dark-gene ortholog groups (OG) are conserved across the kingdom. The evidence is computational. It comes from a Spark query that matches eggNOG_OGs annotations across 93.5M gene clusters to dark gene root OGs. [src: functional_dark_matter] See also [[concepts/phylogenetic-breadth-and-pangenome-conservation-of-dark-genes]].

### Early breadth analysis (Fitness Browser scale)

The early analysis mapped 30,756 dark gene clusters using conservation coverage limited to the Fitness Browser organisms. It did not cover the full 27,690-species pangenome, which the later NB11 query addressed. [src: functional_dark_matter] Some clusters are clade-restricted to a single phylum, and others are widespread across 3+ phyla. The report treats widespread families as the highest-priority unknowns, since they are conserved yet unannotated. [src: functional_dark_matter]

This classification turned out to be coarse. 99.9% of dark gene clusters (30,721 of 30,756) map to "universal" breadth, meaning root-level eggNOG OGs present across domains of life, so it does not discriminate among candidates. The species-count metric counts pangenome species sharing the same root OG. It ranged from 1 to 33 species per OG (median=1, mean=2.2). The report first said this gave finer resolution than the universal/clade-restricted split. [src: functional_dark_matter]

A supplementary scoring replaced binary breadth with the continuous metric min(n_species / 20, 1.0) × 0.5. Rankings stayed highly correlated with the original (Spearman ρ = 0.982). The top lists differed meaningfully: top-50 overlap was 62% and top-100 overlap was 58%. [src: functional_dark_matter]

### Pangenome-scale conservation (NB11/NB11b)

The report states that the coarse eggNOG breadth classification and the sparse, Proteobacteria-heavy 48-organism Fitness Browser (FB) sampling (37/48 Proteobacteria) fail to distinguish conservation among dark genes. The earlier evidence-weighted approach (NB09) limited conservation assessment to the 48 FB organisms. NB11 therefore queried the full 27,690-species GTDB r214 pangenome. NB11b used a Spark query to explode eggNOG_OGs annotations across 93.5M gene clusters. It matched the entries against 11,774 dark gene root OGs. [src: functional_dark_matter]

OG_id propagation recovered an additional 5,206 dark genes (9.1%). It transfers root_og assignments within the same 48-organism ortholog group. Together the two steps raised pangenome conservation coverage from 32,791 (57.5%) to 37,997 (66.6%) dark genes. [src: functional_dark_matter]

The report replaced the earlier 1-to-33 species range with a full-pangenome range of 1 to 27,482 species (median 135, mean 2,128). Phylum counts ranged from 1 to 142. The earlier species-count result is superseded. [src: functional_dark_matter]

The 11,774 root OGs fall into 8 taxonomic tiers, based on the narrowest rank containing all member species. [src: functional_dark_matter] Shares of OGs by tier:

- kingdom 55.9% [src: functional_dark_matter]
- class 11.0% [src: functional_dark_matter]
- family 10.5% [src: functional_dark_matter]
- genus 6.9% [src: functional_dark_matter]
- mobile 6.5% [src: functional_dark_matter]
- phylum 4.8% [src: functional_dark_matter]
- order 3.9% [src: functional_dark_matter]
- species 0.5% [src: functional_dark_matter]

Mobile elements are detected by phylogenetic patchiness, meaning presence in distant phyla but few species per phylum. At the gene level, across 57,011 dark genes including 19,014 FB-only fallback assignments, the tiers differ: kingdom 51.4%, species 29.8%, genus 6.2%, class 4.0%, family 3.5%, mobile 1.9%, phylum 1.9%, order 1.3%. [src: functional_dark_matter]

The report concludes that over half of dark-gene OGs are pan-bacterial, spanning multiple phyla and thousands of species. It reads this as a fundamental limitation in understanding conserved biology, not a minor annotation gap. It also interprets broad conservation as likely fundamental and clade-restricted genes as likely niche-specific. This is an interpretation, not a measured result. [src: functional_dark_matter]

### Hypothesis classes and prioritization

Each dark gene OG is classified into one of three hypothesis status tiers. At the gene level, each dark gene is classified independently. [src: functional_dark_matter]

- **Strong testable hypothesis (6.0%):** a module prediction with an EC number, high cross-organism concordance, a high-confidence GapMind match, or a named domain plus strong fitness. [src: functional_dark_matter]
- **Weak lead (52.5%):** a DUF-only domain, a bare module prediction, medium/low GapMind, strong fitness without annotation, or a named domain without fitness. [src: functional_dark_matter]
- **True knowledge gap (41.5%):** zero functional evidence of any kind. [src: functional_dark_matter]

The importance score, conservation × ignorance, is (tier-adjusted conservation + log₂-scaled species fraction) × an ignorance multiplier. It ranks all 11,774 dark-gene OGs. Kingdom-level true knowledge gaps score highest and species-specific strong hypotheses score lowest. [src: functional_dark_matter]

COG0468 and COG0443 are among the top-ranked OGs and are true knowledge gaps. COG0172 is a weak lead. [src: functional_dark_matter] The Route B ranking gives:

- Rank 1: COG0468, 27,427 species, 142 phyla, kingdom tier, true knowledge gap, importance 23.9. [src: functional_dark_matter]
- Rank 2: COG0443, 27,279 species, 142 phyla, kingdom tier, true knowledge gap, importance 23.9. [src: functional_dark_matter]
- Rank 3: COG0491, 27,393 species, 142 phyla, kingdom tier, true knowledge gap with zero evidence across all inference layers, importance 23.9. [src: functional_dark_matter]

The report suggests these top Route B gaps are invisible to Route A. It reasons that they may be essential under all conditions and so produce no differential fitness signal. This is a suggestion, not a tested result. [src: functional_dark_matter]

## Organism selection by evidence-weighted and conservation-weighted covering sets

The report builds two greedy weighted set-cover selections of organisms for follow-up of dark genes. Route A weights experimental evidence and Route B weights pangenome conservation. In the original analyses, which use only the Fitness Browser organisms, each selects 42 organisms from 28 genera. They share 39 organisms but order them differently, so the choice of first experiments depends on the route. The figures come from the report's own optimization runs, and the report presents them as complementary, not as competing answers. [src: functional_dark_matter]

### Route A: evidence-weighted covering set

Route A scores each dark gene on 6 dimensions, using data from the 48 Fitness Browser organisms. The weights are fitness importance 0.25, conservation 0.20, inference 0.20, pangenome 0.15, biogeographic 0.10 and tractability 0.10. A greedy weighted set-cover algorithm optimizes composite priority score × tractability × phylogenetic diversity. It selects 42 organisms from 28 genera that cover 95% of total priority value across the 16,488 scored dark genes. MR-1 ranks first and contributes 587 genes. Thirty-two organisms suffice for 80% coverage. Each gene is assigned to exactly one organism for follow-up. The report recommends this route for targeted experiments, where convergent evidence gives a testable hypothesis and predicted conditions. [src: functional_dark_matter]

The report gives these reasons for the top five Route A picks:

1. *Shewanella oneidensis* MR-1 has 587 genes and tractability 0.8. It combines 121 historical conditions with 172 T5 Dawn and 257 T4 Penumbra genes. [src: functional_dark_matter] It has 544 dark genes with specific stress, nitrogen or carbon condition recommendations. It holds 25 of the 100 top fitness-active candidates. [src: functional_dark_matter] See [[entities/shewanella-oneidensis-mr-1]].
2. *Pseudomonas fluorescens* N1B4 has 624 genes and tractability 0.7. It adds the most uncovered genes after MR-1, notably carbon/nitrogen source panels (215 genes) and membrane stress (77 genes). [src: functional_dark_matter]
3. *Sinorhizobium meliloti* has 570 genes and tractability 0.6. It covers Alphaproteobacteria, with 316 T4 Penumbra and 90 T5 Dawn genes. [src: functional_dark_matter]
4. *Escherichia coli* K-12 (Keio) has 368 genes and the highest tractability, 0.9. It has 259 immediately testable hypothesis-bearing genes and 205 essential genes suited to CRISPRi knockdown. [src: functional_dark_matter]
5. *Klebsiella oxytoca* has 396 genes and tractability 0.65. It covers Enterobacteriaceae genes absent from *E. coli*, including BWI76_RS08540 (score 0.865), the third-ranked essential candidate. [src: functional_dark_matter]

The report's suggested starting points for Route A are MR-1 stress and nitrogen screens and *E. coli* CRISPRi. [src: functional_dark_matter]

### Route B: conservation-weighted covering set

Route B queries the full 27,690-species GTDB r214 pangenome. It measures the taxonomic breadth of each dark-gene ortholog group (OG) over a species range of 1–27,482. It then classifies each group by taxonomic tier and hypothesis status (strong hypothesis, weak lead or true knowledge gap). It ranks importance as conservation × ignorance. Organisms are selected by sum(importance) × tractability × phylo_bonus, where phylo_bonus penalizes genus-redundant selections. [src: functional_dark_matter]

The original Route B analysis, restricted to Fitness Browser organisms, selects 42 organisms from 28 genera. It covers 95.6% of total importance-weighted priority across 28,584 high-priority dark genes. The first 10 organisms cover 31% of priority. This is 9,014 genes across 10 genera. The report later extends this selection to a larger organism pool, and the figures in this section describe the original analysis, not that extension. The report recommends Route B for discovery experiments on broadly conserved genes about which least is known. It describes the set as an alternative ordering that complements the evidence-weighted one. [src: functional_dark_matter]

The report gives these reasons for the top five picks in the original Route B analysis:

1. *Sinorhizobium meliloti* has 1,630 OGs, 195 kingdom gaps and tractability 0.6. The weighted optimization selects it first. A kingdom gap is a broadly conserved gene with zero functional evidence. [src: functional_dark_matter]
2. *Pseudomonas putida* has 1,043 OGs, 172 kingdom gaps and tractability 0.8. It pairs high tractability with deep coverage of conserved unknowns. [src: functional_dark_matter] See [[entities/pseudomonas-putida]].
3. *S. oneidensis* MR-1 has 805 OGs, 105 kingdom gaps and tractability 0.8. [src: functional_dark_matter] It is third here but first in Route A, because Route B weights conservation breadth over condition-specific evidence depth. [src: functional_dark_matter]
4. *Bacteroides thetaiotaomicron* has 1,382 OGs, 267 kingdom gaps and tractability 0.3. It has the most kingdom gaps of the five, but not the highest raw OG count, which belongs to *S. meliloti*. Low tractability deprioritizes it. The report calls it critical for non-Proteobacteria coverage (Bacteroidota). [src: functional_dark_matter]
5. *Klebsiella michiganensis* has 568 OGs, 65 kingdom gaps and tractability 0.65. It adds Enterobacteriaceae depth beyond *E. coli*. [src: functional_dark_matter] See [[entities/klebsiella-michiganensis]].

The report suggests starting Route B with broad phenotypic screens in *S. meliloti*, *P. putida* and MR-1. [src: functional_dark_matter]

### Comparing the routes

In the original analyses, the routes agree on set size and genus count. They differ in the first organism chosen and in the experiments they favor. The overlap is 39 organisms. Route A alone selects Dda3937, Ddia6719 and Miya. Route B alone selects Kang, Methanococcus_JJ and Methanococcus_S2. [src: functional_dark_matter]

The report names MR-1 as Route A's top organism, for deep condition coverage and many converging evidence lines. It names *S. meliloti* as top organism in the original Route B, with 1,630 OGs and 195 kingdom-level gaps. Route A optimizes Σ(composite_score) × tractability × phylo_diversity. Route B optimizes Σ(importance) × tractability × phylo_bonus. The report gives Route A's key strength as condition-specific experimental protocols and testable hypotheses. It gives Route B's as identifying broadly conserved true knowledge gaps invisible to evidence-based scoring. It recommends targeted RB-TnSeq under predicted conditions for Route A. It recommends broad phenotypic screens for fundamentally unknown genes for Route B. [src: functional_dark_matter]

The report summarizes the pairing this way. Route A yields mechanistic insight for genes with hypotheses. Route B discovers functions for broadly conserved true knowledge gaps. [src: functional_dark_matter]

### Per-organism experimental plans

The per-organism plans recommend approaches by tier × hypothesis status. They recommend CRISPRi knockdown for essential genes in tractable organisms. They recommend condition-specific TnSeq for fitness-active genes. They recommend a broad phenotypic screen for true knowledge gaps. Their top conditions are derived from fitness data or keyword inference. [src: functional_dark_matter]

## Experimental roadmap and strategy for testing dark genes

The report's experimental roadmap says which organism and condition experiments would test the most dark genes. It ranks organism-condition pairs and applies greedy set-cover optimization. It also splits the dark genes into those with a hypothesis, those that need broad screens, and essential genes that need CRISPR interference (CRISPRi). [src: functional_dark_matter] The evidence is a computational prioritization. The roadmap itself is not an experimental result.

### Greedy set-cover roadmap (Finding 9)

The report states that 10 random barcode transposon sequencing (RB-TnSeq) experiments cover 45% of the top 500 dark genes. It asks which organism-by-condition experiments would return the most, given that RB-TnSeq libraries already exist for the Fitness Browser organisms. Priority 1 is Shewanella MR-1 under stress, which addresses 57 dark genes, or 10.7% of the top 500. [src: functional_dark_matter]

Three MR-1 experiments (stress, nitrogen, carbon) would cover 111 top-500 candidates (20.8%). The report therefore calls MR-1 the single highest-value organism. It attributes this to 121 conditions historically, 587 scored dark genes, and 142 genes with |fit| ≥ 4. *P. putida* N2C3 ranks second, with 48 genes in the top 500. Stress conditions alone would resolve 23 candidates. [src: functional_dark_matter]

MR-1 targets by condition:
- **Stress (57 genes):** 202463 (YGGT domain, |fit|=6.4), 203247 (GBBH-like_N, |fit|=4.6) and 203631 (|fit|=4.5) lead. All three carry PF01145 module predictions, which suggests a stress-responsive membrane protein family. [src: functional_dark_matter]
- **Nitrogen (31 genes):** The K03306 paralog trio leads: 199738 (|fit|=5.5), 203545 (|fit|=4.0) and 202450 (|fit|=3.9). Comparing single and double mutants would test functional redundancy. [src: functional_dark_matter]
- **Carbon (23 genes):** 202474 (|fit|=7.1) and 202608 (|fit|=7.3) lead. These have the highest fitness magnitudes in the entire top-100. [src: functional_dark_matter]

### Cross-organism ortholog leverage

The top 500 contain 101 ortholog groups that span 2 or more organisms. [src: functional_dark_matter] The widest groups are listed below.

| Ortholog group | Associated condition | Organisms |
|---|---|---|
| OG03827 | carbon source | 6: MR-1, Marinobacter, ANA3, PV4, P. fluorescens N1B4, P. simiae N2E2 [src: functional_dark_matter] |
| OG02907 | nitrogen source | 6: MR-1, E. coli Keio, K. oxytoca, P. putida, P. fluorescens N1B4, P. simiae N2E3 [src: functional_dark_matter] |
| OG01383 | pH | 5: MR-1, S. meliloti, C. metallidurans, P. fluorescens GW456-L13, P. putida N2C3 [src: functional_dark_matter] |
| OG03534 | stress | 5: MR-1, ANA3, Dinoroseobacter, PV4, Synechococcus [src: functional_dark_matter] |
| OG01997 | stress | 4: MR-1, ANA3, S. meliloti, P. putida N2C3 [src: functional_dark_matter] |

The report proposes that stress experiments in MR-1 and *P. putida* N2C3 would give cross-organism concordance data for OG01997. Adding nitrogen experiments would test OG02907 across several genetic backgrounds. OG01383 is the pH-associated group, not a second nitrogen target. The report's own concluding prose in Finding 9 names OG01383 with the nitrogen experiments, which conflicts with its ortholog table. [src: functional_dark_matter]

### Action plan by gene class

The action plan classifies 14,450 dark genes as hypothesis-bearing. These carry condition recommendations from fitness data, module prediction or neighbor context. It classifies 2,038 as darkest, needing broad phenotypic screens. It flags 8,900 essential genes for CRISPRi. [src: functional_dark_matter]

- **Hypothesis-bearing genes** span all 42 organisms. The experiment is targeted RB-TnSeq or CRISPRi under the predicted condition. [src: functional_dark_matter] MR-1:202463 should be tested under oxidative, osmotic and heat stress. The K03306 paralog trio (199738/203545/202450) should be tested under nitrogen limitation with single and double mutant comparisons. [src: functional_dark_matter]
- **Darkest genes** are T1 Void or T2 Twilight genes. They have detectable fitness phenotypes but no converging evidence for a specific condition. [src: functional_dark_matter] The report recommends RB-TnSeq across the standard Fitness Browser panel of ~50-100 conditions. *E. coli* K-12 has 109 genes in this category. [src: functional_dark_matter]
- **Essential genes** cannot be studied by transposon knockout. [src: functional_dark_matter] The report recommends CRISPRi knockdown with growth curves under standard and stress conditions. It suggests Mobile-CRISPRi for non-model organisms. NB07 holds specific designs for the top 50 essential candidates. [src: functional_dark_matter]

### Proposed campaigns

Route A is hypothesis testing. It has three proposed experiments:
1. An MR-1 stress screen with RB-TnSeq under 5 stress conditions (oxidative, osmotic, metal, heat, pH). It addresses 161 hypothesis-bearing dark genes, including the #2 overall candidate 202463 (fit=6.4 under stress). [src: functional_dark_matter]
2. An MR-1 nitrogen screen under nitrogen limitation and amino acid supplements. It addresses 74 total dark genes, including the K03306 paralog family (3 genes, fits 3.9–5.5). [src: functional_dark_matter]
3. *E. coli* K-12 CRISPRi, which knocks down the top 20 essential dark genes. It uses the highest-tractability organism (0.9) and mature tools. The top target is Keio:14796 (YbeY domain, score 0.875). [src: functional_dark_matter]

Route B is novel function discovery. In the report's FB-only Route B ordering, it starts with *S. meliloti* (195 kingdom-level gaps), *P. putida* (172) and MR-1 (105). This is the earlier, Fitness Browser-only ordering, not the final order of the expanded conservation campaign described under Finding 14 and Step 9 (NB11, NB11b) of the report, which this section does not cover. The report argues the FB-only ordering maximizes the chance of finding completely new biology. It recommends broad screens because these targets are true knowledge gaps without condition predictions. [src: functional_dark_matter]

The report calls the routes complementary. Route A gives mechanistic insight where there are hypotheses, and Route B finds functions where there are none. The full plans are in data/experimental_action_plan.tsv (Route A) and data/conservation_experiment_plans.tsv (Route B). [src: functional_dark_matter]

### Where to start

The report recommends starting Route A with MR-1 stress and nitrogen screens plus *E. coli* CRISPRi. For Route B, the FB-only ordering recommends broad screens in *S. meliloti*, *P. putida* and MR-1. The top 5 fitness-active candidates (4 in MR-1, 1 in *P. putida* N2C3) are described as immediately testable by RB-TnSeq under their predicted condition classes. [src: functional_dark_matter] The named targets are:
- *P. putida* N2C3 AO356_11255, a predicted D-alanyl-D-alanine carboxypeptidase with an EamA domain, to be tested under nitrogen limitation. [src: functional_dark_matter]
- MR-1 202463, a YGGT-domain T5 Dawn candidate with composite score 0.698, to be tested under multiple stress conditions. [src: functional_dark_matter]
- The MR-1 K03306 paralog family, to be tested under nitrogen limitation with single and double mutant comparison. [src: functional_dark_matter]

See also [[entities/shewanella-oneidensis-mr-1]] and [[concepts/essential-genes-as-a-blind-spot-of-transposon-fitness-screens]].

## Taxonomic gaps in Fitness Browser coverage and priority new organisms

The report finds that [[entities/fitness-browser]] (FB) coverage is heavily skewed toward Gammaproteobacteria. It proposes seven new organisms, numbered by priority, for random barcode transposon sequencing (RB-TnSeq) library construction to fill the gaps. [src: functional_dark_matter] The organism ranking is the report's own proposal.

### Where Fitness Browser coverage is thin

The collection has 21 of 48 organisms in Gammaproteobacteria, and that class holds 78% of the top-500 dark genes. The report grades each group's gap severity as follows. [src: functional_dark_matter]

| Group | FB organisms | Top-500 genes | Gap severity |
|---|---|---|---|
| Gammaproteobacteria | 21 | 417 | Saturated [src: functional_dark_matter] |
| Betaproteobacteria | 8 | 10 | Moderate [src: functional_dark_matter] |
| Alphaproteobacteria | 5 | 71 | Low [src: functional_dark_matter] |
| Deltaproteobacteria | 5 | 17 | Low [src: functional_dark_matter] |
| Bacteroidetes | 5 | 12 | Low [src: functional_dark_matter] |
| Firmicutes | 1 | 5 | Critical [src: functional_dark_matter] |
| Cyanobacteria | 1 | 2 | Moderate [src: functional_dark_matter] |
| Archaea | 2 | 0 | Severe [src: functional_dark_matter] |
| Actinobacteria | 0 | none given | Critical [src: functional_dark_matter] |
| Epsilonproteobacteria | 0 | none given | High [src: functional_dark_matter] |

A phylum-level view agrees. 37 of the 48 organisms are Pseudomonadota. Bacteroidota (4), Cyanobacteriota (1) and Halobacteriota (2) are the only other phyla represented. Bacillota (Firmicutes), Actinomycetota (Actinobacteria) and Campylobacterota have zero FB representation. The report gives the Pseudomonadota share as 77%. [src: functional_dark_matter]

This limits the dark-gene covering sets, which draw only from the 48 FB organisms. Kingdom-level ortholog groups (OGs) make up 55.9% of dark gene OGs and occur across multiple phyla. They cannot be tested experimentally in their non-Proteobacterial hosts using FB organisms alone. [src: functional_dark_matter]

### Widespread dark domain families

Among the most widespread top-500 dark gene clusters, those present in 15+ pangenome species, the report lists these common domain families:
- TauE, a sulfonate exporter, in 7 clusters. [src: functional_dark_matter]
- DUF444 and Cu-oxidase_4, each in 5 clusters. [src: functional_dark_matter]
- EamA in 4 clusters, including the #1 candidate. [src: functional_dark_matter]
- DUF484, DUF971 and DUF934, each in 3+ clusters. [src: functional_dark_matter]

The report notes that these families span phyla not in the FB. It proposes that adding organisms from the missing phyla would allow cross-phylum concordance testing of these unknowns. [src: functional_dark_matter]

### Proposed new organisms

The report prioritizes candidates by phylogenetic gap filled, laboratory tractability, overlap with widespread dark gene families, and environmental or biomedical relevance. [src: functional_dark_matter]

1. **Bacillus subtilis 168 (Firmicutes).** It has established RB-TnSeq protocols and would allow Gram-positive versus Gram-negative comparisons of DUF484, DUF971 and EamA. [src: functional_dark_matter] The existing FB Firmicutes strain BFirm produced only 5 top-500 genes. The report suggests a purpose-built library with broader condition screening could greatly expand this. [src: functional_dark_matter]
2. **Streptomyces coelicolor A3(2) (Actinobacteria).** It is a genetically tractable model that would add an entirely missing phylum. [src: functional_dark_matter] Its genome is 8.7 Mb with ~30% hypothetical genes. It has many biosynthetic gene clusters where dark genes may encode novel enzymatic activities. [src: functional_dark_matter]
3. **Clostridium difficile 630 (Firmicutes, Clostridia).** This strict anaerobe would test anaerobic-phenotype dark genes that showed strong NMDC dissolved oxygen correlation. [src: functional_dark_matter] Genetic tools and transposon sequencing (TnSeq) are established for it. [src: functional_dark_matter]
4. **Mycobacterium smegmatis mc²155 (Actinobacteria).** It is a fast-growing non-pathogenic model for Mycobacterium tuberculosis, and Tn-seq is established in it. [src: functional_dark_matter]
5. **Campylobacter jejuni NCTC 11168 (Epsilonproteobacteria).** It would add the missing Epsilonproteobacteria. TnSeq has been applied successfully, and this foodborne pathogen has unusual metabolic requirements. [src: functional_dark_matter]
6. **Lactobacillus plantarum WCFS1 (Firmicutes, Bacilli).** It is a plant- and gut-associated fermentative bacterium with genetic tools, suited to testing carbon-source dark genes. [src: functional_dark_matter]
7. **Rhodobacter sphaeroides 2.4.1 (Alphaproteobacteria).** It would strengthen concordance testing of the 71 top-500 Alphaproteobacteria genes, using a metabolic strategy different from Sinorhizobium meliloti. [src: functional_dark_matter] The report describes it as photosynthetic, capable of phototrophy, aerobic/anaerobic respiration and nitrogen fixation. [src: functional_dark_matter]

The report proposes that the first two additions, B. subtilis and S. coelicolor, would fill the Firmicutes depth and Actinobacteria absence gaps. Together they would enable cross-phylum testing of ~100 universal dark gene families that can currently be studied only in Proteobacteria. [src: functional_dark_matter] This is a proposal, not a tested result.

## Extended covering set with literature-curated tractable organisms

The report asked whether the Fitness Browser (FB) covering set, which is dominated by Proteobacteria, could be widened with literature-curated organisms that have published TnSeq or CRISPRi resources. Adding 25 such organisms raises phylum coverage from 4 to 6 and changes which organisms the set cover picks. The evidence is a computed set-cover result with genus-level approximations, which the report flags as overestimating coverage. [src: functional_dark_matter]

### The extended organism list

The report curated 73 organisms: 48 FB organisms plus 25 literature-curated organisms with published TnSeq or CRISPRi resources, listed in data/extended_tractable_organisms.tsv. The list aims to correct the Proteobacteria-heavy FB sampling. [src: functional_dark_matter] The 25 additions by phylum are:

| Phylum | Count | Examples | Resources |
|---|---|---|---|
| Bacillota | 6 | B. subtilis 168, S. aureus USA300, S. pneumoniae TIGR4, C. difficile R20291, E. faecium, L. monocytogenes EGD-e | TnSeq + CRISPRi [src: functional_dark_matter] |
| Actinomycetota | 2 | M. tuberculosis H37Rv, C. glutamicum ATCC 13032 | TnSeq + CRISPRi [src: functional_dark_matter] |
| Campylobacterota | 2 | C. jejuni NCTC 11168, H. pylori 26695 | TnSeq [src: functional_dark_matter] |
| Pseudomonadota | 15 | P. aeruginosa PAO1, Salmonella 14028s, V. cholerae N16961, A. baumannii 17978, plus 11 others | TnSeq/CRISPRi [src: functional_dark_matter] |

### Extended covering set result

A Spark query mapped genus-level ortholog-group (OG) membership for the 25 organisms across the pangenome (NB11c). It covered 24 genera and 53,970 genus-OG pairs and took 2.9 min. [src: functional_dark_matter]

With all 73 candidates, the conservation-weighted covering set has 50 organisms covering 98.7% of OGs across 6 phyla. The FB-only set has 41 organisms covering 100% across 4 phyla. The extended set selects 16 non-FB organisms. At N=5 organisms, coverage reaches 57.7%, against 38.1% for FB-only selection, a reported +19.6%. [src: functional_dark_matter]

Selected non-FB organisms include:
- P. aeruginosa PAO1, ranked #1, with 3,713 OGs and tractability 0.8. [src: functional_dark_matter]
- V. cholerae N16961, with 1,049 OGs. [src: functional_dark_matter]
- B. cenocepacia K56-2, with 956 OGs. [src: functional_dark_matter]
- M. tuberculosis H37Rv, ranked #6, adding 131 new OGs from Actinomycetota. [src: functional_dark_matter]
- C. jejuni, ranked #48, representing Campylobacterota. [src: functional_dark_matter]

The Bacillota organisms B. subtilis and S. aureus were not selected, because their OGs are subsets of coverage that Pseudomonadota already provides. The report notes they remain valuable for studying genes in native Gram-positive genomic context. [src: functional_dark_matter]

### Use in Route B

The extension itself is complete: the conservation-weighted covering set was computed with all 73 candidates, using the genus-level OG mapping above. [src: functional_dark_matter] The report proposes using the added organisms in Route B. This would allow experimental characterization of kingdom-level dark gene OGs, which are 55.9% of dark gene OGs, in native Gram-positive, Actinobacterial and Campylobacterial contexts. [src: functional_dark_matter] See [[concepts/organism-selection-and-taxonomic-coverage-bias-for-experimental-characterization-of-dark-genes]] and [[entities/greedy-weighted-set-cover-organism-selection]] for the wider context.

### Limits

- Non-FB OG coverage is estimated at genus level, meaning any species in the genus has the OG. This overestimates coverage for an individual organism. [src: functional_dark_matter]
- Non-FB organisms lack FB condition profiling. Their dark genes can be assigned only to broad phenotypic screens, not condition-specific experiments. [src: functional_dark_matter]
- The extended set only partly addresses the taxonomic bias. [src: functional_dark_matter]

## Literature context and novel contribution of the dark gene prioritization

The report places its dark gene prioritization against prior work on hypothetical genes, fitness-based function prediction, metagenomic protein families and multi-evidence ranking. The comparisons are the report's own, drawn from published papers it cites. Its "Novel Contribution" part lists six contributions; this section covers two of them, a unified catalog and a multi-axis prioritization. [src: functional_dark_matter]

### Agreement with prior estimates and prior fitness studies

The report's 24.9% dark gene fraction aligns with published estimates of 25–40% hypothetical genes in typical bacterial genomes, which it attributes to Makarova et al. (2019). [src: functional_dark_matter]

Deutschbauer et al. (2011) pioneered genome-wide fitness profiling for function prediction in Shewanella MR-1. They used 121 conditions to propose functions for 40 previously hypothetical genes. The report extends this approach to 48 organisms and 7,552 conditions, using the Fitness Browser resource attributed to Price et al. (2018). The report notes that Shewanella MR-1 accounts for 25/100 of its top candidates. It calls this consistent with MR-1's extensive condition coverage and large hypothetical gene complement. [src: functional_dark_matter] See [[entities/shewanella-oneidensis-mr-1]] and [[entities/fitness-browser]].

Vaccaro et al. (2016) showed that fitness profiling in Pseudomonas stutzeri RCH2 could identify novel metal resistance genes among hypothetical genes. The report's stress-responsive dark genes in Pseudomonas species corroborate this pattern. [src: functional_dark_matter]

### Complementarity with metagenomic and single-organism methods

Pavlopoulos et al. (2023) identified 106,198 novel protein families from 26,931 metagenomes, doubling the number of known protein families. Zhang et al. (2025) developed FUGAsseM, which predicts high-confidence functions for >443,000 protein families from microbial communities using metatranscriptomic coexpression. The report calls its approach complementary to these computational predictions at metagenomic scale. Every gene in its catalog has measured fitness phenotypes from controlled lab experiments. The top candidates come with specific experimental protocols. [src: functional_dark_matter]

Alam et al. (2011) prioritized orphan proteins in Streptomyces coelicolor using phylogenomics and gene expression. This showed that multi-evidence integration can rank unknowns in a single organism. The report extends this to 48 organisms with 6 evidence dimensions. It adds a set-cover organism selection step that turns gene-level priorities into a concrete experimental campaign. [src: functional_dark_matter] See [[entities/greedy-weighted-set-cover-organism-selection]].

### Novel contributions

Of the six contributions the report enumerates, two are covered here. The first is a unified dark gene catalog of 57,011 genes across 48 bacteria. It integrates fitness, conservation, module, ortholog and domain data from 4 prior observatory projects that were previously fragmented across separate analyses. The second is a multi-dimensional prioritization that combines 6 scored evidence axes. It produces 100 ranked candidates with specific functional hypotheses and suggested experiments, which the report calls directly actionable for the Arkin Lab and collaborators. [src: functional_dark_matter]

The report also claims, to its knowledge, that its lab-field concordance approach is novel. The approach tests whether lab fitness conditions predict the field environments of gene carriers. The novelty is in applying it systematically across multiple organisms and condition classes. [src: functional_dark_matter] See [[concepts/concordance-between-laboratory-fitness-phenotypes-and-field-environments-of-gene-carriers]].

## Notebooks and derived data files by analysis step

Key derived tables, by step:

- **Catalog:** `data/dark_genes_integrated.tsv` has 228,709 rows, covering all genes with cross-references. `data/dark_genes_only.tsv` is the 57,011 dark-gene subset. [src: functional_dark_matter]
- **Inference layers and field tests:** `data/phylogenetic_breadth.tsv` has 30,756 clusters with taxonomic breadth. `data/lab_field_concordance.tsv` holds 47 pre-registered concordance tests. `data/nmdc_validation.tsv` holds 105 NMDC abiotic correlations. [src: functional_dark_matter]
- **Prioritization:** `data/scoring_all_dark.tsv` holds 17,344 fully scored dark genes. `data/prioritized_candidates.tsv` holds the top 100 candidates. `data/essential_prioritized_candidates.tsv` holds the top 50 essential candidates with CRISPRi experiment designs. [src: functional_dark_matter]
- **Robustness:** `data/scoring_sensitivity_nb05.tsv` and `data/scoring_sensitivity_nb07.tsv` hold the weight-sensitivity analyses. `data/robust_ranks_fitness.tsv` and `data/robust_ranks_essential.tsv` hold full per-gene rank ranges. [src: functional_dark_matter]
- **Synthesis:** `data/dark_gene_census_full.tsv` holds 57,011 genes with darkness tier and evidence flags. `data/minimum_covering_set.tsv` holds 16,488 gene-to-organism assignments. `data/experimental_action_plan.tsv` holds 42 organism action plans. [src: functional_dark_matter]
- **Conservation:** `data/extended_covering_set.tsv` is the 50-organism extended covering set. [src: functional_dark_matter]
- **Supplementary:** `data/scoring_species_count_variant.tsv` holds the species-count scoring variant. [src: functional_dark_matter]

## Data sources, generated data files and notebook listing

The report draws on three KBase Data Lakehouse collections: `kescience_fitnessbrowser` for fitness phenotypes, gene descriptions, co-fitness, orthologs and domains; `kbase_ke_pangenome` for pangenome conservation, phylogenetic breadth, environmental metadata and pathway analysis; and `nmdc_arkin` for independent environmental validation through a genus-level taxonomy bridge and trait-condition concordance analysis. [src: functional_dark_matter]

It provides tab-separated data tables and numbered notebooks (01 to 12, including 11b and 11c). Key outputs include:

- `data/dark_genes_integrated.tsv`, the full gene table with 228,709 rows and 43 columns of cross-references. [src: functional_dark_matter]
- `data/dark_genes_only.tsv`, the dark-gene subset with 57,011 rows. [src: functional_dark_matter]
- `data/prioritized_candidates.tsv`, the top 100 ranked candidates with hypotheses and experiments. [src: functional_dark_matter]
- `data/essential_prioritized_candidates.tsv`, the top 50 essential dark gene candidates with CRISPRi experiments. [src: functional_dark_matter]
- `data/improved_candidates.tsv`, 300 re-scored candidates with synteny and co-fitness evidence. [src: functional_dark_matter]
- `data/minimum_covering_set.tsv`, the gene-to-organism assignments from greedy weighted set cover. [src: functional_dark_matter]
- `data/extended_covering_set.tsv`, the extended covering set drawn from a 73-organism pool. [src: functional_dark_matter]

Notebook 01 builds the unified dark-gene table. Notebook 09 covers the darkness spectrum census, minimum covering set optimization and per-organism experimental action plans. Notebook 11c builds the extended covering set of 50 selected organisms from 73 candidates, covering 6 phyla at 98.7% coverage. [src: functional_dark_matter]

## Caveats and Open Work

- Sparse environmental metadata limits the biogeographic tests: AlphaEarth embeddings cover only 28% of genomes (83K/293K). [src: functional_dark_matter]
- Equivalent null controls were not run for the biogeographic and lab–field analyses. [src: functional_dark_matter]
- The NMDC signal is inflated by compositional coupling. [src: functional_dark_matter] The high abiotic correlation rate likely reflects abundant, ubiquitous carrier genera. [src: functional_dark_matter]
- Organisms tested under more conditions, such as MR-1 with 121, are biased toward higher scores. [src: functional_dark_matter]
- Synteny uses a 5-gene window within the 48 FB genomes, and conservation scores are lower bounds. [src: functional_dark_matter] Fusion detection and regulatory-element analysis are missing. [src: functional_dark_matter]
- GapMind results are not gene-to-step assignments. Full validation would need AlphaFold structure prediction or experimental enzymology. [src: functional_dark_matter]
- Proposed next step: structure-based function prediction for the 4,273 T1 Void genes, which lack all evidence. [src: functional_dark_matter]

## Slots Into

- [[concepts/census-and-evidence-depth-classification-of-functionally-dark-genes]]: 57,011 dark genes, with 17,344 having strong fitness or essentiality. [src: functional_dark_matter]
- [[concepts/cross-organism-fitness-concordance-of-dark-gene-orthologs]]: 65 concordant ortholog groups, with no difference from annotated groups (p=0.17). [src: functional_dark_matter]
- [[concepts/concordance-between-laboratory-fitness-phenotypes-and-field-environments-of-gene-carriers]]: 29/47 concordance with a marginal binomial test. [src: functional_dark_matter]
- [[concepts/compositional-coupling-in-metagenomic-validation-of-carrier-abundance]]: the report says coupling inflates the NMDC signal. [src: functional_dark_matter]
- [[concepts/phylogenetic-breadth-and-pangenome-conservation-of-dark-genes]]: 55.9% of dark-gene ortholog groups are kingdom-level. [src: functional_dark_matter]
- [[concepts/organism-selection-and-taxonomic-coverage-bias-for-experimental-characterization-of-dark-genes]]: the covering sets and the Proteobacteria-heavy FB. [src: functional_dark_matter]
- [[concepts/essential-genes-as-a-blind-spot-of-transposon-fitness-screens]]: essential dark genes are 55% of the actionable set. [src: functional_dark_matter]
- [[concepts/metabolic-pathway-gap-filling-by-unannotated-genes]]: GapMind co-occurrence without gene-to-step assignment. [src: functional_dark_matter]
