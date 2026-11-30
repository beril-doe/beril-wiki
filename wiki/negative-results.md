# Negative Results and Caveats

What each project reports as limitations, null results, or abandoned
analyses — read before repeating an analysis.

## [[summaries/acinetobacter_adp1_explorer__REPORT|Acinetobacter baylyi ADP1 Data Explorer]]

- No gene has all six modalities, and FBA covers only 866 genes. [src: acinetobacter_adp1_explorer]
- The cluster mapping is indirect and may have split or merge edge cases. [src: acinetobacter_adp1_explorer]
- Predictions depend heavily on gapfilling. [src: acinetobacter_adp1_explorer]
- The database covers only A. baylyi. Cross-species work would need similar databases for other organisms. [src: acinetobacter_adp1_explorer]
- The PhageFoundry Acinetobacter genome browser was not deeply queried. [src: acinetobacter_adp1_explorer]

The report proposes these next analyses:

- Test whether the 227 FBA-TnSeq discordant genes are enriched for specific pathways or regulatory functions, to guide model refinement. [src: acinetobacter_adp1_explorer]
- Use the cluster ID mapping to compare ADP1 mutant growth with Fitness Browser data for related organisms, even though ADP1 is not in that dataset. [src: acinetobacter_adp1_explorer]
- Cross-reference the PhageFoundry Acinetobacter genome browser with phage susceptibility data. [src: acinetobacter_adp1_explorer]
- Identify urea-specific genes and examine their pangenome conservation. [src: acinetobacter_adp1_explorer]
- Assess gapfill confidence using pangenome conservation, given 243 missing functions and 87% of predictions depending on gapfilling, to improve prediction reliability. [src: acinetobacter_adp1_explorer]

## [[summaries/adp1_deletion_phenotypes__REPORT|ADP1 Deletion Collection Phenotype Analysis]]

- The clustering null result limits any claim of functional modules; the only discrete module is the 24-gene quinate group. [src: adp1_deletion_phenotypes]
- The ADP1 versus *E. coli* difference may reflect method, since this study used single-gene deletions and Nichols et al. used chemical perturbations. [src: adp1_deletion_phenotypes]
- 272 dispensable genes have no growth data, and the missing genes are biased toward short, less annotated, less conserved genes. [src: adp1_deletion_phenotypes]
- Growth ratios are single-timepoint measurements with unknown technical noise, and the specificity analysis assumes variation across conditions is biological, not measurement error. [src: adp1_deletion_phenotypes]
- The complete matrix (2,034 genes) excludes essential genes (499) and genes with incomplete data (316), biasing it toward dispensable genes with successful deletion mutants. [src: adp1_deletion_phenotypes]
- Only 8 carbon sources were tested, so the ~5 independent dimensions may increase with more conditions. [src: adp1_deletion_phenotypes]
- Pangenome core/accessory status comes from the species-level *A. baylyi* pangenome, which may have limited resolution compared with a population-level analysis. [src: adp1_deletion_phenotypes]
- Proposed next analyses: apply independent component analysis (ICA) instead of hierarchical clustering, since ICA may find latent factors that hierarchical clustering misses. [src: adp1_deletion_phenotypes]
- Compare ADP1 specificity profiles with Fitness Browser RB-TnSeq data for organisms grown on overlapping carbon sources such as glucose and lactate, to ask whether the same pathways are condition-specific across species. [src: adp1_deletion_phenotypes]
- Use the condition-specific gene sets to infer regulatory relationships, since genes co-specific for a condition may share transcriptional regulators. [src: adp1_deletion_phenotypes]
- Expand the condition panel with more carbon sources, nitrogen sources or stress conditions. [src: adp1_deletion_phenotypes]

## [[summaries/adp1_triple_essentiality__REPORT|Triple Essentiality Concordance Analysis for *Acinetobacter baylyi* ADP1]]

- The original study covers only TnSeq-dispensable genes (n=478). [src: adp1_triple_essentiality]
- The Q25 "any defect" aggregation over 8 conditions has a high background rate by design (expected 90% under independence, observed 72%). [src: adp1_triple_essentiality]
- Essentiality fraction mixes diverse conditions, and the report says condition-matched TnSeq comparisons are more informative. [src: adp1_triple_essentiality]
- Transposon insertion is not gene deletion; the report hypothesizes that knockout-essential, TnSeq-dispensable genes tolerate partial function from disrupted alleles. [src: adp1_triple_essentiality]
- Proposed future work: add aromatic compounds to the FBA minimal-media definition, test whether β-ketoadipate pathway discordance resolves, and update assumptions from measured media composition. [src: adp1_triple_essentiality]

## [[summaries/alphafold_msa_annotation__REPORT|AlphaFold MSA Depth as a Lens on the Bacterial Annotation Gap]]

- The 29.3% UniProt coverage is not random. Well-characterised organisms such as E. coli, Pseudomonas and Bacillus are over-represented, so the analysis is biased toward better-studied diversity. [src: alphafold_msa_annotation] Only gene clusters with a non-UPI UniProt accession are included. [src: alphafold_msa_annotation]
- The 71% of clusters without AlphaFold entries skew toward poorly characterised organisms and likely harbour a larger annotation gap than the analysed subset. [src: alphafold_msa_annotation] The report suggests the gap for the remaining 70.7% is likely larger. [src: alphafold_msa_annotation]
- MSA depth is looked up for the cluster representative only, so within-cluster diversity is ignored and the representative may be higher or lower than the typical member. [src: alphafold_msa_annotation]
- The 293K genomes are phylogenetically imbalanced, with Pseudomonas and E. coli over-represented. This influences core gene counts and MSA depth distributions. [src: alphafold_msa_annotation]
- The AlphaFold database in the KBase Data Lakehouse is a single version-6 snapshot, and newly deposited UniProt entries may change MSA depths as databases grow. [src: alphafold_msa_annotation]
- The report's attribution of the accessory hypothetical excess to horizontal transfer, rapid evolution and narrow taxonomic distribution is tentative ("likely"). [src: alphafold_msa_annotation]
- The report calls the paradox proteins prime candidates for experimental structural characterisation. [src: alphafold_msa_annotation]

Next analyses the report proposes:
- Run the MSA-depth–domain-richness test (H3) separately for core, auxiliary and singleton clusters, to see whether the gradient is steeper in one class. [src: alphafold_msa_annotation]
- Compare ESM pLDDT with AlphaFold MSA depth for the same clusters. ESMFold does not use MSA depth, so it gives an orthogonal structural novelty signal. [src: alphafold_msa_annotation] The comparison would find proteins novel in sequence space but potentially foldable without homologs. [src: alphafold_msa_annotation]
- Map the 415K paradox clusters onto the GTDB phylogeny to find the phyla and families with the highest densities of conserved-yet-novel proteins. [src: alphafold_msa_annotation]
- Join the paradox list to kescience_fitnessbrowser fitness scores, where available, to find proteins essential for growth in at least one condition. That would be experimental evidence of function without annotation. [src: alphafold_msa_annotation]

## [[summaries/amr_cofitness_networks__REPORT|AMR Co-Fitness Support Networks]]

The enrichment may reflect shared dispensability under laboratory conditions rather than genuine co-regulation. The report says its cofitness analysis identifies functional categories, but leaves open whether the AMR–motility signal is regulation or shared dispensability. It makes this a general caveat: genes dispensable under experimental conditions may show artifactual co-regulation in any cofitness study of lab-grown organisms. The report offers two readings of the flagellar, chemotaxis and biosynthesis enrichment. [src: amr_cofitness_networks]

- Co-regulation: shared transcription factors or signaling cascades co-control resistance, motility and biosynthesis, giving condition-specific cofitness. [src: amr_cofitness_networks]
- Shared dispensability: FB experiments use shaken liquid culture, where flagella are useless, and often supplemented media, where biosynthesis is redundant. [src: amr_cofitness_networks] Nearly all FB experiments use shaken liquid culture, where flagella are useless. [src: amr_cofitness_networks] Most use rich or defined media with amino acid supplements, where biosynthesis is redundant. [src: amr_cofitness_networks] AMR genes (no antibiotics present), flagellar genes and amino acid biosynthesis genes are then all metabolic burdens, with modestly positive knockout fitness across most experiments. [src: amr_cofitness_networks] The cofitness signal would reflect membership in a laboratory-dispensable class, not a mechanistic link. [src: amr_cofitness_networks]

The report argues the enriched categories favor shared dispensability, because motility, chemotaxis and biosynthesis would be dispensable in shaken flask culture. [src: amr_cofitness_networks]

The permutation test matched random genes by conservation class but not by mean fitness level. The report suggests flagellar enrichment might disappear entirely if random genes were drawn with the slightly positive fitness distribution of AMR genes. Pearson r subtracts each gene's mean fitness, so uniformly slightly positive genes alone would show zero correlation. Cofitness therefore needs condition-specific covariation, but dispensable genes could share responses to nutrient richness or starvation without being co-regulated. [src: amr_cofitness_networks]

The key unresolved test is a fitness-matched permutation. It would draw random non-AMR genes with the same mean fitness distribution (−0.05 to +0.05) and match on fitness level, not just conservation. If random slightly-positive genes also show flagellar enrichment, shared dispensability is correct. If AMR genes uniquely enrich for flagella even among fitness-matched genes, co-regulation is supported. The report calls this its most important follow-up: random non-AMR genes matched on mean fitness level, with flagellar/biosynthesis enrichment among genes with fitness between −0.05 and +0.05 read as a shared-dispensability artifact. Enrichment unique to AMR genes among fitness-matched genes would support the co-regulation interpretation. [src: amr_cofitness_networks]

Other proposed analyses:
- Compute cofitness separately for antibiotic conditions and standard growth; AMR–flagella cofitness elevated specifically under antibiotic stress would support a regulatory connection. [src: amr_cofitness_networks]
- Check flagellar knockout mean fitness across FB experiments; positive fitness would make shared dispensability plausible, while near-zero or negative fitness would strengthen co-regulation. [src: amr_cofitness_networks]
- Test phage defense, secondary metabolite and other condition-specific gene classes for AMR-like cofitness patterns; if they match, the signal is a general feature of lab-dispensable genes, not AMR-specific. [src: amr_cofitness_networks]

Other limits:
- Even without the dispensability confound, high cofitness implies shared fitness phenotypes, not direct transcriptional co-regulation. [src: amr_cofitness_networks]
- The cofitness computation treats missing values as zero in z-score space (np.nan_to_num), which approximates but does not equal pairwise-complete Pearson correlation. [src: amr_cofitness_networks] The report considers this unlikely to affect conclusions for the relatively dense FB matrices. [src: amr_cofitness_networks]
- The 5-ORF operon exclusion zone uses matrix row index as a proxy for genomic proximity, which may not reflect chromosomal gene order. [src: amr_cofitness_networks] The annotation data include begin, end and strand columns that could support coordinate-based exclusion in future work. [src: amr_cofitness_networks]
- The 28 organisms are lab-adapted, phylogenetically biased (many Pseudomonas) and limited in ecological diversity. [src: amr_cofitness_networks]

## [[summaries/amr_environmental_resistome__REPORT|Environmental Resistome at Pangenome Scale]]

- The clinical-exposure result is a species-level proxy, and the percent-accessory trend is borderline. [src: amr_environmental_resistome]
- PCoA (principal coordinates analysis) ordination, PERMANOVA (permutational multivariate analysis of variance), environment-specific gene identification, MAG (metagenome assembled genomes) or isolate assessment, and archaea-specific analysis were planned in RESEARCH_PLAN v2 but not executed. [src: amr_environmental_resistome]
- Mechanism fractions leave out 18.7% of AMR clusters (15,550); this could bias results if unclassified genes are non-randomly distributed across environments. [src: amr_environmental_resistome]
- The AlphaEarth analysis covers 28% of genomes and has opaque dimensions. [src: amr_environmental_resistome]
- The HGT, selection-pressure and efflux/metal explanations are the report's interpretations. [src: amr_environmental_resistome]
- NCBI overrepresents clinical isolates and undersamples soil and aquatic species, so the finding that clinical species carry more AMR partly reflects that clinical species get sequenced because they have AMR. [src: amr_environmental_resistome]
- Majority-vote classification collapses within-species variation, so a "clinical" species may include environmental strains; the 60-90% threshold sensitivity analysis mitigates this. [src: amr_environmental_resistome]
- AMRFinderPlus focuses on known resistance genes and may underestimate novel resistance in environmental bacteria, biasing results toward more AMR in clinical species. [src: amr_environmental_resistome]
- The 95% prevalence threshold for core depends on species genome count, so core/accessory labels are imprecise for species with few genomes. [src: amr_environmental_resistome]
- The report observes correlation, not causation: clinical species may carry more AMR because of antibiotic exposure, or may be clinical because virulence-resistance co-selection gives them more AMR. [src: amr_environmental_resistome]
- All tests are highly significant (p ~ 0), but effect sizes are modest (η² = 0.02–0.13). Environment explains 2-13% of variance in AMR composition, and phylogeny likely explains much more. [src: amr_environmental_resistome]
- Environment and phylogeny stay entangled despite family-level control, and most families span too few environments to test. [src: amr_environmental_resistome]
- The report did not test nucleotide identity between soil and clinical resistance genes. [src: amr_environmental_resistome]

### Proposed next analyses

- Identify AMR gene clusters present in both soil and clinical species as candidates for recent cross-niche HGT (cf. Forsberg et al. 2012). [src: amr_environmental_resistome]
- For species sampled across decades, such as S. aureus and K. pneumoniae, test whether the accessory AMR fraction has increased over time. [src: amr_environmental_resistome]
- Combine the environment-AMR profiles with amr_fitness_cost to test whether clinically enriched AMR genes are costlier (recently acquired) or cheaper (under strong selection). [src: amr_environmental_resistome]
- Use nmdc_arkin metagenome taxonomic profiles to infer community AMR load from species AMR profiles, validating the species-level findings in environmental communities. [src: amr_environmental_resistome]
- When genomad_mobile_elements becomes available in the KBase Data Lakehouse, test whether accessory AMR clusters in clinical species associate with plasmids, transposons or integrative elements. [src: amr_environmental_resistome]

## [[summaries/amr_fitness_cost__REPORT|Fitness Cost of Antimicrobial Resistance Genes]]

- The class-matched flip validation did not reach significance, probably because of small per-class samples and organism heterogeneity. [src: amr_fitness_cost] Only 4 AMR classes (beta-lactam, aminoglycoside, chloramphenicol, tetracycline) have matched antibiotic experiments, and macrolide, glycopeptide and polymyxin classes could not be validated. [src: amr_fitness_cost]
- The core/accessory null depends on imprecise core calls from few genomes per species (median 9), so it should be read cautiously for species with <20 genomes. [src: amr_fitness_cost]
- The organisms are lab-adapted, so costs may already be compensated. [src: amr_fitness_cost] All 25 are lab-adapted, so compensatory evolution during maintenance may mean natural-population costs are underestimated. [src: amr_fitness_cost]
- 86% of AMR genes are Tier 2 keyword matches from bakta annotations that may include non-AMR genes such as general efflux transporters. The Tier 1 sensitivity analysis gives consistent results, which mitigates this. [src: amr_fitness_cost]
- The Tier 2 classifier omits fosfomycin and tellurite resistance annotations, leaving ~25 genes in the "unknown" mechanism group. They could be reclassified as enzymatic_inactivation and metal_resistance respectively. [src: amr_fitness_cost]
- Transposon insertions can cause polar effects on downstream genes, which may confound fitness for AMR genes in operons. [src: amr_fitness_cost]
- Comparisons with isogenic-competition literature are reassuring but not direct equivalences. [src: amr_fitness_cost]
- The explanations (cost floor, donor optimization, compensatory evolution) are proposals, not measurements. [src: amr_fitness_cost]

### Next analyses the report proposes

- Test whether mechanism predicts cost within a single genetic background in organisms with many AMR genes (Cup4G11: 77, BFirm: 50), controlling for phylogenetic differences. [src: amr_fitness_cost]
- Distinguish narrow-spectrum drug pumps from general RND systems such as AcrAB-TolC, and test whether constitutively expressed efflux systems have lower costs. [src: amr_fitness_cost]
- Instead of averaging across all non-antibiotic experiments, test whether AMR costs vary under metal, osmotic and carbon-limitation stresses. [src: amr_fitness_cost]
- Cross-reference the 144 metal resistance genes with fitness data against the `metal_fitness_atlas` project, to test whether genes costly under standard conditions are protective under metal stress. [src: amr_fitness_cost]
- Scale the analysis from 25 FB organisms to all 293K KBase Data Lakehouse genomes by predicting AMR cost from gene-cluster conservation patterns. [src: amr_fitness_cost]

## [[summaries/amr_pangenome_atlas__REPORT|Pan-Bacterial AMR Gene Landscape]]

The six hypotheses involve many tests. The report applied no Bonferroni or false discovery rate (FDR) correction, arguing primary p-values were extreme (many < 1e-100) and correction would not change any conclusion. [src: amr_pangenome_atlas]

The report proposes these next analyses:

- NMDC/MGnify integration, to test whether accessory AMR genes seen in isolate genomes are also prevalent in environmental community DNA. [src: amr_pangenome_atlas]
- Phylogenetic tree distances to estimate AMR gene gain/loss rates and ask whether acquired genes are gained faster than lost. [src: amr_pangenome_atlas]
- Co-localization analysis, to test whether AMR genes cluster in genomic islands or co-localize with mobile element markers such as IS elements and integrons. [src: amr_pangenome_atlas]
- CARD ARO mapping to replace keyword-based mechanism classification (see the mechanism census above). [src: amr_pangenome_atlas]
- Cross-referencing AMR proteins with AlphaFold/PDB structures to identify novel resistance folds. [src: amr_pangenome_atlas]
- An expanded fitness analysis using the full FB-pangenome link table to test AMR fitness costs under antibiotic stress rather than only standard lab media, which would address the lab-media limit on the fitness result above. [src: amr_pangenome_atlas]

The notebook list covers the census, conservation, phylogeny, functional context, environment, fitness cross-reference and synthesis steps. [src: amr_pangenome_atlas]

## [[summaries/amr_strain_variation__REPORT|Within-Species AMR Strain Variation]]

- Environment-ecotype association testing is limited by metadata sparsity. [src: amr_strain_variation]
- The temporal null likely reflects poor collection-date metadata. [src: amr_strain_variation]
- E. coli is absent from the ecotype case studies. [src: amr_strain_variation] ANI extraction was limited to species with <=500 genomes, which also excluded E. coli (15,388 genomes) and K. pneumoniae (14,240 genomes) from the phylogenetic signal analysis. [src: amr_strain_variation]
- The BacDive-approximating classifier covers only 35% of species, against 91% for the NCBI classifier. [src: amr_strain_variation] Both classifiers are approximate, and dedicated metadata curation would improve ecotype analyses. [src: amr_strain_variation]
- The genome collection is heavily biased toward clinical and human-associated isolates, particularly K. pneumoniae, S. aureus and E. coli. Environmental species are underrepresented. [src: amr_strain_variation]
- AMR identification relies on the AMRFinderPlus database and misses novel mechanisms absent from it. [src: amr_strain_variation]
- Next steps proposed by the report:
  - Make UMAP and heatmap case studies with clinical metadata overlays for K. pneumoniae, E. coli, S. aureus, P. aeruginosa, S. enterica and A. baumannii. [src: amr_strain_variation]
  - Develop subsampling strategies for Mantel tests in species with >500 genomes. [src: amr_strain_variation]
  - Obtain curated collection dates through NCBI metadata curation. [src: amr_strain_variation]
  - Map islands to mobile element context: plasmid versus chromosome, integron boundaries and IS elements. [src: amr_strain_variation]
  - Use island co-occurrence structure to predict future co-acquisition, in a PanKA-style approach. [src: amr_strain_variation]
  - Link AMR ecotypes to virulence factor profiles and metabolic pathway variation from other KBase Data Lakehouse analyses. [src: amr_strain_variation]

## [[summaries/annotation_gap_discovery__REPORT|Annotation-Gap Discovery via Phenotype-Fitness-Pangenome-Gapfilling Integration]]

- Validation inserted 23 gene-protein-reaction rules into SBML models for high/medium-confidence EC-matching candidates. [src: annotation_gap_discovery] Gene knockout simulation then showed zero wildtype growth on minimal carbon source media. [src: annotation_gap_discovery] The report calls this an expected limitation, because the models need the gapfilled reactions themselves for growth on those carbon sources. [src: annotation_gap_discovery] The knockout validation was inconclusive, because single-gene knockout analysis is circular in this context. [src: annotation_gap_discovery]
- Draft models from automated RAST annotations contain systematic errors. The 42.5% baseline FBA accuracy is dominated by false positives from overly permissive growth predictions. [src: annotation_gap_discovery]
- Multiple valid gapfill solutions may exist for each false-negative case. The default ModelSEED gapfilling minimizes added reactions without guaranteeing biological optimality. [src: annotation_gap_discovery]
- The report manually mapped 109 Fitness Browser carbon source condition names to ModelSEED compound IDs (identifiers). Mapping errors would produce spurious false negatives. [src: annotation_gap_discovery]
- Gene fitness significance depends on the |fitness| threshold and experiment count. Organisms with fewer carbon source experiments have less statistical power. [src: annotation_gap_discovery]
- GapMind covers ~80 carbon and amino acid pathways rather than full metabolism, so many gapfilled reactions fall outside its coverage. [src: annotation_gap_discovery]
- Twelve of 14 organisms are Proteobacteria, which limits generalizability. [src: annotation_gap_discovery]
- Dark reactions were resolved far less often, so the hardest gaps remain largely open. [src: annotation_gap_discovery]
- Exact GapMind concordance could not be assessed at step level. [src: annotation_gap_discovery]
- 105 pairs (52.2%) remain unresolved. [src: annotation_gap_discovery]

The report proposes these next steps:
- Test the 44 high-confidence gene-reaction assignments by targeted gene knockouts, such as CRISPR interference (CRISPRi), on specific carbon sources. [src: annotation_gap_discovery]
- Extend the pipeline to all 48 Fitness Browser organisms. This would increase statistical power for pangenome co-occurrence analysis and may resolve more gaps through phylogenetic proximity. [src: annotation_gap_discovery]
- Use gapseq instead of RAST/ModelSEED for initial reconstruction. This could reduce false-positive FBA predictions and yield more targeted gapfill cases. [src: annotation_gap_discovery]
- Target the 50 EC-less gapfilled reactions with computational enzyme prediction tools (e.g., DeepEC, CLEAN) and experimental biochemistry. [src: annotation_gap_discovery]
- Extend the approach to microbial communities to identify cross-feeding interactions mediated by annotation-gap reactions. [src: annotation_gap_discovery]
- Apply ICA-based approaches (Borchert et al. 2024) to the fitness data to find functional gene modules that resolve gaps missed by per-gene analysis. [src: annotation_gap_discovery]

## [[summaries/bacdive_metal_validation__REPORT|BacDive Isolation Environment × Metal Tolerance Prediction]]

- The heavy metal group is small. With n=10 versus ~5,000 baseline isolates, the minimum detectable effect at 80% power is approximately d=0.93. [src: bacdive_metal_validation] The observed d=1.00 barely exceeds it. [src: bacdive_metal_validation] The group sits at the detection limit, so its effect size is imprecise. [src: bacdive_metal_validation] A larger heavy metal dataset is needed to estimate it precisely. [src: bacdive_metal_validation]
- RESEARCH_PLAN.md referenced n=31 heavy metal isolates, but only 10 matched pangenome species with scores after the bridge. [src: bacdive_metal_validation]
- Species-level matching is lossy. It failed for 56.6% of strains, primarily because GTDB uses different species boundaries than LPSN/DSMZ. [src: bacdive_metal_validation] Genome accession-based matching (GCA to pangenome genome_id) would improve coverage but requires a Spark query. [src: bacdive_metal_validation]
- BacDive holds culturable, described strains rather than full environmental diversity. Metal-tolerant extremophiles may be under-represented. [src: bacdive_metal_validation]
- The current metabolite_utilization table may miss metal tolerance tests available through the BacDive API (application programming interface), such as MIC data and growth inhibition. [src: bacdive_metal_validation]

Next analyses proposed by the report:
- GCA accession-based matching: query kbase_ke_pangenome.genome to match BacDive GCA accessions directly to pangenome genome_ids, potentially recovering more of the 56.6% unmatched strains. [src: bacdive_metal_validation]
- ENIGMA CORAL integration: cross-reference ENIGMA community data at the Oak Ridge metal-contaminated site for complementary field validation. [src: bacdive_metal_validation]
- Per-metal environment analysis: for metals with sufficient BacDive representation (iron, manganese), test whether specific metal tolerance gene families predict specific contamination environments. [src: bacdive_metal_validation]
- Expanding BacDive metal phenotypes beyond the current table. [src: bacdive_metal_validation]

## [[summaries/bacdive_phenotype_metal_tolerance__REPORT|BacDive Phenotype Signatures of Metal Tolerance]]

- The Gram-stain effect cannot be tested within classes. [src: bacdive_phenotype_metal_tolerance]
- The H₂S effect size rests on only 8 negative controls. [src: bacdive_phenotype_metal_tolerance] With d = -0.87 it is unreliable. [src: bacdive_phenotype_metal_tolerance]
- Metal Fitness Atlas scores are genome-based predictions, not direct measurements. Controlling for `n_metal_clusters` in partial correlations mitigates circularity. The associations remain phenotype-to-genome rather than phenotype-to-phenotype. [src: bacdive_phenotype_metal_tolerance]
- BacDive species-name matching achieves only 38.4% (5,647/27,702 GTDB species). GCA accession matching could recover additional links but was not implemented. [src: bacdive_phenotype_metal_tolerance] The report suggests it could recover 10–30% more species. [src: bacdive_phenotype_metal_tolerance]
- The 12-organism direct validation is underpowered. All Gram-typed organisms are Gram-negative, which prevents within-set testing of the strongest association. [src: bacdive_phenotype_metal_tolerance]
- BacDive testing is biased toward well-studied organisms such as Pseudomonas and E. coli. Poorly studied species have sparse data. [src: bacdive_phenotype_metal_tolerance]
- The Fitness Browser overlap has only Gram-negative organisms among those Gram-typed, so it cannot test H1a within the set. [src: bacdive_phenotype_metal_tolerance] Its urease-typed organisms are all urease-negative. [src: bacdive_phenotype_metal_tolerance]
- The urease and Gram signals are phylogenetically confounded. [src: bacdive_phenotype_metal_tolerance]
- The analysis uses only measured phenotype values. [src: bacdive_phenotype_metal_tolerance] Including BacDive's ML-predicted Gram stain, motility and oxygen tolerance could increase coverage substantially. [src: bacdive_phenotype_metal_tolerance] It would also introduce model-dependent bias. [src: bacdive_phenotype_metal_tolerance]

> **Erratum.** The report gives 38.4% for two different denominators. 37,368 of 97,334 matched strains is 38.4%; 5,647 of 27,702 GTDB species, the figure this sentence uses, is about one fifth, roughly half what the percentage suggests. [src: bacdive_phenotype_metal_tolerance]

### Next analyses the report proposes

- Per-metal phenotype analysis, such as catalase for copper and urease for nickel, instead of composite scores. [src: bacdive_phenotype_metal_tolerance] This would require per-metal scores for the 27K species. [src: bacdive_phenotype_metal_tolerance]
- PGLS (phylogenetic generalized least squares) or phylogenetic principal component analysis (PCA) to remove phylogenetic signal formally before testing phenotype–metal associations. [src: bacdive_phenotype_metal_tolerance]
- Experimental testing of the H₂S to chalcophilic-metal hypothesis with sulfate-reducing bacteria and zinc/copper challenge. [src: bacdive_phenotype_metal_tolerance]
- Per-metal fitness profiling of urease+ versus urease- bacteria from the same class, ideally Gammaproteobacteria, where the pangenome-scale urease effect is near zero. [src: bacdive_phenotype_metal_tolerance] RB-TnSeq (random barcode transposon sequencing) with matched urease+/- strains under nickel versus other metals would directly test nickel-specific tolerance. [src: bacdive_phenotype_metal_tolerance]

## [[summaries/bacillota_b_subsurface_accessory__REPORT|Subsurface Bacillota_B Specialization — What Distinguishes Deep-Clay Lineages from Soil Congeners?]]

- The enrichment test compared 10 anchor genomes with 62 baseline genomes. [src: bacillota_b_subsurface_accessory] Fisher's exact is adequate for large effects, and the report considers the 547 enriched OGs robust. Marginal effects with anchor counts of 3–5 should be treated descriptively, not inferentially. [src: bacillota_b_subsurface_accessory]
- The 10-genome anchor is genus-clumped: 3 BRH-c8a, 2 BRH-c4a, 2 Desulfosporosinus, Desulforudis, Ch130 and 1 other. [src: bacillota_b_subsurface_accessory]
- Genus-level phylogenetic confounding is partly mitigated, not eliminated, because the cohort spans four orders: Desulfotomaculales, Desulfitobacteriales, Ammonifexales and Thermacetogeniales. [src: bacillota_b_subsurface_accessory]
- The anchor is borehole/porewater-dominated by construction, so the comparison cannot test whether rock-attached Bacillota_B differ in gene content. [src: bacillota_b_subsurface_accessory]
- Some enriched OGs sit at the coarse root level. eggNOG has no Bacillota_B-specific tier because Bacillota_B is GTDB-defined while eggNOG uses NCBI taxonomy. [src: bacillota_b_subsurface_accessory]
- The keyword-based category counts miss anaerobic function. The 80–100 of 547 figure is a manual estimate. [src: bacillota_b_subsurface_accessory]
- The clay-project IR correction leaves no significant cohort comparison. The corrected deep cohort has 9 genomes. [src: bacillota_b_subsurface_accessory]
- The Phase 1 IR correction is robust for the multi-heme cytochrome signal. [src: bacillota_b_subsurface_accessory]

Next analyses the report proposes:

- A per-genus H1 analysis would separate genus-specific lineage-marker noise from enriched OGs recurrent across several subsurface-specialist genera, the genuine deep-clay signature. [src: bacillota_b_subsurface_accessory] With n=10 anchor this is at the limit of statistical resolution. More clay-isolated Bacillota_B from BacDive linkage, or future KBase Data Lakehouse pangenome ingests, would improve power. [src: bacillota_b_subsurface_accessory]
- Ask where the extra DNA goes: mobile-element-borne accessory operons (citing the Goff 2024 ORFRC mobilome paper), sporulation regulons or anaerobic-respiration accessories. A COG / KEGG-pathway breakdown of the extra gene fraction would localize the expansion functionally. [src: bacillota_b_subsurface_accessory]
- An LLM-based pass over the eggNOG Description and bakta product text would surface the missed anaerobic-niche signal in the 462-OG "other" bucket for accurate counting per category. [src: bacillota_b_subsurface_accessory]
- Retargeting the NB01–04 pipeline to within-Bacteroidota, within-Pseudomonadota and within-Acidobacteriota deep-clay versus soil comparisons. Each would test whether the H1 functional-category signal generalizes or is Bacillota_B-specific. [src: bacillota_b_subsurface_accessory]

Notebooks cited for this work: 03_og_enrichment, 04_og_annotation, 05_h2_compactness and 06_clay_h3_correction. [src: bacillota_b_subsurface_accessory]

## [[summaries/berdl_data_atlas__REPORT|BERDL Data Atlas — Inventory, Topic Map, and Cross-Reference Synergies]]

- Value-space overlap is established only for UC1. The bridge atlas proves schema compatibility only. [src: berdl_data_atlas]
- UC2–UC5 each need a first sample execution before publication. [src: berdl_data_atlas] The report estimates about 15–30 min of SQL probing each. [src: berdl_data_atlas]
- The realized-use audit is README-based, so per-project tenant breadth is a lower bound. [src: berdl_data_atlas]
- Depth counts use COUNT(*) row totals for most tables. [src: berdl_data_atlas] The atlas does no across-tenant deduplication. [src: berdl_data_atlas] refdata and kbase may hold the same UniProt entries under different cluster indices. [src: berdl_data_atlas]
- The evaluation and lambda tenant-to-agency mappings need verification against program documentation. [src: berdl_data_atlas]
- The report notes that kescience_alphafold.alphafold_entries lacks per-residue pLDDT and structural-feature data. [src: berdl_data_atlas]
- Based on agent memory, the report says NMDC metabolomics, proteomics and lipidomics layers are largely untapped. [src: berdl_data_atlas]
- The report recommends rerunning its inventory scripts at each major ingest milestone. [src: berdl_data_atlas]

## [[summaries/caulobacter_fur_lipida_loss__REPORT|The regulatory and proteomic architecture of Δ*fur*-permitted lipid A loss in *Caulobacter crescentus*]]

- The OM proteome is single-replicate with no per-protein statistics. The lptC2, Pal-Tol, LptD/LptE and CCNA_01217 protein findings need the replicated proteomics scheduled for summer 2026. [src: caulobacter_fur_lipida_loss]
- Single-replicate data cannot say whether canonical Lpt decline means reduced demand or contradicts the shared-component model. [src: caulobacter_fur_lipida_loss]
- The lptC2 protein increase is partly recovery from a prior decrease. [src: caulobacter_fur_lipida_loss]
- The pre-registered ≥10% fitness threshold sat below the 33.25% background rate, a miscalibration that adversarial review caught. [src: caulobacter_fur_lipida_loss]
- Iron-limitation experiments were absent, so the iron-flux arm of H2 was untestable. [src: caulobacter_fur_lipida_loss]
- The report notes that NCBI annotation has its own false negatives, and the bcerS query failed in *C. crescentus*. [src: caulobacter_fur_lipida_loss]
- The proposed participation of iron-uptake machinery in sphingolipid trafficking is not directly demonstrated. [src: caulobacter_fur_lipida_loss]
- Future work named: SigU-induction RNA-seq [src: caulobacter_fur_lipida_loss] and replicated proteomics. [src: caulobacter_fur_lipida_loss]

## [[summaries/cazyme_pangenome_ecology__REPORT|CAZyme Pangenome Ecology — Carbohydrate Metabolism Distribution Across 49K Bacterial Genomes]]

- Sampling effort confounds apparent pangenome openness, so the openness association is weak after controls. [src: cazyme_pangenome_ecology]
- The openness signal is absent in most phyla tested. [src: cazyme_pangenome_ecology]
- The GT/GH interpretations (capsules, biofilms, fiber substrates) are the report's readings, not direct tests. [src: cazyme_pangenome_ecology]
- The genome_cazy table gives only 7 top-level classes (GH, GT, PL, CE, AA, CB, CL), not families. [src: cazyme_pangenome_ecology] Family-level work needs arkinlab_dbcan, which has only 1,161 MGnify genomes, 2.3% of the catalog. [src: cazyme_pangenome_ecology]
- Soil (34%) and marine (23%) dominate the dataset. [src: cazyme_pangenome_ecology] Rare biomes (barley-rhizosphere n=74, zebrafish-fecal n=67) have limited statistical power. [src: cazyme_pangenome_ecology]
- Incomplete MAGs may still undercount absolute CAZyme abundance, despite no systematic isolate–MAG bias within biomes. [src: cazyme_pangenome_ecology]
- Phylogeny was controlled by within-phylum stratification, not formal regression such as PGLS (phylogenetic generalized least squares), which would need a resolved tree for 9,347 species. [src: cazyme_pangenome_ecology]
- The design is cross-sectional: profiles are compared across biomes, not tracked in lineages colonizing new environments. [src: cazyme_pangenome_ecology] Causal direction cannot be established from these data. [src: cazyme_pangenome_ecology]
- Proposed next analyses:
  - Repeat at CAZy family level as arkinlab_dbcan grows. [src: cazyme_pangenome_ecology]
  - Apply PGLS or phylogenetic mixed models with a GTDB species tree. [src: cazyme_pangenome_ecology]
  - Track CAZyme gain and loss across close species in different biomes. [src: cazyme_pangenome_ecology]
  - Cross-reference CAZyme profiles with kescience_fitnessbrowser fitness data. [src: cazyme_pangenome_ecology]
  - Test whether GT/GH predicts biome in a held-out set [src: cazyme_pangenome_ecology] and whether it correlates with EPS production or polysaccharide degradation phenotypes. [src: cazyme_pangenome_ecology]

## [[summaries/cf_formulation_design__REPORT|Rational Design of Protective Microbiome Formulations for Competitive Exclusion of *Pseudomonas aeruginosa* in Cystic Fibrosis Airways]]

- The inhibition model overfits its 142-isolate cohort. [src: cf_formulation_design] The report expects the overlap–inhibition relationship to generalize but warns that absolute R² may differ for under-represented taxa. [src: cf_formulation_design]
- Engraftability is a prevalence proxy. [src: cf_formulation_design]
- Additive scoring is provisional until the full 10-pair matrix is measured. [src: cf_formulation_design]
- Endpoint OD (optical density) data do not capture co-culture metabolic interactions. [src: cf_formulation_design]
- Assays are planktonic, though PA14 in CF lungs grows mainly in biofilms. [src: cf_formulation_design] The report proposes a CFBE (CF bronchial epithelial cell) biofilm challenge, measuring PA14 CFU and biofilm biomass over 48 hours. [src: cf_formulation_design]
- The 22 carbon sources omit mucins, lipids, iron, polyamines and the predicted sugar alcohols. [src: cf_formulation_design] The proposed extended panel tests the 5 core species on N-acetylglucosamine, putrescine/spermidine, iron limitation and pH 6.5. [src: cf_formulation_design]
- In the PROTECT collection, 45% of 651 *P. aeruginosa* genomes are unannotated for T3SS (type III secretion system) effectors because of a gene-name annotation gap. [src: cf_formulation_design]
- Codon usage bias cannot reliably distinguish growth rates between the species, so laboratory growth data remain definitive. [src: cf_formulation_design]

## [[summaries/clay_confined_subsurface__REPORT|Self-Sufficiency, Anaerobic Toolkit, and Cultivation Bias in Clay-Confined Cultured Bacterial Genomes]]

- The IR analysis is withdrawn. The corrected multi-heme detector shows no significant cohort differences. [src: clay_confined_subsurface]
- H3 compartment results were robust to two stricter compartment definitions in sensitivity testing. [src: clay_confined_subsurface]
- The deep anchor cohort (n=9) is power-limited, and only large effects (Cohen's d > 0.7) are reliably detectable in unfiltered comparisons. [src: clay_confined_subsurface]
- Marginal p-values, such as the H1 within-Bacillota_B p=0.07, are treated as descriptive. [src: clay_confined_subsurface]
- The cohort is cultured-only, so conclusions apply to cultivable porewater-cultured deep-clay isolates, not the full Mont Terri / bentonite community. [src: clay_confined_subsurface] CPR / DPANN episymbionts and rock-attached Geobacter / Geothrix lineages are essentially absent. [src: clay_confined_subsurface] The report says MAG-augmented work is necessary to test whether the genuine clay-confined community matches literature predictions. [src: clay_confined_subsurface]
- The compartment field is keyword-inferred from isolation_source strings, and some bentonite or "rock" entries could be porewater or rock-attached. [src: clay_confined_subsurface]
- The self-sufficiency result is read as absence of extreme self-sufficient lineages from the cultured cohort. Those lineages are characteristically uncultivated MAGs (metagenome-assembled genomes) or single-cell genomes. The negative result does not contradict the synthesis in principle. [src: clay_confined_subsurface]
- The 18-pathway GapMind universe has a ceiling, because most cultured organisms reach 17–18/18 regardless of habitat. [src: clay_confined_subsurface] The report proposes a finer metric, such as presence of all standard amino-acid biosynthesis EC (Enzyme Commission) numbers in eggNOG, as a sensitivity check. [src: clay_confined_subsurface]
- eggNOG annotations propagate within ≥90% AAI clusters, so strain-level marker variants, such as a single non-functional dsrA in an otherwise complete operon, may be missed. [src: clay_confined_subsurface]
- Within Bacillota_B, deep-clay GapMind completeness is not significantly different from baseline (16.5 vs 16.8, p=0.07, d=−0.13). The unfiltered deep comparison is also non-significant (16.2/18 vs 16.7/18, p=0.15, d=−0.17). [src: clay_confined_subsurface]
- The Bacillota_B within-phylum comparisons rest on very few deep genomes (5 and 4). [src: clay_confined_subsurface]

### Next analyses the report proposes

- The strongest next step it names is to ingest deep-subsurface MAGs from Mont Terri, Olkiluoto, MX-80 bentonite and Oak Ridge into the pangenome, then re-run the H1/H2/H3 framework with the expanded cohort. This would test whether the self-sufficiency signal (H1) emerges once rock-attached and uncultivated lineages are present. [src: clay_confined_subsurface]
- An exploratory within-Mont-Terri comparison of the BRC-3 porewater and BIC-A1 borehole sub-cohorts, with 5 + 3 genomes per borehole, could test whether the Bagnoud-paradigm SR-rich pattern is borehole-specific or site-wide. [src: clay_confined_subsurface]
- Granite-hosted (Olkiluoto), basalt-hosted (Oak Ridge) and salt-cavern subsurface cohorts in the KBase Data Lakehouse or future ingests could be tested with the same SR/IR marker framework. [src: clay_confined_subsurface]
- For Lakehouse Opalinus genomes that match Bagnoud's MAGs by average nucleotide identity (ANI), a future project could ask whether the observed gene presence corresponds to expression-validated activity. [src: clay_confined_subsurface]
- The report proposes comparing cohort SR/IR marker rates with published rock-attached frequencies as a p-valued cultivation-bias diagnostic for future cohorts. [src: clay_confined_subsurface]

## [[summaries/cofitness_coinheritance__REPORT|Co-fitness and Co-inheritance in Bacterial Pangenomes]]

- Ralstonia UW163 and GMI1000 were excluded from the primary analysis. They have zero Fitness Browser co-fitness data despite being in its organism table. [src: cofitness_coinheritance] Their high phylogenetic diversity and low ANI would likely make them the most informative. [src: cofitness_coinheritance]
- The pairwise effect is small, and the across-organism test is not significant. [src: cofitness_coinheritance]
- Korea's negative delta reflects noise from mostly uncomputable pairs. [src: cofitness_coinheritance]
- The accessory-module advantage is only a trend. [src: cofitness_coinheritance]
- The lack of far-stratum genomes limits phylogenetic separation. [src: cofitness_coinheritance]
- The prevalence ceiling attenuates the pairwise signal. [src: cofitness_coinheritance]

The report proposes these next steps:

- Re-analyze using only pairs where both clusters are auxiliary (<95% prevalence) to maximize presence/absence variance. [src: cofitness_coinheritance]
- Calculate pairwise Pearson correlations from raw genefitness data for Ralstonia and other organisms lacking pre-computed co-fitness. [src: cofitness_coinheritance]
- Resolve the reference genome mapping to enable phylogenetic distance stratification. [src: cofitness_coinheritance]
- Build module co-transfer networks across species and test whether co-fitness predicts cross-module co-inheritance. [src: cofitness_coinheritance]
- Target additional organisms with >30% auxiliary genes and existing co-fitness data. [src: cofitness_coinheritance]

## [[summaries/cog_analysis__REPORT|COG Functional Category Analysis]]

- COG annotations cover about 70% of genes, and unassigned genes may skew distributions. [src: cog_analysis] See [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]].
- Composite multi-letter COG categories are counted once per gene, not split. [src: cog_analysis]
- The analysis uses 32 species, and a larger sample might reveal phylum-specific patterns. [src: cog_analysis]
- eggNOG v6 annotations may differ from original COG assignments. [src: cog_analysis] See [[entities/eggnog-orthologous-groups]].
- The report proposes analysing multiple species for consistent patterns. [src: cog_analysis]
- It proposes comparing COG distributions across taxonomic groups. [src: cog_analysis]
- It proposes investigating COG V (defense) and L (recombination) in detail. [src: cog_analysis]
- It proposes correlating novel-gene functions with environmental metadata to test whether they vary by habitat. [src: cog_analysis]

## [[summaries/comprehensive_metal_ecology__REPORT|Metal-Gene Density Predicts Ecological Niche Breadth in Prokaryotes]]

The report tested whether the metal-gene signal stands apart from housekeeping gene sets and from permutation nulls. It found that the pre-specified negative controls were not nulls, and that a coreness-matched permutation does not single out the metal-gene set. A predictor permutation does separate the metal-gene signal from zero. The evidence comes from named gene-set regressions and permutation tests in one report. [src: comprehensive_metal_ecology]

### Housekeeping controls show a streamlining baseline

The three pre-specified negative controls (ribosomal proteins, amino acid biosynthesis, DNA repair) all showed highly significant negative associations with niche breadth. The report had expected near-zero associations. The report reads this as a pervasive genome-streamlining baseline: specialist genera have smaller genomes, so any conserved, near-universal gene set is denser per Mb. It therefore calls these sets streamlining indicators, not true negative controls. A valid control would need a per-Mb density that does not scale with specialisation. [src: comprehensive_metal_ecology] See also [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists]].

The NB17 housekeeping-control results below each use 1,073 genera. [src: comprehensive_metal_ecology]

| Category | KOs | λ | β | SE | p | Claim |
|---|---|---|---|---|---|---|
| Ribosomal proteins | 52 | 0.791 | −0.029 | 0.00474 | 7.6×10⁻¹⁰ | [src: comprehensive_metal_ecology] |
| Amino acid biosynthesis | 38 | 0.794 | −0.034 | 0.00427 | 9.5×10⁻¹⁵ | [src: comprehensive_metal_ecology] |
| DNA repair | 24 | 0.789 | −0.033 | 0.00476 | 4.0×10⁻¹² | [src: comprehensive_metal_ecology] |

All three controls show the streamlining signature at the same or greater magnitude as the metal-gene set. The report summarises their β range as −0.029 to −0.034. [src: comprehensive_metal_ecology]

### Predictor permutation supports a signal beyond chance

In 1,000 predictor permutations, the null β had mean ≈ 0 and SD = 0.0029. The observed β = −0.0207 lay 7.14 SD below the null mean, with empirical p = 0/1000 (< 0.001). The report interprets this as confirming that the primary signal is not a phylogenetic artefact. [src: comprehensive_metal_ecology]

### Coreness-matched permutation: no metal-specific magnitude

This is a null result that limits the primary finding. The NB20 test used 1,000 KO sets matched on KO count and pan-genome prevalence (coreness) decile distribution. Its null β had median −0.018 (range −0.039 to +0.012). The observed β = −0.021 gave emp_p = 0.298, so 29.8% of null KO sets produced β ≤ −0.021. [src: comprehensive_metal_ecology]

The overall metal-gene association is therefore not distinguishable in magnitude from randomly selected conserved gene sets with equal coreness structure. The report states that the test does not support uniqueness of the metal gene set among conserved gene categories. It calls β = −0.021 not unusual for a conserved gene set of this size and prevalence structure. It reads the overall association as part of the pervasive streamlining landscape, not a metal-specific phenomenon. [src: comprehensive_metal_ecology]

The report says this contextualises the primary result and does not invalidate it. It locates the mechanistically distinctive finding in the internal functional split (its Finding 4). The permutation results are saved in `data/coreness_permutation_results.csv` (emp_p = 0.298). [src: comprehensive_metal_ecology]

### Genome-size attenuation comparison is weak evidence

In NB20 Block 4, the observed 46.7% genome-size attenuation fell within the permuted 95% CI [43.9%, 318.2%], with permuted median 94.9%. The observed attenuation is not inconsistent with the permuted null. The CI is wide, and the report calls the test only weak evidence. [src: comprehensive_metal_ecology]

The report finds five non-metal functional categories that show no association with niche breadth. It uses them as true-negative controls for the metal-gene signal. The evidence is two analyses of the same values: the NB18 functional landscape and a standalone PGLS rerun. Both give the same non-significant results. [src: comprehensive_metal_ecology]

### The five categories

The report says NB18 and three pre-specified named negative controls (NB17) together show which gene categories are immune to the streamlining signal. All five categories have |β| < 0.006 and q > 0.45. The report describes them as variable, inducible or horizontally acquired gene sets. It says they are not constitutively coupled to genome size. [src: comprehensive_metal_ecology]

| Category | KOs | β | q_BH | Report's characterisation |
|---|---|---|---|---|
| ABC transporters (non-metal) | 475 | −0.006 | 0.457 | Inducible; substrate-specific [src: comprehensive_metal_ecology] |
| AMR (beta-lactam) | 112 | −0.004 | 0.505 | HGT-mobile; condition-acquired [src: comprehensive_metal_ecology] |
| Glycan biosynthesis (peptidoglycan) | 73 | +0.001 | 0.767 | Near-universal; niche-independent [src: comprehensive_metal_ecology] |
| Cell motility | 153 | +0.004 | 0.505 | Environment-dependent expression [src: comprehensive_metal_ecology] |
| Two-component systems | 521 | +0.006 | 0.457 | Inducible regulatory network [src: comprehensive_metal_ecology] |

### Standalone PGLS confirmation

The report reran each category as a standalone PGLS against niche breadth. All five are not significant (p > 0.36; |β| < 0.006). The report says these results match the NB18 values exactly. [src: comprehensive_metal_ecology]

| Category | KOs | Genera | β | SE | Raw p | NB18 q (FDR-19) |
|---|---|---|---|---|---|---|
| abc_transporters | 475 | 1,073 | −0.00546 | 0.00628 | 0.385 | 0.457 [src: comprehensive_metal_ecology] |
| amr | 112 | 1,073 | −0.00387 | 0.00546 | 0.478 | 0.505 [src: comprehensive_metal_ecology] |
| glycan_biosyn | 73 | 1,050 | +0.00119 | 0.00402 | 0.767 | 0.767 [src: comprehensive_metal_ecology] |
| cell_motility | 153 | 1,063 | +0.00397 | 0.00545 | 0.466 | 0.505 [src: comprehensive_metal_ecology] |
| two_component | 521 | 1,073 | +0.00592 | 0.00651 | 0.364 | 0.457 [src: comprehensive_metal_ecology] |

The report concludes that these five categories confirm the specificity of the metal-gene signal. It uses them as true-negative controls in sections 3.7 and 4.3 of its manuscript. [src: comprehensive_metal_ecology]

### Resistance and detoxification genes

Metal resistance/detoxification genes (β ≈ 0) are an additional near-null category within the metal-gene set (its Finding 4). They are not one of the five controls above. They share the controls' character: the report describes them as variable, inducible, HGT-mobile gene sets with no constitutive coupling to genome size. [src: comprehensive_metal_ecology]

The report says these genes do not sit between the streamlining baseline and the true null. Its later limitations qualify its earlier wording that the null is precise. The confidence intervals do not exclude small effects. The null indicates no substantial phylogenetically conserved association, not a precise absence of effects. [src: comprehensive_metal_ecology]

- The association is correlational, and causality remains unresolved. [src: comprehensive_metal_ecology]
- Explicit genome-size correction attenuates the association by 46.7% but does not eliminate it. [src: comprehensive_metal_ecology]
- The archaeal sensitivity check with min n = 5 (β = −0.018, p = 0.084) is described as underpowered. [src: comprehensive_metal_ecology]
- The report proposes Australia's relative geological stability as one probable explanation for the near-zero Australia-only result. [src: comprehensive_metal_ecology]
- Fritz & Purvis D is only an indirect proxy for gene-tree/species-tree discordance, and the report lists HGT gene-tree validation as future work. [src: comprehensive_metal_ecology]
- The plasmid enrichment test is underpowered. [src: comprehensive_metal_ecology] The resistance-versus-cofactor comparison was not significant (p = 0.082, n_cofactor = 2). [src: comprehensive_metal_ecology] Five double-signal KOs were absent from the MGnify enrichment data. [src: comprehensive_metal_ecology]
- Six TIER1 KOs missing from the pangenome database limit the per-KO environmental analysis. [src: comprehensive_metal_ecology]
- Ore-deposit cross-references are weak and non-significant (Cu r = 0.34, p = 0.17; n = 18–19 regions). [src: comprehensive_metal_ecology]
- Co-occurrence analyses need partial controls for B_std before the signal can be called independent. [src: comprehensive_metal_ecology]
- An exploratory inverse PGLS (phylogenetic generalized least squares) found that niche range predicts metal-gene density, and the report says this warrants confirmatory pre-registration. [src: comprehensive_metal_ecology]

## [[summaries/conservation_fitness_synthesis__REPORT|Gene Conservation, Fitness, and the Architecture of Bacterial Genomes]]

- The report states that laboratory conditions are an impoverished proxy for nature. [src: conservation_fitness_synthesis] A gene with positive fitness when deleted in rich media may be essential in soil, biofilm, host tissue or other natural conditions. [src: conservation_fitness_synthesis]
- The identities of the 5,526 costly and dispensable genes are open. They may be mobile elements or recently acquired genes on the way out. [src: conservation_fitness_synthesis]
- It is open whether organisms from more variable environments have more core trade-off genes. The report proposes connecting laboratory fitness to AlphaEarth environmental data. [src: conservation_fitness_synthesis]
- It is open whether universally essential gene families exist across all 43 organisms. [src: conservation_fitness_synthesis]
- The co-regulated functions of the 48 accessory modules are unknown. [src: conservation_fitness_synthesis]

## [[summaries/conservation_vs_fitness__REPORT|Conservation vs Fitness -- Linking FB Genes to Pangenome Clusters]]

- The essential-gene definition is an upper bound. Genes without fitness data may lack insertions because they are short, in low-complexity regions or at scaffold edges, not because they are essential. [src: conservation_vs_fitness] Essential genes are also slightly shorter on average, consistent with some transposon insertion bias. [src: conservation_vs_fitness] See [[concepts/limits-of-transposon-based-essentiality-calls]].
- Essentiality from random barcode transposon sequencing (RB-TnSeq) is defined under the library-construction conditions. Genes essential only under stress would be missed. [src: conservation_vs_fitness]
- Clades with only 2 genomes have trivially high core fractions, which reduces core/auxiliary discrimination. [src: conservation_vs_fitness]
- *E. coli* was excluded because its main clade was absent from the pangenome (too many genomes). Keio (E. coli BW25113) mapped to the small s__Escherichia_coli_E clade at only 26.1% coverage. [src: conservation_vs_fitness]
- Phase 2 excluded 10 organisms with <90% DIAMOND coverage, which reduced taxonomic breadth. [src: conservation_vs_fitness]
- The enrichment is modest (median OR 1.56) and significant in only 18 of 33 organisms. [src: conservation_vs_fitness]

Proposed next steps:
- Test whether genes important under specific stress conditions (fitness < -2) show different conservation patterns. [src: conservation_vs_fitness]
- Use FB ortholog data to find essential gene families conserved across species. [src: conservation_vs_fitness]
- Correlate mean fitness effect with core-genome fraction, rather than using only the essential/non-essential split. [src: conservation_vs_fitness]
- Characterize the 3,683 essential-auxiliary genes more deeply, asking whether they compensate for missing core functions. [src: conservation_vs_fitness]

## [[summaries/core_gene_tradeoffs__REPORT|Core Gene Paradox -- Why Are Core Genes More Burdensome?]]

- Lab conditions capture only a fraction of the environmental conditions bacteria face in nature. [src: core_gene_tradeoffs]
- Fitness Browser condition types are biased toward experimental convenience, not ecological relevance. [src: core_gene_tradeoffs]
- Burden (fit > 1) may reflect trade-offs rather than true dispensability. [src: core_gene_tradeoffs]
- The 90% identity threshold for DIAMOND matching may miss rapidly evolving genes. [src: core_gene_tradeoffs]

## [[summaries/costly_dispensable_genes__REPORT|The 5,526 Costly + Dispensable Genes]]

### Caveats

- Burden is defined as max_fit > 1 in any experiment. One experiment can therefore classify a gene as burdensome, so the classification is sensitive to noise in the fitness data. [src: costly_dispensable_genes]
- SEED/KEGG annotations cover only 56-79% of genes, and the unannotated fraction may have different functional profiles. [src: costly_dispensable_genes]
- The pangenome core/auxiliary classification is binary. The fraction of genomes carrying a gene would give more resolution. [src: costly_dispensable_genes]
- The 90% identity DIAMOND threshold for linking Fitness Browser genes to the pangenome may miss recently acquired genes with low sequence similarity. [src: costly_dispensable_genes]
- Ortholog groups come from BBH (bidirectional best hit) across 48 organisms. Genes with orthologs outside this set would be misclassified as orphans. [src: costly_dispensable_genes]
- Condition-specific phenotype data are biased toward lab-testable conditions. [src: costly_dispensable_genes]
- The psRCH2 outlier may be strain-specific. [src: costly_dispensable_genes]

### Proposed next analyses

- Characterize the psRCH2 outlier: is it a recent phage invasion, IS element expansion, or genomic island acquisition? [src: costly_dispensable_genes]
- Test whether the genes cluster in genomic islands, near tRNA genes, or at scaffold edges, which are hallmarks of HGT. [src: costly_dispensable_genes]
- Track the genes across multiple sequenced strains and close relatives to test whether they are being lost over evolutionary time. [src: costly_dispensable_genes]
- Use ENIGMA CORAL community composition data to test whether organisms with more costly+dispensable genes co-occur with organisms that could supply the lost functions. [src: costly_dispensable_genes]
- Replace binary core/accessory status with the fraction of species genomes carrying each gene cluster, to separate "almost core" from "rare accessory" genes. [src: costly_dispensable_genes]

## [[summaries/counter_ion_effects__REPORT|Counter Ion Effects on Metal Fitness Measurements]]

The SynE outlier is addressed by the exclusion analysis above. The psRCH2 salt comparison is confounded by oxygen status, and it is the only within-metal counter-ion comparison. The cadmium (n=92) and iron (n=9) corrected deltas, each from one organism, are statistically unreliable. Manganese (n=30, 1 org) is low-powered, though its 100% core result is robust by ceiling effect. Several per-metal overlaps rest on one organism, with no cross-organism replication. [src: counter_ion_effects]

- NaCl delivers Na⁺ as well as Cl⁻, so its profile includes sodium toxicity and osmotic effects. The report proposes KCl or choline chloride as more specific chloride controls. [src: counter_ion_effects]
- The 39.8% overlap depends on the NaCl-importance threshold (fit < -1 or n_sick ≥ 1). Stricter thresholds would reduce it and more permissive ones would increase it. [src: counter_ion_effects]
- Putative essential genes (~14.3% of protein-coding genes) lack insertions and are absent from both datasets. They are 82% core, and excluding them affects original and corrected analyses equally. [src: counter_ion_effects]
- The shared-stress versus metal-specific classification was not formally tested for functional enrichment by hypergeometric tests, and the SEED annotation comparison is descriptive. [src: counter_ion_effects]
- H1d, on chloride versus oxyanion functional profiles, was dropped and not tested. [src: counter_ion_effects]

### Follow-up proposed by the report

- Use COG (clusters of orthologous groups), KEGG and PFAM annotations to test whether shared-stress genes are enriched for envelope/transport functions and metal-specific genes for metal-binding/efflux. [src: counter_ion_effects]
- Compare metal–choline chloride overlap with metal–NaCl overlap to separate chloride from osmotic confounding; several Fitness Browser organisms have choline chloride experiments. [src: counter_ion_effects]
- Apply the metal–NaCl overlap analysis to ICA (independent component analysis) modules from the fitness_modules project, asking whether metal-responsive modules overlap NaCl-responsive ones. [src: counter_ion_effects]
- Use the classification to refine the Atlas result on condition-specific metal genes. [src: counter_ion_effects]
- Run RB-TnSeq with matched metal chloride and sulfate concentrations in a single organism under identical growth conditions, which the report calls the most impactful follow-up because it removes the aerobic/anaerobic confound of the psRCH2 comparison. [src: counter_ion_effects]
- Specific proposed pairs: CuCl₂ 0.5 mM versus CuSO₄ 0.5 mM in MR-1 or DvH, since copper is the most-tested metal and both salts are available [src: counter_ion_effects]; ZnCl₂ 0.2 mM versus ZnSO₄ 0.2 mM in MR-1, adding chloride to the already-tested sulfate form to test the null directly [src: counter_ion_effects]; and CoCl₂ 0.1 mM versus CoSO₄ 0.1 mM in DvH, since cobalt has the highest Cl⁻ load in current data. [src: counter_ion_effects]
- Run NaCl dose-response experiments at 0.1, 1, 10, 100 and 500 mM in DvH to allow dose-matching between NaCl stress and effective Cl⁻ from metal salts. [src: counter_ion_effects]

## [[summaries/discoveries|Discoveries Log]]

- N17 comes from ibd_phage_targeting, and the adversarial-review recommendations appear in the log's meta entries. [src: discoveries]
- Some explanations are the report's own proposals. One example is that Ruminococcaceae loss inflates C. scindens abundance. [src: discoveries]
- Module-based predictions mean involvement in a process and do not assign a specific KO. [src: discoveries] ICA modules cover only non-essential genes. [src: discoveries]
- The log's falsifiability rule of "≤ 5 categories of 7" would pass under random allocation. [src: discoveries] A plan inherited "4-substudy meta-viable" without re-verification. [src: discoveries]
- Family-wise correction belongs on real hypothesis families, not on methodology revisions. [src: discoveries]

## [[summaries/ecotype_analysis__REPORT|Ecotype Correlation Analysis]]

- AlphaEarth embeddings have only 28.4% genome coverage, which limits the environmental signal. [src: ecotype_analysis]
- Geographic coordinates from NCBI metadata are often missing or imprecise, which reduces the quality of environmental associations. [src: ecotype_analysis]
- Host-associated organisms have less meaningful latitude and longitude, because the coordinates reflect the collection site rather than the organism's microenvironment. [src: ecotype_analysis]
- Partial correlations assume linear relationships between distance matrices and may miss nonlinear ecological effects. [src: ecotype_analysis]

The report proposes three next analyses:

- Test whether specific COG (clusters of orthologous groups) categories, such as V-Defense and L-Mobile, show stronger environment effects. [src: ecotype_analysis]
- Try alternative embedding distance metrics, or use environmental metadata directly. [src: ecotype_analysis]
- For species with identified ecotypes, compare gene content between ecotype clusters. [src: ecotype_analysis]

## [[summaries/ecotype_env_reanalysis__REPORT|Ecotype Reanalysis — Environmental vs Human-Associated Species]]

- **No downsampling:** The median partial correlation across all 183 species was 0.081, against 0.003 in the original. [src: ecotype_env_reanalysis] This 27x difference makes absolute values not comparable with the original, but the group comparison stays valid because both groups use the same method. [src: ecotype_env_reanalysis] Larger samples detect weaker correlations, and omitting downsampling changes distance distributions. [src: ecotype_env_reanalysis]
- **NaN exclusion:** Of 30 species with NaN (not a number) partial correlations, rates were 10/47 = 21% for environmental, 13/66 = 20% for Mixed/Other and 7/100 = 7% for human-associated. [src: ecotype_env_reanalysis] The report says this would bias toward a stronger environmental signal, opposite to what was observed, so correcting it would only strengthen the null. [src: ecotype_env_reanalysis]
- **Klebsiella pneumoniae:** This major clinical species was excluded because gene cluster extraction exceeded Spark's maxResultSize. [src: ecotype_env_reanalysis] See [[entities/klebsiella-pneumoniae]].
- **Majority vote:** A species with 51% gut genomes counts as human-associated. The continuous Spearman analysis addresses this and confirms the null. [src: ecotype_env_reanalysis]
- **Proposed next steps:** Compare downsampled and full-genome extraction to explain the 27x gap. [src: ecotype_env_reanalysis] Test specific gene subsets, since environment may act on functional categories such as transport and secondary metabolism rather than whole-genome Jaccard distance. [src: ecotype_env_reanalysis] Repeat with ENVO (Environment Ontology) terms from env_broad_scale. [src: ecotype_env_reanalysis] Add genome count as a covariate, since species with more genomes may have inflated correlations. [src: ecotype_env_reanalysis]

## [[summaries/ecotype_functional_differentiation__REPORT|Ecotype Functional Differentiation]]

Two sampled species experienced transient Spark S3 read errors. Separately, one species, Limisoma sp., had too little structure for valid clustering. Spark query times varied from 94s to 1642s per species during heavy cluster usage, and 2 species were lost to S3 read errors. The moderate silhouette scores mean the ecotypes overlap and are not discrete. The significance-rate advantage of adaptive over housekeeping categories is modest, so H1 is only partly supported. [src: ecotype_functional_differentiation]

- Sample: 12 species were retained from 15 sampled (80%), out of 456 eligible. The pangenome-size-stratified sample may not capture phylogenetic or ecological breadth. [src: ecotype_functional_differentiation]
- Clustering: KMeans was used because HDBSCAN was unavailable on the cluster. [src: ecotype_functional_differentiation] KMeans assumes spherical clusters and needs a prespecified k (searched 2-6), whereas HDBSCAN would better handle variable-density subpopulations. [src: ecotype_functional_differentiation]
- Annotation: only ~38% of gene clusters have COG annotations. [src: ecotype_functional_differentiation] The 62% without annotations may contain ecotype-specific adaptive genes in poorly characterized categories, potentially biasing results toward well-annotated housekeeping functions. [src: ecotype_functional_differentiation]
- Phylogeny: gene-content ecotypes may reflect within-species phylogenetic substructure, not ecological specialization. Without within-species phylogenetic controls, the report cannot distinguish adaptive ecotypes from demographic subpopulations. [src: ecotype_functional_differentiation]
- Effect size: the largest mean effects (S: 0.039, L: 0.034) are ~3-4 percentage point differences in COG category proportions. They are statistically significant because of large sample sizes, but biologically modest. [src: ecotype_functional_differentiation]

Next analyses proposed by the report:

- Scale to all 456 eligible species, using off-peak execution or optimized queries, since Spark load constrained the sample of 15. [src: ecotype_functional_differentiation]
- Overlay core-genome phylogenetic trees on ecotype assignments to separate ecological adaptation from demographic substructure. [src: ecotype_functional_differentiation]
- Characterize S (unknown function) genes with AlphaFold structure prediction or domain analysis, to test for cryptic defense, transport or regulatory functions. [src: ecotype_functional_differentiation]
- For species with soil, host-associated or aquatic habitat metadata, test whether ecotype-defining COG categories correlate with environmental source. [src: ecotype_functional_differentiation]
- Re-run clustering with HDBSCAN, if available, to assess how sensitive ecotype definitions are to clustering method. [src: ecotype_functional_differentiation]

## [[summaries/enigma_carbon_census_1__REPORT|ENIGMA Carbon Census — A Tiered Knowledge Census of 83 Enrichment Compounds]]

- "Organism-dark" means not linkable through the queried resources, not unknown to science. The report expects a literature/PaperBLAST pass to reclassify some dark compounds. [src: enigma_carbon_census_1]
- The 6 biosynthesis-known dark compounds should be triaged against MIBiG and the biosynthetic literature before discovery enrichment. MIBiG was not queried. [src: enigma_carbon_census_1]
- The committed census tables still list xanthine, because they predate the corrected carbon allowlist and were not regenerated. [src: enigma_carbon_census_1]
- Soil-versus-freshwater p/q-values are exploratory and uncalibrated. Rank tests treat non-independent metagenomes as independent, and all 83 genera reach q<0.05. Only direction and rank are trusted. [src: enigma_carbon_census_1]
- The NMDC denominator is the 3825 taxonomy-bearing covstats files. Using the ~6700 lookup rows deflates relative abundances by ~1.75×. [src: enigma_carbon_census_1]
- The report ranks the 74 dark compounds by why they are dark (Key Findings 9, NB09 Part 4). What it proposes as open work is to prioritize them as discovery-mode enrichment targets according to that reason, triaging by bucket. [src: enigma_carbon_census_1]

## [[summaries/enigma_contamination_functional_potential__REPORT|Contamination Gradient vs Functional Potential in ENIGMA Communities]]

Coverage-aware models raise the effective rows at fraction level. Species-proxy high-coverage tests are underpowered (n=1). Species-proxy mode retained too little coverage for a high-coverage test. The positive adjusted associations are exploratory. Most have FDR q above 0.05, and the within-fraction tests did not reproduce them. Exploratory sensitivity-model significance is concentrated in defense and depends on coverage/covariate specification. Broader effects across outcomes are not established. The stress-score result (p = 0.0407) is a single exploratory exception among mostly null outcomes. The report suggests that finer taxonomic resolution does not yet strengthen inference. [src: enigma_contamination_functional_potential]

Other limits the report states:
- The ENIGMA taxonomy table ddt_brick0000454 gives labels only through Genus, so true species-level bridge testing is not possible in this slice. [src: enigma_contamination_functional_potential]
- Genus-level mapping may mask strain-level adaptation. [src: enigma_contamination_functional_potential]
- 862/1,392 observed genera were unmapped to the current pangenome bridge. [src: enigma_contamination_functional_potential]
- COG-fraction proxies are coarse summaries, not curated resistance pathways. [src: enigma_contamination_functional_potential]
- The bridge and annotation stack depends on GTDB and eggNOG conventions, and at genus level broad COG-style signals can dilute pathway-specific metal-response effects. [src: enigma_contamination_functional_potential]
- Site structure is represented by coarse location_prefix effects, not full hierarchical or random-effects modeling. [src: enigma_contamination_functional_potential]

Next analyses the report proposes:
1. Replace COG-fraction proxies with curated metal-stress gene sets and pathway-level summaries. [src: enigma_contamination_functional_potential]
2. Increase taxonomic resolution (species/strain-level bridge from metagenomic or higher-resolution ENIGMA taxonomy) and quantify gains over genus and species-proxy modes. [src: enigma_contamination_functional_potential]
3. Fit adjusted models with explicit depth, location cluster and sampling date covariates and compositional modeling controls. [src: enigma_contamination_functional_potential]
4. Investigate the contribution of unmapped genera to contamination gradients and bridge expansion opportunities. [src: enigma_contamination_functional_potential]
5. Add mixed-effects or hierarchical site models with well/location-level random effects to test whether defense associations persist under richer structure control. [src: enigma_contamination_functional_potential]

## [[summaries/enigma_sso_asv_ecology__REPORT|SSO Subsurface Community Ecology — Spatial Structure, Functional Gradients, and Hydrogeological Drivers]]

- Distance-decay is significant (ρ = 0.323, p = 0.029), while the Procrustes grid correspondence (p = 0.080) and east-west alignment (p = 0.092) are marginal. [src: enigma_sso_asv_ecology]
- Genus-level functional inference covers 21% of the data, so the process map rests on partial coverage. [src: enigma_sso_asv_ecology] The report puts this as 21% of total reads (65 of 1,038 genera), which makes process abundances lower bounds. [src: enigma_sso_asv_ecology]
- Functional inference relies on literature-based trait assignments, and class-level trait scores are consensus estimates. [src: enigma_sso_asv_ecology]
- Species-level classification is ~0%, and genus-level classification covers only 44% of sediment reads. [src: enigma_sso_asv_ecology]
- The plume corridor, plume model and redox-ladder reading are the report's interpretations of the patterns. [src: enigma_sso_asv_ecology]
- SSO geochemistry (221 sample tubes registered in CORAL) has not been loaded, so the plume model awaits geochemical confirmation. [src: enigma_sso_asv_ecology] The M5 mixing-zone prediction awaits the same validation. [src: enigma_sso_asv_ecology]
- The largest-dissimilarity pair is given as U3–L9 in one place and U3–M4 in another. [src: enigma_sso_asv_ecology]
- Sediment cores were collected once per well (Feb-Mar 2023), with no within-well temporal replication. [src: enigma_sso_asv_ecology] One core sampling event cannot show temporal plume dynamics or community response. [src: enigma_sso_asv_ecology]
- Sediment cores (Feb-Mar 2023) and groundwater (Sep 2024) were collected 18 months apart, so seasonal or plume dynamics could confound the comparison. [src: enigma_sso_asv_ecology]
- Groundwater ASV data exist for only 5 of 9 wells, missing M5 and U3. [src: enigma_sso_asv_ecology]
- The temporal result covers only a 9-day window at 5 wells. Depth (p = 0.430) and date (p = 0.998) were not significant there. [src: enigma_sso_asv_ecology]
- The zone counts in the depth description (VZ 33, VSZ 25, SZ1 54, SZ2 45) are given for 37 samples as the report writes them. [src: enigma_sso_asv_ecology]

The report proposes these next steps:

- Load the 221 registered geochemistry samples (metals, IC/TOC, isotopes, NH₃/NO₂) into CORAL to correlate community composition directly with environmental measurements and validate or refute the plume model. [src: enigma_sso_asv_ecology]
- Extract the pump test ASV data (Brick 460-462, wells L8/M5/U2) as a third temporal snapshot (Mar 2024) to test the M5 denitrification hotspot prediction and add temporal resolution. [src: enigma_sso_asv_ecology]
- Use the 16S sequences in Bricks 457/460/477 for weighted UniFrac, which may be more sensitive to plume effects than Bray-Curtis on ASV counts. [src: enigma_sso_asv_ecology]
- Run shotgun metagenomics at the same spatial resolution to confirm functional inferences now based on taxonomy-to-trait mapping and to capture the 56% of reads without genus-level classification. [src: enigma_sso_asv_ecology]
- Repeat 16S profiling across seasons and plume dynamics to reveal whether community structure tracks plume fluctuations in real time. [src: enigma_sso_asv_ecology]

## [[summaries/env_embedding_explorer__REPORT|AlphaEarth Embeddings, Geography & Environment Explorer]]

- AlphaEarth coverage is only 28.4% of all genomes and is biased toward genomes with valid lat/lon metadata. [src: env_embedding_explorer]
- The 38% clinical/human bias in this subset may not represent the overall NCBI or pangenome population. [src: env_embedding_explorer]
- The report calls the coordinate heuristic a rough first pass. It recommends checking whether genomes at each location share a homogeneous isolation source (a real site) or have diverse unrelated sources (an institution). [src: env_embedding_explorer] The heuristic is crude and flags legitimate sites such as Rifle and Saanich Inlet. [src: env_embedding_explorer]
- The taxonomic clustering in the UMAP is partly confounded with environment. [src: env_embedding_explorer] UMAP is a non-linear projection whose clusters depend on n_neighbors and min_dist and may not reflect true high-dimensional topology. [src: env_embedding_explorer]
- DBSCAN eps=0.5 produced 320 clusters, likely too fine-grained. Coarser clustering may better match environment categories. [src: env_embedding_explorer]
- The keyword environment mapping leaves 17% Other and 12.5% Unknown. [src: env_embedding_explorer] Keyword matching misses site-specific labels and non-English terms. [src: env_embedding_explorer]
- The ENVO field covers only 42% of genomes. [src: env_embedding_explorer]
- 3,838 genomes have NaN in at least one embedding dimension. [src: env_embedding_explorer] The cause of the 4.6% NaN values is unknown, possibly missing satellite imagery. [src: env_embedding_explorer]
- The report attributes its key exploratory analyses to notebook 02_interactive_exploration.ipynb. [src: env_embedding_explorer]

Next analyses the report proposes:
- Refine coordinate QC using isolation_source homogeneity at each location instead of raw genome/species counts. [src: env_embedding_explorer]
- Reduce "Other" by adding keywords for clinical body sites (cerebrospinal fluid, lung, throat), underground labs (Aspo, Olkiluoto) and generic water sources, with env_broad_scale as fallback. [src: env_embedding_explorer]
- Re-run ecotype analysis on environmental-only samples, where phylogeny's dominance may be stronger because embeddings carry more geographic signal. [src: env_embedding_explorer]
- Correlate A00–A63 with latitude, temperature, precipitation, NDVI or land cover to learn what each dimension encodes. [src: env_embedding_explorer]
- Compare ENVO-based classification with keyword harmonization for genomes with env_broad_scale. [src: env_embedding_explorer]
- Test whether environmental samples with similar embeddings share more accessory genes after controlling for phylogeny. [src: env_embedding_explorer]

## [[summaries/essential_genome__REPORT|The Pan-Bacterial Essential Genome]]

### Caveats

- The essential gene definition is an upper bound. Genes without transposon insertions may lack them because of small size, AT-rich sequence or scaffold edge effects, not true essentiality. [src: essential_genome]
- BBH orthology is conservative. It misses paralogs, gene fusions and distant homologs, so some orphan essentials may have undetected diverged orthologs. [src: essential_genome]
- Connected components of the BBH graph can over-merge unrelated genes into one ortholog group through transitive connections, particularly for multi-domain proteins. [src: essential_genome]
- RB-TnSeq essentiality is defined under library construction conditions, typically rich media. Genes essential only under stress are missed. [src: essential_genome]
- The 48 organisms are biased toward culturable Proteobacteria. Uncultured lineages, Actinobacteria and Firmicutes are underrepresented. [src: essential_genome]
- Module-transfer predictions are indirect. They derive from non-essential orthologs in other organisms, and the essential gene's function may have diverged. [src: essential_genome]

### Proposed next analyses

- Characterize the 7,084 orphan essentials: whether they sit on mobile elements, were recently acquired, evolve rapidly, and which functional categories they represent. [src: essential_genome]
- Test the 1,382 module-transfer predictions by CRISPRi (CRISPR interference) knockdown under conditions predicted by module context. [src: essential_genome]
- For variably essential families, test whether essentiality correlates with metabolic pathway completeness, such as essentiality only when an alternative pathway is absent. [src: essential_genome]
- Rerun the analysis as FB adds organisms, to test whether the 15 pan-essential families remain universal. [src: essential_genome]
- Cross-reference the Database of Essential Genes to find families essential in organisms outside FB. [src: essential_genome]

## [[summaries/essential_metabolome__REPORT|GapMind Pathway Analysis Across Essential Gene Organisms]]

- Coverage limits the work to a pilot of 7 organisms, not the intended 45 FB organisms with essential gene data. [src: essential_metabolome]
- Coverage is unknown for the remaining 38 FB organisms. [src: essential_metabolome]
- The sample has limited phylogenetic diversity, mostly Proteobacteria plus 1 Deltaproteobacterium. [src: essential_metabolome]
- The results cannot be generalized to a pan-bacterial scale. [src: essential_metabolome]
- GapMind predictions are computational, not experimental. [src: essential_metabolome]
- Using complete and likely_complete categories may miss partial pathways. [src: essential_metabolome]
- GapMind may miss organisms with divergent metabolic genes. [src: essential_metabolome]
- Non-canonical or poorly characterized pathways are not detected. [src: essential_metabolome]
- The RB-TnSeq (random barcode transposon sequencing) experiments behind the essential gene data used rich media. [src: essential_metabolome]
- Nutrient supplementation may make biosynthetic genes appear non-essential. [src: essential_metabolome]
- The report cannot distinguish genes essential for biosynthesis from those essential for viability. [src: essential_metabolome]

Next analyses the report proposes:
- A literature review of whether D. vulgaris serine auxotrophy has been documented experimentally. [src: essential_metabolome]
- Checking lower-confidence GapMind predictions for a D. vulgaris serine pathway with "steps_missing" status. [src: essential_metabolome]
- Expanding the FB organism mapping to increase the sample size. [src: essential_metabolome]
- An eggNOG pathway analysis using Enzyme Commission (EC) annotations mapped to KEGG pathways for all 45 FB organisms, including E. coli. [src: essential_metabolome]
- A hybrid approach combining pathway-level GapMind analysis with gene-level eggNOG analysis for comprehensive coverage. [src: essential_metabolome]
- Mapping essential genes directly to metabolic pathways rather than relying on GapMind. [src: essential_metabolome]

The report also leaves open three questions:
- Are pathways predicted complete actually essential for viability? [src: essential_metabolome]
- Which pathways are essential only under specific growth conditions? [src: essential_metabolome]
- Do pathway gaps cluster by phylogeny or ecology? [src: essential_metabolome]

## [[summaries/euk_in_prok_correlates__REPORT|Metadata Correlates of Eukaryotic Contamination in NMDC Prokaryote-Targeted Metagenomes]]

- The cross-study environment and depth associations are confounded by study/batch. [src: euk_in_prok_correlates]
- The report recommends that any cross-collection metadata-correlate analysis control for study/batch, for example with GroupKFold by study or within-study contrasts. Otherwise it will over-claim. [src: euk_in_prok_correlates]
- NMDC read-based taxonomy spans only ~9 studies, with one soil study ≈43% of runs, so the cross-study generalization test is under-powered. [src: euk_in_prok_correlates] The data-landscape scan found no on-system source with per-sample eukaryotic read fraction across many studies: MGnify here is a MAG (metagenome assembled genomes) catalog, SPIRE/GEM/Tara are MAG collections, and EMP (Earth Microbiome Project) is 16S. [src: euk_in_prok_correlates]
- The within-study result is demonstrated for one soil study only and may not extend to aquatic or host-associated collections. [src: euk_in_prok_correlates] Even within that study, env_local_scale and geography may track sampling-campaign sub-batches, so the control is the best available, not randomized. [src: euk_in_prok_correlates]
- NMDC does not populate DNA-extraction kit, size fractionation/filtration, host-depletion method or library-prep fields, so wet-lab factors cannot be tested. [src: euk_in_prok_correlates] Processing booleans in biosample_to_workflow_run are near-constant, with has_filtration all false. [src: euk_in_prok_correlates] Host depletion and extraction kit, the strongest literature levers, remain in the unmeasured residual. [src: euk_in_prok_correlates]
- Only GOTTCHA2 yields a usable eukaryotic fraction. [src: euk_in_prok_correlates] Its values are database-dependent and should be read as relative/ordinal, not calibrated absolute contamination. [src: euk_in_prok_correlates]
- 1,067 of 2,759 runs pool multiple biosamples and inherit metadata from a single representative biosample (MIN(biosample_id)). [src: euk_in_prok_correlates] Differing local metadata among pooled biosamples adds label noise, a conservative bias that can only weaken associations, not manufacture them. [src: euk_in_prok_correlates]

Next analyses the report proposes:
- Break the batch confound with a many-study raw-read resource such as the SPF corpus (136K metagenomes / thousands of studies), or compute eukaryotic fraction across a broader collection, to allow a properly powered cross-study analysis. [src: euk_in_prok_correlates]
- Extend the within-study design to aquatic and plant-associated NMDC studies, testing whether the vegetation/geography effect generalizes beyond soil [src: euk_in_prok_correlates] and whether the algal-plastid versus root-fungal source split holds within batch-controlled cohorts. [src: euk_in_prok_correlates]
- Acquire wet-lab metadata (extraction kit, host-depletion method, size fraction) to test the literature levers NMDC omits. [src: euk_in_prok_correlates]
- Calibrate GOTTCHA2 eukaryotic fraction absolutely against a spike-in or SPF estimate, moving from ordinal to calibrated estimates. [src: euk_in_prok_correlates]

## [[summaries/field_vs_lab_fitness__REPORT|Field vs Lab Gene Importance in *Desulfovibrio vulgaris* Hildenborough]]

- Essential genes are excluded because they lack fitness data. [src: field_vs_lab_fitness] Including them would raise the overall baseline slightly but would not change condition-class comparisons, which use only non-essential genes. [src: field_vs_lab_fitness]
- The heavy-metals and lab-antibiotic trends are not significant. [src: field_vs_lab_fitness]
- The lab-antibiotic dip at -2 reflects a small sample. [src: field_vs_lab_fitness]
- The field-specific versus lab-specific difference is not significant, and the small gene sets (n=50-52) limit statistical power for this key comparison. [src: field_vs_lab_fitness]
- Module conservation does not track field activity. [src: field_vs_lab_fitness]
- Only one organism (DvH) was studied, which limits generalizability, particularly to organisms with larger accessory genomes. [src: field_vs_lab_fitness]
- The *Nitratidesulfovibrio vulgaris* pangenome has relatively few genomes. This gives a coarse core/auxiliary classification and a high baseline core fraction (76.3%) that compresses effect sizes. [src: field_vs_lab_fitness]
- Condition classification relies on manual mapping of `condition_1` labels, and edge cases such as zinc sulfate as metal versus sulfate source needed subjective judgment. [src: field_vs_lab_fitness]
- Gene length is confounded with fitness measurement quality (short genes get fewer insertions) and with core status (core genes tend to be longer). [src: field_vs_lab_fitness]
- Field and lab fitness effects are correlated (r ~ 0.7), so most genes impaired in one context are impaired in the other. [src: field_vs_lab_fitness]
- ENIGMA CORAL cannot supply DvH gene-level fitness data. Its field geochemistry and community data are flagged only for future analyses. [src: field_vs_lab_fitness]

The report proposes these next analyses:

- Apply the field versus lab classification to other ENIGMA organisms with Fitness Browser data, such as *Pseudomonas* FW300 strains, to test whether the pattern generalizes. [src: field_vs_lab_fitness]
- Replace binary core/auxiliary status with the fraction of genomes carrying a gene cluster, to increase statistical power. [src: field_vs_lab_fitness]
- Use the 213K ASVs and 4,346 field samples in ENIGMA CORAL to test whether *Desulfovibrio* abundance at Oak Ridge sites correlates with geochemistry conditions tested in the Fitness Browser. [src: field_vs_lab_fitness]
- Examine whether accessory antibiotic and heavy-metal resistance genes are on mobile elements, recently acquired, or shared with co-occurring Oak Ridge species. [src: field_vs_lab_fitness]
- Use continuous fitness scores, such as mean or minimum fitness per condition class, instead of binary important/not-important status in logistic regression. [src: field_vs_lab_fitness]

## [[summaries/fitness_effects_conservation__REPORT|Fitness Effects vs Conservation -- Quantitative Analysis]]

- The 16pp gradient is statistically robust, but conservation is only weakly predicted by fitness importance. [src: fitness_effects_conservation]
- Lab conditions are biased toward rich media and standard stresses, and many ecological niches are unrepresented. [src: fitness_effects_conservation]
- Fitness measurements come from single-gene knockouts and do not capture epistatic interactions. [src: fitness_effects_conservation]
- The Fitness Browser covers 43 bacteria, primarily Proteobacteria, which limits generalizability. [src: fitness_effects_conservation]
- Singleton or novel genes may lack fitness data because of poor transposon coverage rather than true neutrality. [src: fitness_effects_conservation]

## [[summaries/fitness_modules__REPORT|Pan-bacterial Fitness Modules via Independent Component Analysis]]

- Organisms with fewer than ~100 experiments produce weaker modules. Caulo, with 198 experiments, showed only 2.9x correlation enrichment. [src: fitness_modules]
- The component cap of 40% of experiments is necessary to avoid FastICA convergence failures. It may miss some modules in low-experiment organisms. [src: fitness_modules]
- The strict-precision limits of Module-ICA are described under the benchmark above. [src: fitness_modules]

The report proposes these next steps:

- Extend to additional organisms as new RB-TnSeq datasets become available. [src: fitness_modules]
- Integrate module predictions with core, auxiliary and singleton pangenome gene classifications. [src: fitness_modules]
- Test which modules are enriched in accessory genes. [src: fitness_modules]
- Develop a web interface for browsing module families and function predictions. [src: fitness_modules]

## [[summaries/functional_dark_matter__REPORT|Functional Dark Matter — Experimentally Prioritized Novel Genetic Systems]]

- Sparse environmental metadata limits the biogeographic tests: AlphaEarth embeddings cover only 28% of genomes (83K/293K). [src: functional_dark_matter]
- Equivalent null controls were not run for the biogeographic and lab–field analyses. [src: functional_dark_matter]
- The NMDC signal is inflated by compositional coupling. [src: functional_dark_matter] The high abiotic correlation rate likely reflects abundant, ubiquitous carrier genera. [src: functional_dark_matter]
- Organisms tested under more conditions, such as MR-1 with 121, are biased toward higher scores. [src: functional_dark_matter]
- Synteny uses a 5-gene window within the 48 FB genomes, and conservation scores are lower bounds. [src: functional_dark_matter] Fusion detection and regulatory-element analysis are missing. [src: functional_dark_matter]
- GapMind results are not gene-to-step assignments. Full validation would need AlphaFold structure prediction or experimental enzymology. [src: functional_dark_matter]
- Proposed next step: structure-based function prediction for the 4,273 T1 Void genes, which lack all evidence. [src: functional_dark_matter]

## [[summaries/fw300_metabolic_consistency__REPORT|Metabolic Consistency of Pseudomonas FW300-N2E3 Across Four KBase Data Lakehouse Databases]]

- Only 21 of 58 metabolites were testable, and 37 (64%) were seen only in WoM. [src: fw300_metabolic_consistency] Only 3 had four-way coverage, and the untested 64% may hold additional discordances. [src: fw300_metabolic_consistency]
- The high concordance is largely structural, because FB and GapMind always agree with WoM production. [src: fw300_metabolic_consistency]
- Only tryptophan is a high-confidence discordance. Lysine rests on n=3, and glycine on a single strain. [src: fw300_metabolic_consistency]
- The two approximate FB matches are base-to-nucleoside mappings. Removing them changed the result negligibly. [src: fw300_metabolic_consistency]
- WoM used R2A rich medium, whereas FB used minimal medium with single C/N sources, so some WoM metabolites may be produced only on rich media. [src: fw300_metabolic_consistency]
- The planned NB04 mapping of fitness genes to GapMind pathway steps was deferred. It would strengthen the mechanistic reading of the tryptophan overflow hypothesis. [src: fw300_metabolic_consistency]

The report proposes these next analyses:

- Pathway-level analysis (NB04) to decide whether tryptophan fitness genes are biosynthetic, catabolic or regulatory, which would separate overflow metabolism from active catabolism. [src: fw300_metabolic_consistency]
- Repeating the analysis in other ENIGMA isolates, such as Pseudomonas stutzeri RCH2, to test whether the production-versus-utilization pattern is species-specific or general. [src: fw300_metabolic_consistency]
- Using InChIKey and CHEBI identifiers rather than name matching to expand WoM–BacDive overlap beyond 8 metabolites. [src: fw300_metabolic_consistency]
- Parameterizing a community metabolic model with the tryptophan overflow finding to predict cross-feeding between FW300-N2E3 and known tryptophan auxotrophs in the Oak Ridge groundwater community. [src: fw300_metabolic_consistency]
- Comparing WoM profiles across growth media to find which metabolites are constitutively produced and which are medium-dependent. [src: fw300_metabolic_consistency]

## [[summaries/gc_ecotype_ecology__REPORT|GC Content as an Ecological Signal Across Bacterial Ecotypes]]

- Seven species had all genomes collapse to a single ANI cluster and were dropped, and 108 species produced valid p-values. [src: gc_ecotype_ecology]
- The robustness tests cover fewer species than the primary test: 39 for phylogenetic regression and only 16 for the geographic test. [src: gc_ecotype_ecology]
- Some species have very few ANI clusters: Enterococcus faecium has only 2 among 1,633 genomes [src: gc_ecotype_ecology], and Streptococcus thermophilus has 5. [src: gc_ecotype_ecology] For these, connected-components control could partly reflect cluster-level confounds, and the phylogenetic-PCoA control mitigates this only for the subset retaining significance. [src: gc_ecotype_ecology] Such species need a stricter or alternative phylogenetic control before strong claims can be made. [src: gc_ecotype_ecology]
- The AlphaEarth–isolation agreement rests on only 17 jointly testable species. [src: gc_ecotype_ecology]
- Effect sizes are small in absolute terms. [src: gc_ecotype_ecology]
- The result is associational and observational. Without strain-replicate transplant experiments, hidden confounders such as geographic sampling bias correlated with isolation source cannot be excluded. [src: gc_ecotype_ecology]
- The permutation null rules out random label associations within species, but not all confounders. [src: gc_ecotype_ecology]
- Metadata are sparse: isolation_source is missing for ~16% of genomes and ~30% map only to "other". [src: gc_ecotype_ecology] The categorical scheme is coarse and conservative, and finer categories likely exist but were not extracted. [src: gc_ecotype_ecology] Sampling bias is substantial (57K clinical genomes versus 384 plant_microbiome). [src: gc_ecotype_ecology] Latitude/longitude coverage is ~28% globally. [src: gc_ecotype_ecology]
- The BH correction is appropriate for discovery, but per-species effect estimates are subject to selection bias if cherry-picked from the top. [src: gc_ecotype_ecology]
- The linear/categorical model does not capture possible nonlinear effects of environment on GC. [src: gc_ecotype_ecology] The AlphaEarth PCA plus Pearson analysis captures only linear monotone signals. [src: gc_ecotype_ecology]
- Only genome-level GC is analyzed. Within-genome heterogeneity (GC₃, gene-body versus intergenic, mobile elements) might amplify or contradict the genome-mean signal. [src: gc_ecotype_ecology]
- The mechanistic explanations above are candidates, not tested here. [src: gc_ecotype_ecology]
- The largest partial R² values come from species with many small ANI clusters, so they partly reflect the small residual variance left after control. [src: gc_ecotype_ecology]

## [[summaries/gene_copy_number_variation__REPORT|Gene Copy Number Variation Across Pangenome Functional Categories]]

- Copy-number analyses should stratify by is_core before inferring functional constraint, because an unstratified 8× effect becomes 2× within core and 5× within accessory. [src: gene_copy_number_variation]
- Clusters come from motupan at 90% AAI. Recent paralogs diverged <10% merge into one cluster and ancient paralogs diverged >10% appear as separate clusters, so the analysis captures operationally recognized rather than phylogenetically complete paralogs. [src: gene_copy_number_variation]
- Fragmented metagenome-assembled genomes (MAGs) can inflate or deflate multi-copy counts, and contig artifacts enter the per-cluster-per-genome metrics linearly. [src: gene_copy_number_variation] The report does not condition on checkm_completeness or contig N50 and says a robustness pass on the tightest-quality genome subset would strengthen the claim. [src: gene_copy_number_variation] It proposes restricting to checkm_completeness ≥ 95 and checkm_contamination ≤ 2 and rerunning NB03 to test whether fragmented assemblies inflate the L effect. [src: gene_copy_number_variation]
- The 24 species were selected for 50–300-genome coverage, which oversamples clinically important and well-studied taxa. [src: gene_copy_number_variation]
- The 5 phyla (Pseudomonadota, Bacillota, Bacteroidota, Actinomycetota, Campylobacterota) are the top 5 by candidate count, and candidate phyla radiation (CPR), Patescibacteria, Spirochaetota and archaea are left out. [src: gene_copy_number_variation]
- The Spirochaetota pilot species Borreliella burgdorferi was retained but flagged as a multi-partite-genome outlier. Plasmid-borne duplication raises housekeeping and adaptive rates together and breaks the direction test. [src: gene_copy_number_variation]
- Housekeeping {F, H} covers ~5% of species-level rows and adaptive {L, V, M, K} ~15%. [src: gene_copy_number_variation] Roughly 80% of clusters are "other" and excluded from the primary test, so extrapolating the class effect to all bacterial genes is not automatic. [src: gene_copy_number_variation]
- The report does not test direct positive selection on copy number. Its observations fit purifying selection against dosage imbalance for housekeeping paralogs, neutral tolerance for adaptive paralogs plus positive selection on some, or proximity to mobile elements. [src: gene_copy_number_variation] Distinguishing these needs dN/dS on paralog pairs and mobile-element context data. [src: gene_copy_number_variation]
- The three-way join (gene × gene_genecluster_junction × gene_cluster, ~1B rows each) took 140–290 s per species, median ~200 s. [src: gene_copy_number_variation] The 24-species pilot needs ~80 min. The report recommends CTS batch processing rather than a JupyterHub notebook loop for 100+ species. [src: gene_copy_number_variation] See [[entities/spark-extraction-of-per-species-pangenome-copy-counts]].
- A background jupyter nbconvert run of the Spark loop died silently after ~1.5 hr, leaving the notebook unchanged and only an intermediate CSV. [src: gene_copy_number_variation] The standalone resumable script streamed progress with print(flush=True) and finished within the same wall-clock budget. [src: gene_copy_number_variation]
- Per-phylum ratios rest on 4–5 species each. [src: gene_copy_number_variation]

### Proposed next analyses

- Split cluster L into IS-element loci (via bakta_amr or genomad_mobile_elements cross-reference, if available in the current KBase Data Lakehouse migration state) versus true DNA repair loci (recA, mutL, uvr*). [src: gene_copy_number_variation] If the effect concentrates in IS elements, the story becomes transposition-mediated copy-number variation rather than adaptive paralogy, which matters for the dosage-balance interpretation. [src: gene_copy_number_variation]
- Scale to 100–200 species for phylum-specific tests and to decompose the Pseudomonadota versus Campylobacterota effect-size difference, using CTS batch processing. [src: gene_copy_number_variation]
- Run a within-genome analysis on species with 200+ high-quality genomes, testing whether adaptive clusters have heavier-tailed copy-count distributions than housekeeping ones, since the current rate metric is between-genome. [src: gene_copy_number_variation]
- Cross-reference with the ~30 Fitness Browser–pangenome-linked species to ask whether paralog copy count correlates with fitness in relevant conditions. [src: gene_copy_number_variation] This would connect the copy-number story to the dosage-selection story of Elliott, Cuff & Neidle 2013. [src: gene_copy_number_variation]

## [[summaries/gene_function_ecological_agora__REPORT|Gene Function Ecological Agora]]

Phase 3 of Gene Function Ecological Agora closed at gate verdict PASS_MIXED. The consumer-side KO–architecture concordance was confirmatory (r=0.67), and the producer-side concordance was exploratory (r=0.09). [src: gene_function_ecological_agora]

### Gate verdict and how Phase 4 uses it

The architectural phase-gate (notebook `18_p3_phase_gate.py`, with a decision JSON and a summary Markdown) returned PASS_MIXED. Under plan v2.11, Phase 4 synthesis treats Phase 3 results as mixed-concordance. Consumer/participation signal is confirmatory at r ≥ 0.6, and producer signal is exploratory at r < 0.6. Phase 4 atlas claims therefore rest on Phase 1B and Phase 2 KO-level results as primary evidence. Phase 3 architectural results support the consumer-side patterns and serve as exploratory commentary for producer-side patterns. [src: gene_function_ecological_agora]

### Limitations of Phase 3

- Consumer concordance (r=0.67) is confirmatory. [src: gene_function_ecological_agora]
- Producer-signal concordance is exploratory (r=0.09). Paralog count is intrinsically per-KO, and its decomposition across architectures dilutes the signal. [src: gene_function_ecological_agora]
- Composition-based donor inference was deferred under M25. Per-CDS sequence data (codon usage, k-mers) are not in the queryable schemas of the KBase Data Lakehouse. [src: gene_function_ecological_agora]

### Effort

Six notebooks (NB13-NB18) closed in about 1 day total, 4× under the v2 plan budget. The report credits the v2.11 reframe that deferred composition-based donor inference. [src: gene_function_ecological_agora]

The report checked its producer null, the clade-matched neutral-family null, with a positive control (natural_expansion) and with dosage-constrained negative controls. At pilot scale the null responded to natural_expansion, which the report takes as showing it detects real paralog expansion above the cohort baseline. The negative controls (ribosomal proteins, tRNA synthetases, RNAP core subunits) came out below zero rather than near zero. The report therefore revised its negative-control criterion (M2). At full GTDB scale, natural_expansion again showed monotone-growing positive producer z across all five ranks. The ribosomal, tRNA-synth and RNAP core negative controls again sat below cohort at that scale. [src: gene_function_ecological_agora]

### Positive control: natural_expansion

The natural_expansion class has 200 UniRef50 clusters with documented within-species paralog count ≥ 3 and presence in ≥ 5 pilot species. The report chose it as positive ground truth for null responsiveness. Its producer z-scores are positive at all five ranks and grow monotonically with rank. [src: gene_function_ecological_agora]

The pilot producer z means by rank, with 95% CI (confidence interval) and n, run as follows. [src: gene_function_ecological_agora]

- genus: +0.13 σ, CI [0.08, 0.18], n = 975. [src: gene_function_ecological_agora]
- family: +0.19 σ, CI [0.13, 0.26], n = 802. [src: gene_function_ecological_agora]
- order: +0.31 σ, CI [0.22, 0.39], n = 654. [src: gene_function_ecological_agora]
- class: +0.50 σ, CI [0.38, 0.61], n = 482. [src: gene_function_ecological_agora]
- phylum: +0.55 σ, CI [0.43, 0.67], n = 457. [src: gene_function_ecological_agora]

The report concludes that the null detects real paralog expansion above the cohort baseline. [src: gene_function_ecological_agora]

### Raw paralog counts

The report notes that an adversarial reviewer said z-scores alone do not convey biologically meaningful effect sizes. The pilot raw-count analysis for natural_expansion gives these values. [src: gene_function_ecological_agora]

- phylum: n = 457, observed mean 1.77, cohort mean 1.27, raw Δ +0.50, +39.5% above cohort. [src: gene_function_ecological_agora]
- class: n = 482, observed 1.74, cohort 1.28, raw Δ +0.46, +36.0%. [src: gene_function_ecological_agora]
- order: n = 654, observed 1.56, cohort 1.28, raw Δ +0.28, +22.3%. [src: gene_function_ecological_agora]
- family: n = 802, observed 1.45, cohort 1.27, raw Δ +0.18, +14.3%. [src: gene_function_ecological_agora]
- genus: n = 975, observed 1.31, cohort 1.20, raw Δ +0.11, +9.3%. [src: gene_function_ecological_agora]

### Negative controls: dosage-constrained, not null-zero

Ribosomal proteins, tRNA synthetases and RNAP core subunits have negative producer z, from −0.15 to −0.24 σ across ranks. Their 95% CIs lie entirely below zero. The report calls this biologically correct. In its account, dosage-constrained genes carry fewer paralogs than typical genes at matched prevalence. It states that the producer null distinguishes dosage-constrained genes from typical paralog-expansion patterns. [src: gene_function_ecological_agora]

At phylum rank in the pilot, the raw counts for the negative controls sit below the cohort mean. [src: gene_function_ecological_agora]

- neg_ribosomal: n = 315, observed 1.04, cohort 1.18, raw Δ −0.13, −11.4%, producer z −0.15. [src: gene_function_ecological_agora]
- neg_rnap_core: n = 284, observed 1.01, cohort 1.20, raw Δ −0.18, −15.2%, z −0.24. [src: gene_function_ecological_agora]
- neg_trna_synth: n = 248, observed 1.02, cohort 1.20, raw Δ −0.18, −15.0%, z −0.19. [src: gene_function_ecological_agora]

Two other classes also fall below cohort at phylum rank. The report writes their percentages with the label "above cohort", but the values are negative. pos_tcs_hk has n = 186, observed 1.07, cohort 1.30, raw Δ −0.24, −18.4% and z −0.23. pos_amr has n = 272, observed 1.17, cohort 1.34, raw Δ −0.17, −12.6% and z −0.16. [src: gene_function_ecological_agora]

The report describes the negative controls (ribosomal, tRNA-synth, RNAP) as sitting ~12–15% below cohort baseline, which it calls the dosage-constrained signature. [src: gene_function_ecological_agora]

### Revision M2

The pre-registered "near zero" criterion for negative controls was wrong. The report replaces it with "≤ 0 with CI not strongly positive". It labels this a methodology revision (M2), not a methodology failure. It adds that pre-registered criteria need biological grounding before Phase 1B, because dosage-constraint biology demands a ≤ 0 criterion. [src: gene_function_ecological_agora]

### Repeat at full GTDB scale

At full GTDB scale, natural_expansion again shows monotone-growing positive producer z across all five ranks. The report says this is stronger than at pilot scale. The mean producer z and the paralog count relative to cohort by rank are listed below. [src: gene_function_ecological_agora]

- genus: +0.13 σ, +9.3 %. [src: gene_function_ecological_agora]
- family: +0.19 σ, +14.3 %. [src: gene_function_ecological_agora]
- order: +0.31 σ, +22.3 %. [src: gene_function_ecological_agora]
- class: +0.77 σ, +55.2 %. [src: gene_function_ecological_agora]
- phylum: +0.89 σ, +64.5 %. [src: gene_function_ecological_agora]

At phylum rank the natural_expansion excess is +64.5 % above cohort, with p ≈ 10⁻⁸⁰. The ribosomal, tRNA-synth and RNAP core negative controls sit ~12 % below cohort with z ≈ −0.15, the signature M2 anticipates. [src: gene_function_ecological_agora]

### What the report concludes

The report concludes that the pilot shows signal-to-noise: the producer null responds to natural_expansion, and the consumer null responds through vertical inheritance in the negative controls. It reports that multi-rank null-model construction works at full GTDB scale. Its M1 rank-stratified parent ranks reveal a clean monotone gradient in clumping signal. It lists the producer null (clade-matched neutral-family) and the consumer null (parent-rank dispersion permutation) as formulated, calibrated and validated at pilot scale, as part of a multi-rank Producer × Participation framework for UniRef50-scale substrates. [src: gene_function_ecological_agora]

This section covers the producer-participation atlas: the null models behind producer and consumer scores, the phase gates, and the acquisition-depth signature of gene classes. The report records gate verdicts of PASS_WITH_REVISION for Phase 1A → 1B and PASS_REFRAMED for Phase 1B → 2. Its atlas shows the recent-to-ancient gain ratio acting as a function-class signature, with CRISPR-Cas at 24.5×, strict tRNA synthetases at 2.3× and strict RNAP core at 6.4× (NB10b M22 acquisition-depth attribution). [src: gene_function_ecological_agora] The support is the report's own descriptions of its figures and data tables, and the report states the validation interpretations itself.

### Producer null
The Phase 1A pilot built the producer null from neutral-family UniRef50 paralog-count means and standard deviations. These were computed for each rank × prevalence_bin cohort. All bins had ≥30 cohort members at all 5 ranks. The report reads this as showing that producer-z scoring against this null is statistically tractable. [src: gene_function_ecological_agora]

### Consumer null and its replacement
The pilot consumer null permuted UniRef50 prevalence patterns. The consumer score was the z-versus-permutation. The report later replaced this single-rank version with the NB08c Sankoff parsimony diagnostic (M14), which uses tree-aware reconciliation. The pilot version is kept for provenance. NB08c recovers the H1 direction, and the NB08b discrimination analysis sits alongside it in Phase 1B. [src: gene_function_ecological_agora] See [[entities/sankoff-parsimony]].

### Control classes in the pilot
The pilot used boxplots of paralog count per UniRef50 within control classes, on 1K species × 1.2K UniRef50. Natural_expansion showed the wide distribution expected of paralog-rich families. The AMR and CRISPR-Cas positive controls showed modest paralog inflation. Negative controls clustered tightly at 1 paralog, consistent with single-copy housekeeping. [src: gene_function_ecological_agora]

### Gates
The gate verdicts, by phase:

- **Phase 1A → 1B:** PASS_WITH_REVISION (notebook 04). [src: gene_function_ecological_agora]
- **Phase 1B → 2:** PASS_REFRAMED via a tree-aware diagnostic (notebook 08). The verdict is recorded in a 1-row summary file. [src: gene_function_ecological_agora]
- **Phase 2 amplification gate:** The KO atlas extraction and M18 amplification gate notebooks record PASS at d=0.65–3.56. [src: gene_function_ecological_agora]
- **NB11 Tier-1 regulatory-versus-metabolic diagnostic:** REFRAMED, in the complexity-hypothesis direction. [src: gene_function_ecological_agora] See [[concepts/complexity-hypothesis-regulatory-versus-metabolic-gene-transfer-asymmetry]].

In P4-D5, D2 annotation-density residualization preserved all hypothesis verdicts. The output is a 13.74M-row residualized atlas plus 8 replication rows. The report treats convergence across independent measurement substrates as supporting robust verdicts. [src: gene_function_ecological_agora] See [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]].

### Acquisition-depth signatures
The ratio of recent to ancient gains is itself a function-class signature. CRISPR-Cas has a 24.5× ratio, which the report characterizes as HGT-active. [src: gene_function_ecological_agora] Housekeeping classes do not all sit near 1× in the NB10b M22 attribution. Strict tRNA synthetases have a ratio of 2.3× (24.7 / 10.7), described as the most ancient-skewed and consistent with universal vertical inheritance. Strict RNAP core has a ratio of 6.4× (38.5 / 6.0). [src: gene_function_ecological_agora] The report's synthesis prose describes housekeeping classes as near 1×, and the class-specific values above do not match that wording. [src: gene_function_ecological_agora] See [[entities/crispr-cas]].

The family-rank atlas heatmap shows elevated Innovator-* fractions for AMR and CRISPR-Cas in Cyanobacteriota and Actinomycetota. Housekeeping classes show low Innovator-* fractions across the board. [src: gene_function_ecological_agora]

### leaf_consistency
Leaf_consistency is the fraction of species in a recipient clade that carry the KO. Its mean is 0.34 for recent gains and 0.20 for ancient gains, a monotonic trend. The report says this validates the M22 depth signal. It also says the signal validates the housekeeping-versus-HGT-active framework independently. The report's explanation is that deeper gains diversify with subsequent loss, while recent gains land in clades where the KO is propagated. [src: gene_function_ecological_agora] This is the report's interpretation. See [[entities/leaf-consistency]].

### Data deliverables
The deep-rank P×P atlas has 13.74M rows. By category it holds Innovator-Isolated 803K, Innovator-Exchange 50K, Sink-Broker-Exchange 742K, Stable 11.83M and Insufficient-Data 315K. [src: gene_function_ecological_agora]

The per-event uncertainty table has 17.07M M22 gain events. Their n_leaves_under has a median of 10 and a 75th percentile of 39. Leaf_consistency coverage is 97.8%. A 13.75M-row lookup holds species-with-KO over total-clade-species for each rank × clade × ko. [src: gene_function_ecological_agora]

Phase 1B data files:

- 1.54M species–UniRef50 presence and paralog rows at full GTDB scale. [src: gene_function_ecological_agora]
- 18,989 qualified species representatives. [src: gene_function_ecological_agora]
- A 100,192-row UniRef50 panel with control_class. [src: gene_function_ecological_agora]
- 1.29M per-(rank, clade, UniRef50) producer and consumer z rows. [src: gene_function_ecological_agora]

The Phase 1A pilot files hold 1K–9K rows. At the interim v3.2 pass, the NB28 synthesis had 6 data deliverables and 7 figures. [src: gene_function_ecological_agora] The final data catalog lists 11 synthesis figures from NB28d/f, which include H3-B, S7 and S8. [src: gene_function_ecological_agora]

### Caveats
The single-rank consumer null is superseded and kept only for provenance. The pilot-stage "validation" statements are the report's interpretations of its diagnostic figures. [src: gene_function_ecological_agora]

- The Alm 2006 point estimate did not survive scaling from 207 to 18,989 genomes. [src: gene_function_ecological_agora]
- The Mycobacteriaceae family-rank finding is driven by a mycolic-acid-positive sub-clade, not the whole family. [src: gene_function_ecological_agora] The consumer signal vanishes at genus rank (d=+0.006 versus d=−0.193 at family rank). [src: gene_function_ecological_agora]
- PSII support is donor-undistinguished. [src: gene_function_ecological_agora]
- Composition-based donor inference (M25) was deferred because per-CDS sequence is absent from queryable schemas. [src: gene_function_ecological_agora]
- M26 donor labels are exploratory. [src: gene_function_ecological_agora]
- AleRax / ALE does not run at full GTDB scale. Four-quadrant labels exist only at genus rank for the Phase 3 candidate set of ~10K KOs. [src: gene_function_ecological_agora]
- Gene-neighborhood analysis at scale was deferred. [src: gene_function_ecological_agora] The Bacteroidota PUL scan failed with out-of-memory errors and was deferred for scale, while the Mycobacteriaceae sampled run never started. [src: gene_function_ecological_agora] The PSII gene-neighborhood check found 10.91% with an MGE neighbor, at random baseline. [src: gene_function_ecological_agora]
- PIC correction for phylogenetic non-independence is not implemented, and cross-phase error propagation is unquantified. [src: gene_function_ecological_agora]
- The 13.7M atlas scores are exploratory and descriptive by design. [src: gene_function_ecological_agora]
- MGnify metadata was used only as categorical biome labels with 28% species coverage. [src: gene_function_ecological_agora]
- BacDive covers 32% of atlas species, and only 4 Cyanobacteriia species. [src: gene_function_ecological_agora]
- Bootstrap confidence intervals on M22 attribution are deferred (~50hr compute). [src: gene_function_ecological_agora]

## [[summaries/genotype_to_phenotype_enigma__REPORT|Genotype x Condition to Phenotype Prediction from ENIGMA Growth Curves]]

- Only 35.7% of growth curves pass Gompertz fitting QC, which limits the kinetic data. [src: genotype_to_phenotype_enigma]
- GC%, codon usage bias and Morgan fingerprints were planned but not computed. [src: genotype_to_phenotype_enigma]
- Transfer learning from clinical phenotype databases may be biased for subsurface field isolates. [src: genotype_to_phenotype_enigma]
- Biogeography is genus-level at 16S resolution, and co-occurrence does not prove interaction. [src: genotype_to_phenotype_enigma]
- Geochemistry linkage is not done, because sample-to-location name resolution is incomplete. [src: genotype_to_phenotype_enigma]
- The active-learning benefit is not shown. The report says that resolving even a fraction of the failures targeted by the proposed experiments would move accuracy from 65.1% toward a per-class ceiling of ~78%. [src: genotype_to_phenotype_enigma] Formal retrospective subsampling against random selection is still the next validation step. [src: genotype_to_phenotype_enigma]
- Fitness Browser concordance with correlation-group expansion is already done; the current 1.19× enrichment uses correlation-expanded blocks. [src: genotype_to_phenotype_enigma] The report leaves pathway-level expansion open: adding all KOs in the same KEGG module as a top-SHAP KO may recover more mechanistic signal. [src: genotype_to_phenotype_enigma]

## [[summaries/harvard_forest_warming__REPORT|Harvard Forest Long-Term Warming — DNA vs RNA Functional Response]]

- The paired DNA/RNA result is confounded by horizon and incubation. [src: harvard_forest_warming]
- The study has a single timepoint (2017-05-24), so it cannot detect seasonal effects, which Shinfuku et al. 2024 show are substantial at this site. [src: harvard_forest_warming]
- The RNA results come from one sampling date and are limited by multiple testing across 14K KOs at n=11+11. [src: harvard_forest_warming]
- Omics sample sizes (n=28 metagenome, n=39 metatranscriptome) limit per-KO FDR power across 12-14K KOs. [src: harvard_forest_warming]
- The carbon-cycling RNA signals have nominal p-values only. [src: harvard_forest_warming]
- Metatranscriptome KO data from contig annotations measure transcript-pool composition, not TPM-quantified expression. Contig-level annotation count approximates relative transcript abundance but is biased by assembly quality. [src: harvard_forest_warming]
- All organic-horizon DNA samples are lab-incubated, because the NMDC pipeline did not produce direct organic DNA. Incubation cannot be cleanly factored out of the organic-horizon DNA analysis. [src: harvard_forest_warming]
- Quantitative metabolomics, NOM and proteomics are absent because the project excludes `nmdc_arkin` tables. Equivalent layers exist in `nmdc_arkin.{nom_gold, metabolomics_gold, proteomics_gold}` and could be added if scope expands. [src: harvard_forest_warming]
- `abiotic_features` is all zeros for these samples, an NMDC parsing artifact for this study. No soil temperature, pH or nitrogen measurements exist in the KBase Data Lakehouse, and the +5°C treatment label is the only environmental contrast. [src: harvard_forest_warming]
- The explanations for H1's failure are proposals from the report. [src: harvard_forest_warming]
- The organic heated metabolite drop is not significant. [src: harvard_forest_warming]
- ChEBI label resolution remains follow-up work. [src: harvard_forest_warming]

### Next analyses the report proposes

- Add `nmdc_arkin` quantitative NOM, metabolomics and proteomics layers to strengthen H2. The report calls quantitative SOM chemistry the most direct complement to its gene-level findings. [src: harvard_forest_warming]
- Resolve ChEBI labels for top differential metabolite hits with an ontology resolver, and run pathway enrichment against KEGG modules. [src: harvard_forest_warming]
- Run a cross-study meta-analysis with NMDC SPRUCE peatland `nmdc:sty-11-33fbta56` and Alaskan permafrost thaw `nmdc:sty-11-db67n062` to test whether the methanotrophy-up signature reproduces across sites. [src: harvard_forest_warming]
- Identify which MAGs in the 298-MAG cohort carry the upregulated pmoA/pmoB, and test whether they are USCα methanotrophs or distributed across phyla. [src: harvard_forest_warming]
- Test the hypothesis that warming activates a ruderal community subset characterized by Actinobacteria, glyoxylate-cycle-active organisms and methanotrophy, by cross-linking to Choudoir et al. 2025 pangenome data. [src: harvard_forest_warming]

## [[summaries/ibd_phage_targeting__REPORT|Metagenome-Prioritized Phage Cocktails for Crohn's Disease and IBD]]

- Pillar 2 replication differs by ecotype. E1 Tier-A replicates on HMP2: 45 / 51 candidates (88.2 %) are sign-concordant (both CD↑). [src: ibd_phage_targeting] E3 Tier-A stays provisional. Its 40 candidates come from HallAB_2017 only, and HMP2 places only 10 of 130 subjects in E3 (106 in E1), so HMP2 cannot supply a second-substudy E3 meta-analysis. [src: ibd_phage_targeting] The report therefore treats E3 Tier-A candidates as hypotheses for experimental validation rather than established targets, and the UC Davis cocktail drafts inherit this limitation for E3. [src: ibd_phage_targeting]
- The dosing rule comes from patient 6967 alone (n=1), is theoretical, and is not clinically validated. [src: ibd_phage_targeting]
- The 23-patient cohort supports exemplars or templates, not robust per-patient validation. [src: ibd_phage_targeting]
- The report's own proposals are multi-cohort prospective validation of the dosing rule and per-patient AIEC (adherent-invasive E. coli) strain-resolution diagnostics. [src: ibd_phage_targeting] It also proposes expanded longitudinal sampling. [src: ibd_phage_targeting]
- The HMP2 polyamine odds ratio (14.6) remains a single-cohort finding. [src: ibd_phage_targeting]
- The metabolite-clustering null applies only to raw clustering without batch correction. [src: ibd_phage_targeting]
- Remaining items are out-of-scope follow-ups needed for a clinical pilot. [src: ibd_phage_targeting]

## [[summaries/lab_field_ecology__REPORT|Lab Fitness Predicts Field Ecology at Oak Ridge]]

The report proposes several reasons lab tolerance may not predict field abundance:
- **Multidimensional niche.** Sites vary in pH, redox potential, carbon sources, sulfate, nitrate and other parameters, so a tolerant organism may lack the needed metabolism. [src: lab_field_ecology]
- **Community interactions.** Competition, cross-feeding and syntrophy are absent from single-organism lab fitness. [src: lab_field_ecology]
- **Genus-level resolution.** Amplicon data resolve only to genus, but FB organisms are specific strains, and Pseudomonas contains thousands of species with different ecologies. [src: lab_field_ecology]
- **Temporal dynamics.** Geochemistry is a snapshot, whereas community composition reflects history and colonization. [src: lab_field_ecology]
- **Rare Desulfovibrio.** Its low abundance makes correlation unreliable. [src: lab_field_ecology]

Further limits:
- The 108 samples may not capture the full range of Oak Ridge geochemistry. [src: lab_field_ecology]
- Confounders (pH, dissolved oxygen, carbon sources) were not controlled. [src: lab_field_ecology]
- The tolerance score is a crude aggregate. Condition-specific scores such as uranium-only fitness would be more informative. [src: lab_field_ecology]
- Only 12 genera had enough data for the tolerance correlation. [src: lab_field_ecology]
- Rhodanobacter, the genus that dominates contaminated wells, is absent from the Fitness Browser. [src: lab_field_ecology]

### Next analyses the report proposes

- **Species-level resolution.** Use metagenomic data, if available in the ENIGMA CORAL genome/assembly tables, instead of 16S amplicons to match FB organisms at species or strain level. [src: lab_field_ecology]
- **Multivariate analysis.** Use canonical correlation analysis (CCA) or RDA to model community composition against several geochemical variables at once, controlling for pH, redox and carbon sources. [src: lab_field_ecology]
- **Condition-specific fitness.** Compute per-metal fitness scores, such as uranium-specific and chromium-specific, instead of the aggregate. Correlate each with the matching metal concentration at each site. [src: lab_field_ecology]
- **Temporal analysis.** The ENIGMA samples span multiple dates, so test whether community changes over time track geochemical changes. [src: lab_field_ecology]
- **Rhodanobacter analysis.** Adding Rhodanobacter to the Fitness Browser would be a high-impact target. [src: lab_field_ecology]

## [[summaries/lanthanide_methylotrophy_atlas__REPORT|Lanthanide Methylotrophy Atlas — Distribution and Environmental Context of REE-Dependent Methanol Oxidation Across 293K Genomes]]

- The per-phylum test does not formally control phylogenetic non-independence. [src: lanthanide_methylotrophy_atlas]
- H2 still relies on within-phylum stratified analyses, not a fully phylogeny-aware mixed model. [src: lanthanide_methylotrophy_atlas]
- The REE-AMD anchor is small (n=37), from a single bioproject, and descriptive only. A larger collection of explicitly REE-impacted metagenomes would test whether REE supply selects for the cassette. [src: lanthanide_methylotrophy_atlas]
- xoxF and PQQ calls are made at the gene-call level, with no screening for pseudogenes, truncated ORFs or assembly fragmentation. [src: lanthanide_methylotrophy_atlas]
- The 897 no-PQQ genomes are candidates for assembly incompleteness, pseudogenization or community-acquired PQQ. These explanations need sequence-level inspection. [src: lanthanide_methylotrophy_atlas]
- The atlas cannot detect novel REE-handling enzymes that lack KEGG/RefSeq homologs. [src: lanthanide_methylotrophy_atlas]
- Environmental coordinates are missing for 60.5 % of xoxF carriers. Embedding-based niche analysis was scoped out, though a coverage-restricted analysis is feasible. [src: lanthanide_methylotrophy_atlas]
- Environmental misclassification is possible, but the report states that soil enrichment and host depletion survive it. [src: lanthanide_methylotrophy_atlas]
- eggNOG and bakta disagree for several markers. Headline statistics use the calibrated source, with union-of-sources analyses reported alongside. [src: lanthanide_methylotrophy_atlas]
- The report finds no lanthanide or methanol coverage in BacDive metabolite_utilization. [src: lanthanide_methylotrophy_atlas]
- Proposed next step: use per-genome ORF integrity and CheckM2 completeness scoring on about 897 no-PQQ xoxF genomes. [src: lanthanide_methylotrophy_atlas]

## [[summaries/lignin_community_enrichment__REPORT|Lignin Enrichment and Ecological Memory in Microbial Communities]]

The report finds that fungal communities restructure more sharply across treatments than bacterial ones. The fungal data are also far less reproducible, so the report treats its ITS results as preliminary. The composition results are direct observations. Statistical tests on them are weak, and the report says so. [src: lignin_community_enrichment]

### Treatment-specific restructuring

Fungal communities show more extreme treatment-specific responses than bacteria. The base community is dominated by Fusarium (26.5%), with diverse secondary taxa, 253 OTUs and Shannon=3.50. ITS diversity collapses to 3–8 OTUs per group after enrichment. [src: lignin_community_enrichment]

- Lignin alone (L): Fusarium persists (43.4%) and Fusicolla emerges (30.3%). [src: lignin_community_enrichment] The report calls both soft-rot fungi. [src: lignin_community_enrichment]
- Lignin plus labile carbon (LC): the community is completely replaced. Chrysosporium reaches 61.4% and Aspergillus 27.2%. [src: lignin_community_enrichment] The report describes these genera as more associated with opportunistic saprotrophic growth. [src: lignin_community_enrichment]
- Round 2: Malassezia dominates L-L (63.4%) and LC-L (50.0%). [src: lignin_community_enrichment] Pleurotus emerges in LC-LC at 50.0%. [src: lignin_community_enrichment]

The report notes that Pleurotus is a known lignin-degrading white-rot fungus. It calls Pleurotus one of the most efficient lignin degraders known. Here it appears only when labile carbon is available in both rounds, which the report calls biologically notable despite the replicate problems. [src: lignin_community_enrichment]

Relative abundances (%) of selected genera by group:

| Group | Chrysosporium | Malassezia | Fusicolla | Fusarium | Preussia | Aspergillus | Pleurotus |
|---|---|---|---|---|---|---|---|
| Base | 10.9 | <0.1 | <0.1 | 26.5 | 0.4 | 3.0 | <0.1 [src: lignin_community_enrichment] |
| L | <0.1 | 4.0 | 30.3 | 43.4 | 12.9 | 2.2 | <0.1 [src: lignin_community_enrichment] |
| LC | 61.4 | 6.1 | <0.1 | <0.1 | <0.1 | 27.2 | <0.1 [src: lignin_community_enrichment] |
| L-L | <0.1 | 63.4 | <0.1 | <0.1 | <0.1 | <0.1 | <0.1 [src: lignin_community_enrichment] |
| LC-L | <0.1 | 50.0 | <0.1 | <0.1 | <0.1 | 50.0 | <0.1 [src: lignin_community_enrichment] |
| L-LC | <0.1 | <0.1 | 33.3 | <0.1 | 33.3 | <0.1 | <0.1 [src: lignin_community_enrichment] |
| LC-LC | <0.1 | 50.0 | <0.1 | <0.1 | <0.1 | <0.1 | 50.0 [src: lignin_community_enrichment] |

The report considers the dominance of Aspergillus, Fusarium and Chrysosporium consistent with their known saprotrophic capabilities (Bouws et al. 2008, PMID: 18636256). [src: lignin_community_enrichment]

### Poor replicate consistency

Replicate consistency is poor for ITS and excellent for 16S. Within-group Bray-Curtis (BC) distance is 0.09 for 16S. For ITS it averages 0.65 and reaches 0.99–1.00 for several Round 2 groups. The report says this limits statistical inference for ITS. The ITS PERMANOVA R² is lower than the bacterial value (0.582 vs 0.979). [src: lignin_community_enrichment]

Ecological memory is not statistically detectable in ITS (R1 history p=0.090). [src: lignin_community_enrichment] The fungal PERMANOVA M2 (Round 2 factorial) terms agree:

- R1 history: F=1.49, R²=0.142, p=0.090. [src: lignin_community_enrichment]
- R2 labile C: F=1.71, R²=0.160, p=0.090. [src: lignin_community_enrichment]

These are null results, and the report ties the weak ITS inference to poor replicate consistency. [src: lignin_community_enrichment] See [[concepts/ecological-memory-and-historical-contingency-in-serially-passaged-communities]] and [[concepts/small-sample-limits-in-community-amplicon-statistics]].

### Possible causes of the variability

The report says the poor consistency likely reflects a combination of factors:

- Low sequencing depth: ITS was rarefied to 5,900 reads versus 24,000 for 16S. [src: lignin_community_enrichment] Sequencing depth varied from 6,953 to 200,902 reads per sample, which contributed to variability even after rarefaction. [src: lignin_community_enrichment]
- Very low diversity in enriched groups (3–8 OTUs), which makes composition highly sensitive to stochastic variation. [src: lignin_community_enrichment]
- Exclusion of sample LL_1 (74 reads after filtering), which reduced L-L to n=2. [src: lignin_community_enrichment]
- The NCBI ITS_RefSeq_Fungi database (19,375 sequences), which may underrepresent environmental taxa. [src: lignin_community_enrichment] See [[concepts/taxonomic-resolution-and-reference-database-limits-in-amplicon-profiling]].

### Procrustes concordance test not completed

The research plan pre-registered a per-group Procrustes M² analysis to test 16S–ITS concordance. The report did not complete it. Within-group BC approaching 1.0 in Round 2 would give a poor fit whatever the biological concordance. The report concludes that at this sample size and sequencing depth fungal communities are dominated by stochastic variation. Formal concordance testing would therefore be uninformative. [src: lignin_community_enrichment]

### Proposed interpretation

The report proposes that reproducible bacterial effects and extreme fungal stochasticity at the same sample size suggest different community-assembly mechanisms. This is a suggestion, not a tested result. The report says ITS findings should be considered preliminary. [src: lignin_community_enrichment] See also [[concepts/fungal-community-responses-to-lignin-and-labile-carbon]].

- With n=3 per group, the permutation floor is the report's primary statistical limitation. It recommends n>=5 per group for pairwise testing. [src: lignin_community_enrichment]
- Significant PERMDISP for both markers means PERMANOVA captures both location and dispersion effects. [src: lignin_community_enrichment]
- The pre-registered Procrustes bacteria–fungi concordance analysis was not completed. Near-random ITS points would give a poor fit whatever the biology. [src: lignin_community_enrichment]
- Possible causes of poor ITS consistency are low depth (ITS rarefied to 5,900 reads against 24,000 for 16S), very low diversity in enriched groups, and a reference database that may underrepresent environmental taxa. [src: lignin_community_enrichment]
- The study used 97% OTU clustering rather than ASV-level resolution, which may merge closely related species. [src: lignin_community_enrichment] See [[concepts/taxonomic-resolution-and-reference-database-limits-in-amplicon-profiling]].
- ITS taxonomy came from NCBI ITS_RefSeq_Fungi (19,375 sequences) because UNITE could not be downloaded. Genus level is more reliable. [src: lignin_community_enrichment] The report recommends obtaining UNITE. [src: lignin_community_enrichment]
- Missing extraction and library-preparation batch metadata prevents formal assessment of batch effects. [src: lignin_community_enrichment]

## [[summaries/metabolic_capability_dependency__REPORT|Metabolic Capability vs Metabolic Dependency]]

- Threshold sensitivity: varying the active threshold ±25% (1.5–2.5) and the latent threshold ±25% (0.75–1.25) gave latent fractions of 4.7% to 21.1% (SD = 5.9 percentage points across 16 threshold combinations). [src: metabolic_capability_dependency] The large intermediate zone (32.3%) makes the latent fraction moderately sensitive to tightening. [src: metabolic_capability_dependency]
- The qualitative conclusion held across the full range tested: a non-trivial fraction of complete pathways is fitness-neutral, with carbon pathways most affected. [src: metabolic_capability_dependency]
- Condition dependence: carbon pathways such as deoxyribose or ethanol utilization may be encoded but never activated in the lab. They can then appear latent despite ecological importance. [src: metabolic_capability_dependency] Laboratory-biased fitness experiments may inflate the latent fraction, because lab media may not reflect the full range of conditions under which pathways are expressed. [src: metabolic_capability_dependency]
- Coarse conservation measure: it does not detect partial gene erosion, meaning individual gene deletions within an otherwise complete pathway. [src: metabolic_capability_dependency] Evolutionary lag is proposed as a further reason: ongoing Black Queen gene loss may be undetectable in current genome sampling, so mid-loss capabilities still appear conserved at species level. [src: metabolic_capability_dependency]
- Sampling: fitness experiments cover only 48 organisms, so untested organisms in the same species clade may inflate apparent conservation of complete pathways. [src: metabolic_capability_dependency] The 48 organisms are a small fraction of the 293,000 genomes with pathway predictions, so results may not generalize to all taxonomic groups. [src: metabolic_capability_dependency]
- SEED-proxy noise: mapping GapMind pathway membership through SEED subsystems adds false positives from related subsystems that dilute the fitness signal and may misclassify pathways. [src: metabolic_capability_dependency] A direct mapping using GapMind gene assignments would improve precision. [src: metabolic_capability_dependency]
- The ecotype analysis is observational. Environment-cluster links in *Salmonella* and *Phenylobacterium* suggest ecological selection, but phylogenetic confounding is possible without explicit correction. [src: metabolic_capability_dependency]
- Organism-to-clade matching failed: the NB02 attempt to link Fitness Browser organisms to GapMind species clades through NCBI taxonomy IDs in `kbase_ke_pangenome.gtdb_metadata` returned zero matches, because the column held boolean strings rather than numeric taxids. [src: metabolic_capability_dependency] Downstream analyses therefore use organism-level fitness aggregates without clade-level linkage, which may reduce the precision of the H2a conservation comparison. [src: metabolic_capability_dependency]
- Coverage: the GapMind deoxyribonate and myoinositol pathways had no matching SEED role descriptions and are absent from all analyses. [src: metabolic_capability_dependency]
- Full-name phenylalanine and tyrosine entries also lacked SEED coverage, but their phe and tyr equivalents were included by abbreviation matching. [src: metabolic_capability_dependency]
- Alanine appears in fitness metrics but was excluded from classification for all organisms, because fewer than 3 SEED-annotated genes met the minimum coverage threshold. [src: metabolic_capability_dependency]

The report proposes these next analyses:
- Replace pathway-level conservation with per-gene dN/dS or gene presence/absence across a phylogeny, to test progressive gene loss directly. [src: metabolic_capability_dependency]
- Use GapMind per-step gene assignments instead of SEED proxies, to improve mapping precision and reduce false positives. [src: metabolic_capability_dependency]
- Identify lineages with recent gene loss (singleton or auxiliary pangenome genes) in latent pathways, and verify actual deletion events in the phylogeny. [src: metabolic_capability_dependency]
- Supplement NCBI isolation source with BacDive or GTDB environmental labels, to improve the ecotype-environment test. [src: metabolic_capability_dependency]
- Test whether organisms with higher latent fractions more often encode public-goods pathways or co-occur with cross-feeding partners in community datasets. [src: metabolic_capability_dependency]

## [[summaries/metal_cross_resistance__REPORT|Gene-Resolution Metal Cross-Resistance Across Diverse Bacteria]]

- Different experiments used different metal concentrations, so dose-response effects could influence cross-resistance estimates. [src: metal_cross_resistance]
- Organisms range from 3 to 112 metal experiments, affecting the reliability of per-organism matrices. [src: metal_cross_resistance]
- Phylogenetic non-independence and the underpowered BacDive validation are described above. [src: metal_cross_resistance]
- The absence of non-metal stress controls is described above. [src: metal_cross_resistance]

The report proposes these next steps:

- Pangenome-scale H3 validation across 27K species using the Metal Fitness Atlas KEGG/PFAM mapping, checked against BacDive polymetallic isolation environments. [src: metal_cross_resistance]
- PGLS or phylogenetic PCA (principal component analysis) to control for phylogenetic non-independence. [src: metal_cross_resistance]
- Normalizing fitness effects by metal concentration relative to MIC. [src: metal_cross_resistance]
- Applying ICA (independent component analysis) from the fitness_modules project to metal conditions, to test whether cross-resistance genes cluster into coherent regulatory units. [src: metal_cross_resistance]
- Using AlphaFold structures to test whether metal binding sites or membrane interfaces in metal-shared proteins explain multi-metal sensitivity. [src: metal_cross_resistance]

## [[summaries/metal_fitness_atlas__REPORT|Pan-Bacterial Metal Fitness Atlas]]

The conservation analysis covers 22 of 31 metal-tested organisms (71%). The 9 excluded organisms (Putida, Keio, SynE, Miya, Kang, BFirm, Cola, Ponti, Dino) lack Fitness Browser–pangenome links. The report considers systematic bias unlikely because they are taxonomically diverse. Separately, only 22 of 48 organisms have pangenome links, so 26 lack FB-pangenome mappings. [src: metal_fitness_atlas]

The cadmium and uranium null results likely reflect limited organism coverage. Metal coverage is uneven: cobalt and nickel were tested in 27 organisms, but uranium, chromium, mercury, cadmium, selenium and manganese in only 1-2, so rare-metal cross-species patterns reflect DvH and psRCH2 biology. There is no dose-response normalization: concentrations vary across organisms (nickel 0.01-2.0 mM), and effects depend on concentration relative to each organism's tolerance threshold. The metal-important definition is broad (fit < -1 OR n_sick ≥ 1, about 3.3% of genes), and most of these genes are general stress genes rather than metal-specific. Putatively essential genes (about 14.3% of protein-coding genes, about 82% core) lack insertions and are excluded, which the report says makes the observed core enrichment a conservative estimate. Novel-candidate predictions rest only on cross-species fitness data. The atlas cannot validate predictions for organisms without RB-TnSeq libraries. [src: metal_fitness_atlas]

The report proposes these next analyses:

- Repeat conservation analysis using only genes important for metals but not other stresses, to separate the core stress response from metal-resistance gene evolution. [src: metal_fitness_atlas]
- Use PaperBLAST, InterPro and AlphaFold structural prediction on the 89 truly unknown and 43 DUF-domain families. [src: metal_fitness_atlas]
- Normalize fitness effects by metal concentration relative to MIC for fair cross-species comparison. [src: metal_fitness_atlas]
- Apply phylogenetic independent contrasts to control phylogenetic non-independence. [src: metal_fitness_atlas]
- Replace count-based pangenome metal scores with per-species hypergeometric enrichment tests controlling total functional annotation content. [src: metal_fitness_atlas]

## [[summaries/metal_resistance_global_biogeography__REPORT|Global Biogeography of Environmental Bacterial Metal Resistance]]

- The report's status is preliminary. [src: metal_resistance_global_biogeography]
- The drafted global map shows metal-resistant MAGs (n_metal_types > 0) against susceptible MAGs, coloured by metal diversity. [src: metal_resistance_global_biogeography] Its cell has a NameError from a missing `import matplotlib.pyplot`, which must be fixed before the spatial analysis. [src: metal_resistance_global_biogeography] Fixing the import in the map cell for the production figure remains pending. [src: metal_resistance_global_biogeography]
- Expedition-level clustering checks for the Atacama and USA clusters are pending. [src: metal_resistance_global_biogeography] The report plans to test whether the Atacama hotspot (OR=9.8) and the USA clusters are single-study artefacts, by checking distinct sample_accession prefixes per hotspot. [src: metal_resistance_global_biogeography]
- It has not yet confirmed that hotspots persist after sampling-effort correction, which would normalise by log(n_MAGs). [src: metal_resistance_global_biogeography]
- The open question of which biomes are most underrepresented in geospatial metadata remains. [src: metal_resistance_global_biogeography]

## [[summaries/metal_specificity__REPORT|Metal-Specific vs General Stress Genes]]

- Seven of 31 metal-tested organisms (ANA3, Dino, Keio, MR1, Miya, PV4, SB2B) could not be processed. Their metal-important gene locusIds did not match the fitness matrix index format. [src: metal_specificity]
- The report notes 40.7% gene attrition: 5,229 gene records were excluded for locusId mismatches. The excluded organisms include the important model organisms Keio (Escherichia coli), MR1 (Shewanella) and ANA3, and the excluded genes may have different specificity profiles. [src: metal_specificity]
- The 24 included organisms account for 7,609 of 12,838 metal-important gene records (59.3%). [src: metal_specificity]
- The report considers the excluded organisms taxonomically diverse and does not expect systematic bias from their absence. [src: metal_specificity]
- Planned validation against the Fitness Browser specificphenotype table's built-in condition-specificity annotations was not completed. [src: metal_specificity]
- Genes absent from fitness data (~14%, ~82% core) bias all conservation estimates toward core enrichment. [src: metal_specificity]
- The 5% sick-rate threshold is arbitrary; exact fractions vary across 1-20%. [src: metal_specificity]
- The osmotic-overlap comparison with counter_ion_effects differs in threshold stringency. [src: metal_specificity]
- Proposed next steps: fix the integer-vs-string locusId format for the excluded organisms to recover the remaining 40% of gene records. [src: metal_specificity] Validate specificity against the specificphenotype table. [src: metal_specificity] Rerun the ICA module analysis with the atlas's pre-computed z-scores. [src: metal_specificity] Replicate the counter_ion_effects threshold (fit < -1 without |t| > 4) to validate the osmotic overlap. [src: metal_specificity] Use AlphaFold predictions to find metal-binding sites in UCP030820, YebC and DUF1043. [src: metal_specificity]

## [[summaries/microbeatlas_metal_ecology__REPORT|Metal Resistance Ecology — Phylogenetic Conservation vs. Environmental Selection]]

- Levins' B_std corrects for unequal environment sizes but not for missing environments or detection-probability differences. [src: microbeatlas_metal_ecology]
- MicrobeAtlas uses 13 broad environment categories, and "aquatic" lumps very different habitats. The report cannot test within-category heterogeneity without recomputing niche breadth with a revised taxonomy. [src: microbeatlas_metal_ecology]
- The report calls its robustness analyses partial. It ran them after the main analysis and says they should be read as reassurance rather than confirmatory evidence. The plan was not preregistered. [src: microbeatlas_metal_ecology]
- Leave-one-metal-out models do not survive FDR, which the report attributes to compressed predictor variance. [src: microbeatlas_metal_ecology]
- The Track B community weighted mean excludes about 83% of reads, and robustness to coverage has not been tested. [src: microbeatlas_metal_ecology]
- The groundwater null for fold enrichment may reflect a general breadth effect or low power. [src: microbeatlas_metal_ecology]
- Sensitivity to alternative trees was not tested. [src: microbeatlas_metal_ecology] Only spot checks of AMRFinderPlus annotations were done, and the "other" metal category may include weaker hits. [src: microbeatlas_metal_ecology]
- A formal rarefaction curve across species-per-genus thresholds is still needed. [src: microbeatlas_metal_ecology] The report suggests a 1–2% prevalence threshold for future work. [src: microbeatlas_metal_ecology]

## [[summaries/module_conservation__REPORT|Fitness Modules x Pangenome Conservation]]

- The baseline core rate of ~81.5% limits the maximum observable enrichment. The +4.5pp difference is significant but modest in absolute terms. [src: module_conservation]
- Only 29 of 32 module organisms are covered. Cola, Kang and SB2B lack pangenome links because their species had too few genomes in GTDB for pangenome construction. [src: module_conservation]
- The upstream membership threshold affects which genes are in a module and could influence conservation composition. [src: module_conservation]
- The 90% and 50% class cutoffs are arbitrary conveniences, not biologically motivated. [src: module_conservation]
- Essential genes are absent from modules by construction. [src: module_conservation]

## [[summaries/neon_mag_functional_discovery__REPORT|NEON Metagenome Lineage Novelty and Functional Ecology]]

- The novelty–pH result cannot separate biological novelty from database coverage without full-length 16S phylogeny against an unbiased reference. [src: neon_mag_functional_discovery]
- The unregistered nested soil model, which would test the pH × horizon interaction, is left for follow-up. [src: neon_mag_functional_discovery]
- The H4b per-MAG analysis rests on a habitat-biased gap in the per-gene annotation tables, which excluded 173 of 246 target MAGs. [src: neon_mag_functional_discovery] The cohort is a non-random 30% subset: 73 of a 246-MAG target. [src: neon_mag_functional_discovery]
- Five soil genera with strong prior relevance to monoterpene or lactone catabolism returned no MAGs with per-gene KO data. [src: neon_mag_functional_discovery]
- The report treats the dissected pathway-class distribution as a lower bound, because the full sub-Arctic peat soil cohort likely contains additional novel limonene-pathway carriers hidden by the annotation-coverage gap. [src: neon_mag_functional_discovery]

## [[summaries/nmdc_community_metabolic_ecology__REPORT|Community Metabolic Ecology via NMDC × Pangenome Integration]]

- All 33 Freshwater samples lacked paired metabolomics. They were excluded from H1 and used only in the pathway-based PCA. [src: nmdc_community_metabolic_ecology] H1 is effectively a soil-only test, and freshwater community-scale BQH dynamics are untested. [src: nmdc_community_metabolic_ecology] In addition, 95% of H1 samples came from one study. [src: nmdc_community_metabolic_ecology] The report proposes obtaining or generating metabolomics for the 33 Freshwater NMDC samples to test whether BQH dynamics differ between aquatic and terrestrial communities, which it calls a key open question given their strikingly different pathway completeness profiles. [src: nmdc_community_metabolic_ecology]
- The H1 dataset is effectively single-study. The report proposes replication in additional NMDC studies with paired taxonomy and metabolomics to test whether the leucine and arginine signals generalise beyond the current cohort. [src: nmdc_community_metabolic_ecology]
- Most individual pathway correlations were not significant after FDR correction, and arginine lost significance in the Soil-only analysis. [src: nmdc_community_metabolic_ecology] Methionine's effect was limited by sample size. [src: nmdc_community_metabolic_ecology]
- The tyrosine explanation is a hypothesis, not a tested result. [src: nmdc_community_metabolic_ecology]
- Abiotic features (such as pH, temperature and total organic carbon) were all NaN (not a number) in the 174-sample analysis matrix. This prevented partial correlations controlling environmental gradients that could confound H1 and H2. [src: nmdc_community_metabolic_ecology] The report proposes including pH, temperature and total organic carbon in a partial correlation or mixed-effects model once NMDC abiotic data are populated for the metabolomics-overlap samples, to strengthen the H1 signal or identify confounders. [src: nmdc_community_metabolic_ecology]
- GapMind completeness indicates gene presence, not expression. Transcriptomics would be needed to test whether expressed biosynthesis correlates more strongly with metabolite pools. [src: nmdc_community_metabolic_ecology] The report proposes pairing metatranscriptomics with metabolomics in a subset of NMDC samples to compare expressed pathway completeness, genomic potential and metabolite abundance, testing whether expression rather than gene presence drives the BQH signal. [src: nmdc_community_metabolic_ecology]
- An isoleucine/leucine substring collision was found by automated review and corrected in NB04 cell-14 with first-match-wins. Reported results reflect the corrected run. [src: nmdc_community_metabolic_ecology]
- NMDC KEGG compound IDs (identifiers) have a 2% annotation rate, limiting KEGG-based matching. [src: nmdc_community_metabolic_ecology] Cysteine, histidine and lysine remain untestable because their compounds were not detected. [src: nmdc_community_metabolic_ecology] metabolomics_gold currently lacks KEGG compound annotations for these three pathways. [src: nmdc_community_metabolic_ecology] The report proposes improving those annotations to expand the H1 test set from 13 to 16 testable pathways and improve statistical power. [src: nmdc_community_metabolic_ecology]
- The 61 samples with Unknown ecosystem likely represent a mix of soil subtypes or sediment environments. [src: nmdc_community_metabolic_ecology] The report proposes resolving their habitat identity via NMDC ENVO (Environment Ontology) annotations or study-level metadata, which could improve H2 power and reveal finer-scale metabolic niche structure. [src: nmdc_community_metabolic_ecology]
- The chorismate correlation (r = −0.038) should be read cautiously. Its proxies are upstream intermediates that reflect precursor availability rather than chorismate pool size. [src: nmdc_community_metabolic_ecology]
- For ~1,352 Centrifuge taxa matching multiple GTDB clades, one representative clade was chosen by alphabetical tiebreaking on gtdb_species_clade_id, documented in NB03 cell-17. [src: nmdc_community_metabolic_ecology] Genus-proxy-ambiguous taxa account for ~6.5% of mapped abundance, which bounds sensitivity to this choice. [src: nmdc_community_metabolic_ecology]
- The report suggests study-level random effects for future multi-study analyses. [src: nmdc_community_metabolic_ecology]

## [[summaries/nmdc_context_audit__REPORT|NMDC Context Audit]]

- The evidence is consistent with the overloaded label driving sub-optimal resource selection. This is inferred from the gap analysis and prior-project usage skew, not from a directly observed wrong choice. [src: nmdc_context_audit]
- Wasted time and compute and weakened conclusions are plausible consequences of such mistakes, not observed outcomes. [src: nmdc_context_audit]
- Provenance classes are inferred from schema, table properties, tenant metadata and prior project usage. No ingestion manifest is exposed in the catalog. [src: nmdc_context_audit]
- kbase.nmdc_* database descriptions are access-restricted, so some metadata, such as steward-authored notes, could not be captured. [src: nmdc_context_audit]
- Completeness is assessed relative to snapshot timestamps. The audit did not compare against live upstream NMDC or NCBI record counts, which would need external API (application programming interface) calls and were out of scope. [src: nmdc_context_audit]
- The recommended fixes are for review and are not yet applied. [src: nmdc_context_audit]

Next analyses proposed by the report:
- Apply the schema-page and berdl skill NMDC module recommendations and measure whether new NMDC projects reach the right resource faster. [src: nmdc_context_audit]
- Add a lightweight currency/provenance annotation to berdl_inventory.py output so disambiguation is dynamic, not just documentary. [src: nmdc_context_audit]
- Extend the provenance-audit method to other overloaded labels in the KBase Data Lakehouse, such as any tenant co-hosting external mirrors. The report asserts that the six-class framework generalizes. [src: nmdc_context_audit]
- Diff nmdc.metadata and nmdc.ncbi_biosamples against live upstream record counts to quantify completeness lag precisely. [src: nmdc_context_audit]

## [[summaries/oak_ridge_cultivation_gap__REPORT|What Metabolic Functions Does the Cultured Collection Miss?]]

- The MAG side was first scoped to 623 ORFRC-specific MAGs in enigma_coral. Their assembly FASTAs were inaccessible from JupyterHub. The report therefore pivoted to pan-subsurface MAGs, so its findings concern subsurface systems generally, not Oak Ridge specifically. [src: oak_ridge_cultivation_gap] The report says this is arguably more generalizable but means results do not directly measure the cultivation gap at Oak Ridge. [src: oak_ridge_cultivation_gap]
- Much of the cultured-versus-MAG asymmetry reflects genome-size disparity, and the 7,669 cultured-enriched KOs largely reflect it. [src: oak_ridge_cultivation_gap]
- A genome-size-normalized analysis, for example comparing only KOs within size-matched phyla, would isolate cultivation selection from genome streamlining. It was not performed. [src: oak_ridge_cultivation_gap]
- The effect of excluding Patescibacteria is a prediction, not a measured result. [src: oak_ridge_cultivation_gap]
- MAGs are less complete than isolates (mean completeness 78.7% in the QC-filtered cohort), so some KOs scored absent may lie in the missing 20% of the genome. [src: oak_ridge_cultivation_gap] This makes the 813 MAG-enriched KOs a conservative estimate whose true count is likely higher, while some cultured-enriched KOs may be false positives. [src: oak_ridge_cultivation_gap]
- Systematic annotation-pipeline sensitivity differences could bias the comparison, though KO-level comparison is more robust than pathway-level. [src: oak_ridge_cultivation_gap]
- The cultured collection spans 20+ years of isolation primarily at ORFRC, while MAGs span global subsurface sites, so composition differences may reflect geography as much as cultivation bias. [src: oak_ridge_cultivation_gap]
- The NiFe-hydrogenase result may reflect KO assignment conflating hydrogenase groups. [src: oak_ridge_cultivation_gap]
- Methanogenesis markers were too rare in both cohorts to give a meaningful signal. [src: oak_ridge_cultivation_gap]

### Next analyses the report proposes

- Genome-size-normalized analysis: repeat the comparison in phyla represented in both cohorts, with size-matched genomes, to separate cultivation selection from genome streamlining. [src: oak_ridge_cultivation_gap]
- ORFRC-specific MAG comparison: when CORAL assembly FASTAs become accessible from JupyterHub (or via MinIO/CTS), annotate the 623 ORFRC-specific MAGs to produce a site-matched cultivation-coverage table. [src: oak_ridge_cultivation_gap]
- Horizontal acquisition: cross-referencing the MAG-only functions with the horizontal gene transfer (HGT) analysis of Gios et al. (2025) could reveal which of them were horizontally acquired. [src: oak_ridge_cultivation_gap]
- Accessory genome analysis: compare plasmid-borne and prophage-borne content between cohorts using the pangenome's bakta annotations, to test the Goff et al. (2024) prediction that MGE-borne metal resistance is specifically depleted in cultured isolates. [src: oak_ridge_cultivation_gap]
- Cross-site generalization: apply cultivation_bias_diagnostic() to other KBase Data Lakehouse sites with both cultured and MAG collections, to test whether the porewater-bias signature is universal across subsurface environments. [src: oak_ridge_cultivation_gap]

## [[summaries/pangenome_openness__REPORT|Pangenome Openness Analysis]]

- Sample size is limited to species with both pangenome statistics and ecotype analysis results. [src: pangenome_openness]
- Openness is a single summary metric that may not capture the full complexity of pangenome structure. [src: pangenome_openness]
- Environment and phylogeny effects come from partial correlations that may not fully disentangle confounded variables. [src: pangenome_openness]
- The upstream ecotype analysis may have limited statistical power for species with few genomes. [src: pangenome_openness]

Proposed next analyses:
- Stratify by gene function, asking whether open pangenomes show environment effects specifically in L (mobile) or V (defense) categories. [src: pangenome_openness]
- Test alternative openness metrics: auxiliary fraction, Heap's law alpha, or pangenome fluidity. [src: pangenome_openness]
- Test an openness x lifestyle interaction, such as open pathogens versus open environmental species. [src: pangenome_openness]

## [[summaries/paperblast_explorer__REPORT|PaperBLAST Data Explorer — Characterizing Literature Coverage Bias in Protein Sequence Space]]

Domain assignment used name heuristics, and 14,798 organisms stayed "Unknown". The heuristic classified 35% of organisms as Unknown, and the report says a formal taxonomy lookup would improve accuracy. SwissProt coverage is limited to entries matched to PMC open-access literature. Only 19% of SwissProt is in PaperBLAST, likely because many entries lack matching PMC full text, so curated knowledge exists for proteins PaperBLAST cannot connect to. [src: paperblast_explorer]

Text-mined mentions do not imply functional characterization. The report suggests the 65.6% of genes with 1 paper likely include many incidental mentions. PaperBLAST mines full text only from PubMed Central. Paywalled papers are missed, which biases against fields and journals with lower open-access rates. The report has no negative controls, so it cannot easily separate genuinely unstudied genes from genes whose literature text mining missed. The 50% identity cutoff for "protein family" is conventional but arbitrary and not a universal biological boundary. [src: paperblast_explorer]

The report's clustering was run as a CTS job on 815K sequences at 90/50/30% identity. [src: paperblast_explorer]

The report proposes five next analyses:

- Cross-reference with the Fitness Browser through the 130K VIMSS links, to find fitness-important genes that lack literature. [src: paperblast_explorer]
- Replace the heuristic domain classification with an NCBI taxonomy lookup, to quantify Bacteria/Archaea/Eukarya/Virus coverage accurately. [src: paperblast_explorer]
- Run a temporal trend analysis of literature concentration, asking whether a broader or narrower set of genes is studied each year. [src: paperblast_explorer]
- Characterize the 5,218 dark protein families with AlphaFold structure prediction and domain annotation, to infer putative functions. [src: paperblast_explorer]
- Build a gene-gene co-citation network from genepaper data, to identify functionally related but differentially studied gene clusters. [src: paperblast_explorer]

## [[summaries/pathway_capability_dependency__REPORT|Metabolic Capability vs Dependency]]

- The conservation gap between Active Dependencies and Latent Capabilities is small, which the report attributes to near-complete, well-annotated core genomes in its 7 model organisms; only 7 of 48 Fitness Browser organisms have GapMind data. [src: pathway_capability_dependency]
- The median importance threshold splits pathways about 50/50 by construction, and the finding that all Latent Capabilities become important under some condition may partly reflect inevitable threshold crossing. Calibrating against an independent validation set, such as known essentials from essential_metabolome, would give a more defensible threshold. [src: pathway_capability_dependency]
- Genes without KEGG annotations, or with incorrect ones, are missed, which may underestimate the true number of genes per pathway. [src: pathway_capability_dependency]
- Condition-type stratification only partly addresses the fact that laboratory RB-TnSeq does not capture the full range of natural selective pressures. [src: pathway_capability_dependency]
- The report does not assess cofactor biosynthesis, lipid metabolism or secondary metabolism. [src: pathway_capability_dependency]
- Genome count confounds pathway-variation counts, so the partial correlations are the controlled estimates. Partial correlations mitigate but do not fully eliminate the sampling bias that species with more genomes show more pathway variation and ecotypes. [src: pathway_capability_dependency]
- Full phylogenetic independent contrasts were not computed, although correlations were controlled for genome count and checked within taxonomic groups. [src: pathway_capability_dependency]
- Metabolic ecotypes may partly reflect intra-species phylogenetic structure, given that phylogeny dominates gene content in 60.5% of species in ecotype_analysis. [src: pathway_capability_dependency]
- The fixed 50% distance threshold for ecotypes is a simplification, and other thresholds would give different counts. The median of 4 ecotypes per species is an order-of-magnitude estimate. [src: pathway_capability_dependency]
- Genus-level significance holds in only 5 of 18 genera, and small within-genus samples limit power. [src: pathway_capability_dependency]
- The annotation-gap and salvage-route explanation for Incomplete but Important pathways is a suggestion. [src: pathway_capability_dependency]
- The H2 ecotype analysis against AlphaEarth niche breadth was not executed, and the 28% genome coverage would limit it. [src: pathway_capability_dependency]

## [[summaries/pgp_pangenome_ecology__REPORT|PGP Gene Distribution Across Environments & Pangenomes]]

- The report considers the acdS and pqqC enrichment ORs (7.0 and 2.9) likely underestimates, because many soil isolates carry broader "environmental" labels. [src: pgp_pangenome_ecology]
- ncbi_isolation_source is noisy and NCBI is heavily biased toward clinical and host-associated isolates. [src: pgp_pangenome_ecology]
- Name-only gene detection misses genes annotated only by product description or with variant names, particularly less-characterized PGP genes. [src: pgp_pangenome_ecology]
- There was no functional validation: an annotated pqqC cluster is not necessarily functional, and truncations, frameshifts and pseudogenization are not filtered. [src: pgp_pangenome_ecology]
- A phylum-plus-soil logistic model (Model 3) for ipdC failed through quasi-complete separation, caused by ipdC's rarity (214 species, 1.9%). Conclusions therefore rest on Models 1 and 2. [src: pgp_pangenome_ecology] Only 214/11,272 species carry ipdC, which limits power for the stratified H4 analysis. [src: pgp_pangenome_ecology]
- The soil reversal (OR = 0.30, p = 0.02) should be treated as hypothesis-generating rather than conclusive. [src: pgp_pangenome_ecology]
- GapMind trp and tyr completeness scores both proxy overall pathway completeness. Controlling for genome size or total pathway count would be needed to isolate specific coupling. [src: pgp_pangenome_ecology] A better H4 test would control for genome completeness (size, COG coverage, clusters of orthologous groups) to separate aromatic-pathway effects from general metabolic capacity. [src: pgp_pangenome_ecology]
- The RESEARCH_PLAN estimated ~1,913 nifH clusters, but the actual count was 2,756 (43% higher). The report attributes this to growth of the GTDB r214 pangenome and says it affects no analysis. [src: pgp_pangenome_ecology]
- Proposed next step: determine whether pqqC and acdS are physically co-located (same island or operon) or occur at separate loci, to separate operon linkage from independent co-selection. [src: pgp_pangenome_ecology]
- Proposed next step: compare marine/aquatic diazotrophs, including cyanobacteria and Azotobacter, with legume-symbiotic rhizobia and free-living soil diazotrophs in genome structure and PGP trait co-occurrence. [src: pgp_pangenome_ecology]
- Proposed next step (controlled H4 test): regress ipdC presence on trp completeness while controlling for genome-wide pathway completeness (number of complete pathways or genome size), to isolate the aromatic-amino-acid-specific signal from global metabolic capacity. [src: pgp_pangenome_ecology]
- Proposed next step: a focused study of hcnA-C phylogeny and co-occurrence with biocontrol phenotypes. [src: pgp_pangenome_ecology]
- Proposed next step: cross-reference species carrying pqqC + acdS + hcnC with commercial inoculant strains, to assess whether the genomic signature predicts inoculant efficacy. [src: pgp_pangenome_ecology]

## [[summaries/phage_defense_arsenal__REPORT|Pan-Bacterial Anti-Phage Defense Arsenal — Distribution, Arms Race, and Syndromes]]

### Detection caveats

The report attributes DISARM's near-baseline core fraction almost certainly to detection artefact. The DrmB SNF2 helicase Pfam anchor (PF00176) is a widespread housekeeping-helicase domain, and it inflates the DISARM cluster set with non-mobile SNF2 helicases. A DISARM-specific refinement using PADLOC's MacSyFinder-style HMM+context rules would remedy this. The DISARM arms-race and syndrome results survive this caveat because they use species-level presence/absence, not per-cluster core/auxiliary calls. The CRISPR over-counting from description matching is a further detection caveat. Prevalence numbers should be read as upper bounds. The combined eggNOG OR Pfam presence set used for syndromes favors recall, so CRISPR-Cas syndromes may be slightly underestimated in specificity but not in significance. Retron detection uses only RVT_1 (PF00078), a broad reverse-transcriptase Pfam. Housekeeping-helicase false positives inflate DISARM and reduce retron specificity. [src: phage_defense_arsenal]

### Sampling and inference caveats

Requiring ≥5 genomes reduces the bacterial analysis set to 7,323 species (26 % of 27,690 pangenome species), which biases it toward well-sampled, culturable, high-priority organisms. The universal-phylum arms-race pattern applies within this set. Extrapolation to the full 293K-genome tree, which includes many metagenome assembled genomes (MAGs) from environmental samples, is plausible but untested. Partial correlation and the GLM control for phylum categorically but not for finer phylogenetic structure. The report calls categorical control a coarse-grained analog and leaves open whether the arms race is independent of shared ancestry or partly a within-genus pattern amplified to appear cross-phylum. [src: phage_defense_arsenal]

### Proposed next analyses

- Refine broad-marker detection for Retron, DISARM and Gabija with PADLOC's MacSyFinder-style operon-level rules (multi-Pfam plus gene-order constraints). [src: phage_defense_arsenal] The report predicts this would fix the DISARM accessory-enrichment result and sharpen the syndrome and arms-race analyses without changing the qualitative conclusions. [src: phage_defense_arsenal]
- Extend detection to 20+ defense systems using DefenseFinder/PADLOC HMMs, including CRISPR-Cas subtypes, Zorya, Thoeris, Wadjet, Druantia, pAgo, PARIS, ThsA-ThsB and defense-associated antitoxin cassettes. [src: phage_defense_arsenal] The report expects the focused 7-system panel to generalize, and says a larger panel would enable a defense-repertoire principal-component analysis and genus-level clustering of defensive phenotype. [src: phage_defense_arsenal]
- Refit the negative-binomial GLM with the GTDB tree as a phylogenetic covariance structure, for example with phyr::pglmm, as a stronger arms-race test. [src: phage_defense_arsenal]
- Follow up R-M Type II × Gabija (OR = 24): compare species carrying only R-M Type II with those carrying both, then test for a quantitative fitness advantage from Gabija in phage-challenge experiments in Escherichia coli or Bacillus subtilis. [src: phage_defense_arsenal]
- Add an environment layer, cross-referencing defense repertoires with NCBI-env isolation source or AlphaEarth embeddings to test whether defense syndromes are habitat-specific. [src: phage_defense_arsenal] The report deferred this third pillar at the plan-review checkpoint. [src: phage_defense_arsenal]
- The report suggests exploring which covariates predict the variation in effect size across phyla. [src: phage_defense_arsenal] It also says the R-M Type II–Gabija pairing merits mechanistic follow-up. [src: phage_defense_arsenal]

## [[summaries/phb_granule_ecology__REPORT|Polyhydroxybutyrate Granule Formation Pathways — Distribution Across Clades and Environmental Selection]]

- **Failed PHA synthase class analysis:** all 11,792 phaC clusters were classified "other_pfam", because eggNOG gives domain names, not Pfam accession IDs. The report says this remains a limitation. [src: phb_granule_ecology]
- **Metadata sparsity:** 34.9% of species have "other_unknown" as primary environment, so enrichment may underestimate the true signal. [src: phb_granule_ecology]
- **AlphaEarth coverage:** only 28% of genomes (83K/293K) have embeddings, which may skew niche breadth toward better-sampled lineages. [src: phb_granule_ecology]
- **NMDC limits:** its abiotic values are point-in-time measurements rather than measures of temporal variability, which limits direct testing of the feast/famine hypothesis. NMDC studies are also biased toward terrestrial/soil environments. [src: phb_granule_ecology]
- **Genome quality:** the pangenome mixes complete genomes and MAGs, which may differ in gene detection rates. [src: phb_granule_ecology]
- **Proposed next steps:** phylogenetic logistic regression or independent contrasts for the environmental analysis [src: phb_granule_ecology], and a phaC gene tree to identify incongruent HGT branches directly. [src: phb_granule_ecology]

## [[summaries/pitfalls|KBase Data Lakehouse: Common Pitfalls & Gotchas]]

- The Crohn's-disease results are one project's. The report flagged rebuilding Pillar 1 on a functional feature matrix as future work and did not perform it. [src: pitfalls]
- The Tier-A shrinkage from 33 to 3 depends on the independent evidence stream used in that project. [src: pitfalls]
- BROADCAST gave only an 8% improvement there. [src: pitfalls]
- The report proposes validating PA14-based assay results against ExoS+ strains before generalizing to CF. [src: pitfalls]
- Species/strain resolution for the ENIGMA bridge may need metagenomes or an ASV reclassification pipeline. [src: pitfalls]

## [[summaries/plant_microbiome_ecotypes__REPORT|Plant Microbiome Ecotypes — Compartment-Specific Functional Guilds and Their Genetic Architecture]]

The Phase 2 refined 17-marker panel removed ubiquitous bacterial functions, and the negative controls improved. Plant-associated species still stayed mostly dual-nature (78.7%). The report describes this as persistent marker co-occurrence under the stricter panel. This section does not treat it as established biological duality. It also finds a genome-size gradient that the headline rate hides. [src: plant_microbiome_ecotypes]

### Why the panel was refined

The Phase 1 91-marker panel included ubiquitous bacterial functions (flagella, chemotaxis, T6SS, biofilm, quorum sensing, T2SS). These classified even *Escherichia* and *Salmonella* as 100% dual-nature. NB08 negative controls showed the same for non-plant genera: *Escherichia*, *Salmonella* and *Clostridioides* were 100% dual-nature, and *Staphylococcus* was 98%. The report attributes this to markers such as flagella, chemotaxis, biofilm, quorum sensing and secretion systems being ubiquitous across bacteria. [src: plant_microbiome_ecotypes] See [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]].

### The refined panel

Phase 2 reduced the panel to 17 plant-specific markers (9 PGP, plant growth promoting, and 8 pathogenic). It also applied KEGG module completeness gating to multi-gene systems. The removed categories were flagella, chemotaxis, T6SS, biofilm, quorum sensing and T2SS, which had only 1.2–2.4× enrichment in plant versus non-plant species. [src: plant_microbiome_ecotypes] The gates were:

| Module | System | Minimum genes |
|---|---|---|
| M00175 | nitrogen fixation | ≥2 [src: plant_microbiome_ecotypes] |
| M00332 | T3SS (type III secretion system) | ≥3 [src: plant_microbiome_ecotypes] |
| M00333 | T4SS | ≥3 [src: plant_microbiome_ecotypes] |

Gating had very different effects by system:
- T3SS: positive species fell from 10,300 to 1,661 (−8,855 false positives, 86% reduction). [src: plant_microbiome_ecotypes]
- Nitrogen fixation: nif-positive species fell by 346 (14% reduction). [src: plant_microbiome_ecotypes]
- T4SS: the impact was minimal, because most hits were already multi-gene. [src: plant_microbiome_ecotypes]

The report documents T3SS as having a dual interpretation, so its classification is context-dependent. [src: plant_microbiome_ecotypes]

### Refined classification and controls

Across the refined cohort of 25,660 species, 12,463 (48.6%) were dual-nature, 6,272 (24.4%) pathogenic, 3,394 (13.2%) beneficial and 3,531 (13.8%) neutral. Among the 1,115 plant-associated species, 878 (78.7%) were dual-nature, 108 (9.7%) pathogenic, 94 (8.4%) beneficial and 35 (3.1%) neutral. [src: plant_microbiome_ecotypes]

The negative controls improved. Escherichia, which was ubiquitously dual-nature in Phase 1, was 25% PGP-only. Salmonella was 0% PGP-only, Staphylococcus 18% and Mycobacterium 6%. Positive controls were mostly beneficial or dual-nature: Rhizobium 97%, Bradyrhizobium 100%, Azospirillum 100% and Mesorhizobium 99%. [src: plant_microbiome_ecotypes]

### Dual-nature persists under the stricter panel

Under the refined panel, 878 of 1,115 plant-associated species (78.7%) were dual-nature. The report explains this by the remaining markers co-occurring in plant-associated genomes. Their prevalences among plant-associated genomes were phosphate solubilization 57.9%, CWDE cellulase 63%, phenazine 63% and T4SS 45.8%. [src: plant_microbiome_ecotypes] This explanation is the report's interpretation of those prevalences.

### Sensitivity to secretion-system classification

Reclassifying T3SS, T6SS and T2SS from "pathogenic" to "colonization" markers changed 16.4% of dual-nature species to PGP-only. Plant-associated species still stayed 86.0% dual-nature, so the finding does not rest only on secretion-system annotations. [src: plant_microbiome_ecotypes]

In the marker-driver analysis, the most prevalent pathogenic markers in dual-nature species were T6SS products (64%), T2SS (55%), chemotaxis (52%) and T3SS products (50%). The most prevalent PGP markers were quorum sensing (49%), flagella (40%) and phenazine (34%). Chemotaxis and flagella are general motility functions, and they contribute substantially to the dual-nature classification. [src: plant_microbiome_ecotypes]

### Genome-size gradient

Genome size, measured as gene cluster count, correlates moderately with total marker count (r=0.44, p<1e-300). Larger genomes therefore accumulate more markers by chance. Among plant-associated species, the dual-nature rate was 54% in the bottom genome-size quartile and 87% in the top three quartiles, measured directly on refined cohort data. The adversarial-review disposition table separately records a quartile analysis of 54% dual-nature in the bottom quartile versus 87% in the "top" group, and calls the observational genome-size gradient confirmed. [src: plant_microbiome_ecotypes]

Genome-size normalization shifts 33% of dual-nature species to neutral. This is meaningful but does not eliminate the dual-nature pattern. The report states the shift as ~33% and concludes that the 78.7% headline masks a real gradient, and that the gradient is observational rather than model-dependent. [src: plant_microbiome_ecotypes] See [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

The report closed its adversarial-review issues in follow-up notebooks and a close-out commit. It also lists the data tables it used and states several limits that remain. The closure is the report's own account of its work. [src: plant_microbiome_ecotypes]

### Adversarial-review closure

Three fixable issues were resolved in notebooks NB13–NB15. They were the tautological genus-level validation, the original zero-hit Pfam query (documented as a limitation), and the NB12 subclade genome-ID mismatch. Four statistical controls that the research plan specified but Phase 1 had not run were also completed: C1, C4, I1, and within-genus label shuffling. The report states that all five issues from the paired adversarial review of 2026-04-24 were closed on 2026-04-25. NB08 separately reports twelve additional analyses that addressed concerns raised during adversarial review. [src: plant_microbiome_ecotypes]

For the wider review framework, see [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline]].

### Close-out of research-plan deviations

Four gaps between the plan and its execution were closed in commit `8f9086e`. The report states that all four are formally closed and that the plan is fully reconciled with execution. [src: plant_microbiome_ecotypes]

- NB04's genus-level logistic-regression cell called bare `logit(...)`, but the import was `import statsmodels.formula.api as smf`, so the call should have been `smf.logit(...)`. The cell now points readers to NB14's cluster-robust GLM as the canonical Phase 2b answer. The original code is kept verbatim in a fenced block for chronology. [src: plant_microbiome_ecotypes]
- NB13 was planned as a co-occurrence network expansion. It was re-scoped to validation, Pfam and subclade fixes when the review found higher-priority methodological issues. [src: plant_microbiome_ecotypes]
- The complementarity sub-item (`complementarity_v2.csv`) was kept and run in NB14 Cell 5, which closed H3's I1 issue. [src: plant_microbiome_ecotypes]
- The remaining NB13 sub-items are deferred as exploratory enhancements. The H3 verdict does not depend on them. [src: plant_microbiome_ecotypes]

### Novelty claim

The report describes its classification of 25,660 bacterial species into plant-interaction cohorts, using pangenome-scale marker genes, as the first systematic classification at this scale. It contrasts this with earlier studies of tens to hundreds of genomes. [src: plant_microbiome_ecotypes]

### Data sources

The report drew on the following tables.

| Database | Tables | Use |
|---|---|---|
| `kbase_ke_pangenome` | `genome`, `gene_cluster`, `pangenome`, `gtdb_taxonomy_r214v1`, `gtdb_metadata`, `bakta_annotations`, `bakta_pfam_domains`, `eggnog_mapper_annotations`, `gapmind_pathways` | Core pangenome data, functional annotations, pathway predictions [src: plant_microbiome_ecotypes] |
| `kbase_ke_pangenome` | `ncbi_env` | Environmental metadata for genome classification [src: plant_microbiome_ecotypes] |
| `kbase_ke_pangenome` | `interproscan_domains`, `interproscan_go`, `interproscan_pathways` | InterProScan domain hits, GO terms and MetaCyc pathways for novel ortholog group (OG) annotation (Phase 2) [src: plant_microbiome_ecotypes] |
| `kbase_ke_pangenome` | `phylogenetic_tree`, `phylogenetic_tree_distance_pairs` | Within-species phylogenetic distances for subclade clustering (Phase 2) [src: plant_microbiome_ecotypes] |
| `kescience_mgnify` | `species`, `genome`, `gene_mobilome`, `gene_bgc`, `genome_kegg_module`, `genome_cog` | MGnify rhizosphere/soil genome catalogue: mobilome, biosynthetic gene cluster (BGC) and KEGG profiles (Phase 2) [src: plant_microbiome_ecotypes] |
| `kescience_bacdive` | `isolation`, `sequence_info`, `metabolite_utilization` | Strain-level isolation source and metabolic phenotypes [src: plant_microbiome_ecotypes] |
| `nmdc_arkin` | `taxonomy_features`, `study_table` | Community ecology co-occurrence data [src: plant_microbiome_ecotypes] |

### Limitations

- The marker set remains literature-curated. [src: plant_microbiome_ecotypes]
- Phylogeny versus ecology variance decomposition remains future work. [src: plant_microbiome_ecotypes]
- The dual-nature classification rests on gene presence. [src: plant_microbiome_ecotypes] Presence of both PGP and pathogenic markers does not show that both are expressed. Transcriptomic or experimental validation is needed to tell genuine lifestyle flexibility from annotation artifacts. One example is T6SS genes serving inter-bacterial competition rather than pathogenicity. [src: plant_microbiome_ecotypes] See [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts]].

### Proposed follow-up

The report proposes RNAseq under beneficial versus pathogenic conditions. This would show whether the two gene sets are co-expressed or differentially regulated. The NB11 17-genera core rhizosphere set and the species-level Tier-1 markers (nitrogen fixation, ACC deaminase, type III secretion system, T3SS) offer candidate organisms and gene targets for such experiments. [src: plant_microbiome_ecotypes]

- Plant-compartment classification rests on NCBI isolation_source metadata of variable quality, and only 7,995 of 293,059 genomes (2.7%) are plant-annotated. [src: plant_microbiome_ecotypes]
- Many markers (flagella, chemotaxis, biofilm, quorum sensing, secretion systems) are ubiquitous across bacteria and not plant-specific. [src: plant_microbiome_ecotypes]
- Chemotaxis and flagella contribute substantially to dual-nature classification. [src: plant_microbiome_ecotypes]
- The C-score PGP–pathogen exclusion test is structurally underpowered in the NMDC data. The report says dual-nature genera dominate under both marker panels, so it is not a panel artifact. [src: plant_microbiome_ecotypes] Only 80.7% of NMDC genera matched, and sensitivity to that loss was deferred. [src: plant_microbiome_ecotypes]
- GapMind core-level completeness scored 0% across all compartments, suggesting the threshold is too stringent. [src: plant_microbiome_ecotypes]
- 47 of 65 candidate species lack phylogenetic-tree coverage. The report calls this a database limit that leaves the H7 effect across all 65 species unestimable. [src: plant_microbiome_ecotypes]
- L1 bootstrap confidence intervals are biased near zero, and 100 bootstraps is small. [src: plant_microbiome_ecotypes] A full phylogenetic mixed model was intractable at 25K x 25K, so the genus-level GLM is a practical stand-in. [src: plant_microbiome_ecotypes] A permulation-style test against the full GTDB tree is the stricter follow-up. [src: plant_microbiome_ecotypes]
- Accessory-gene presence/absence subclade definitions and gene-content trees remain outstanding. [src: plant_microbiome_ecotypes]
- The report treats the T3SS dual interpretation as a context-dependent classification. [src: plant_microbiome_ecotypes]

## [[summaries/prophage_amr_comobilization__REPORT|Prophage-AMR Co-mobilization Atlas]]

- Distances are ordinal gene positions parsed from gene_id, not base pairs, so true genomic distances may differ. [src: prophage_amr_comobilization]
- Prophages are identified by keyword/Pfam matching on bakta_annotations, not by tools such as PHASTER or geNomad. This may include false positives such as phage-defense systems and miss divergent prophages. [src: prophage_amr_comobilization]
- Co-localization sampled 20 genomes per species. The report says exhaustive analysis of all 293K genomes would strengthen the findings. [src: prophage_amr_comobilization]
- The H1 effect is modest and heterogeneous, as described above. [src: prophage_amr_comobilization]
- H3 needs expanded fitness datasets. [src: prophage_amr_comobilization]
- Proposed next steps from the report:
  - Apply geNomad or PHASTER to genomes in the KBase Data Lakehouse and ingest a new table, to replace keyword detection with a validated tool and reduce false positives. [src: prophage_amr_comobilization]
  - Use scaffoldseq contig sequences to calculate true genomic distances instead of ordinal gene positions. [src: prophage_amr_comobilization]
  - Revisit H3 as Fitness Browser coverage expands, to test whether prophage-proximal AMR genes have distinct fitness costs. [src: prophage_amr_comobilization]
  - Use pangenome-level co-localization data to distinguish AMR genes mobilized by prophages, plasmids and ICEs. [src: prophage_amr_comobilization]
  - Analyze the WHO priority pathogen subset (K. pneumoniae, A. baumannii, P. aeruginosa, E. coli) in greater depth with all available genomes. [src: prophage_amr_comobilization]

## [[summaries/prophage_ecology__REPORT|Prophage Gene Modules and Terminase-Defined Lineages Across Bacterial Phylogeny and Environmental Gradients]]

The module calls rest on eggNOG functional annotations used as proxies, not dedicated tools such as geNomad or VIBRANT. This likely inflates prevalence by including domesticated remnants and bacterial homologs such as integrases, and the false positive rate is uncharacterized. Near-universal modules A, D and F may therefore reflect domesticated remnants rather than active prophages. Module definitions are validated for the core backbone (A, D, F) but less so for accessory functions (E, G). Genome size is the dominant predictor, and residual confounding cannot be excluded despite stratification and partial correlations. The PERMANOVA used a 1,773-species subsample with only 99 permutations. The NMDC burden is inferred from taxonomy, not measured directly, and rests on untested genus-level conservation. Environment metadata are sparse, coarse and 35% "other_unknown". The embedding subsample covers only 28% of genomes. The co-occurrence tests have limited within-phylum replication, and module B was testable in only 6 species. The 200-permutation null gives adequate but not exhaustive precision. The null TerL result means lineage-level environmental adaptation was not detected beyond host phylogeny. [src: prophage_ecology]

The report proposes these next analyses:
- Run geNomad or VIBRANT on representative genomes to estimate false positive and negative rates of the annotation-based approach and calibrate module prevalence. [src: prophage_ecology]
- Use sequential or partial PERMANOVA to quantify the unique environmental variance after controlling for phylogeny and genome size together, instead of testing each predictor independently. [src: prophage_ecology]
- Split future analysis into a core prophage backbone (A, D, F) and accessory functions (B, C, E, G). [src: prophage_ecology]
- Test the "arms race" hypothesis by asking whether anti-defense genes (Module G) co-localize with defense system genes in the same genomes. [src: prophage_ecology]
- Cross-reference environment-enriched modules with prophage induction triggers (SOS response, pH stress, temperature shifts) to explain the NMDC pH and temperature correlations. [src: prophage_ecology]
- Use NMDC longitudinal samples, if available, to test within-site changes in prophage burden over time, giving causal evidence beyond cross-sectional correlations. [src: prophage_ecology]

## [[summaries/pseudomonas_carbon_ecology__REPORT|Carbon Source Utilization Predicts Ecology and Lifestyle in Pseudomonas]]

- Classifiable isolation metadata covered only 64.2% of genomes (8,171/12,732). [src: pseudomonas_carbon_ecology] Clinical and other human isolates made up 33.0% and 13.0% of genomes. [src: pseudomonas_carbon_ecology] Keyword classification left ~6.7% "unknown" and ~29.1% "other", and misclassification could attenuate ecological signal. [src: pseudomonas_carbon_ecology]
- P. aeruginosa comprises 53% of all genomes (6,760/12,732) because of clinical importance. Many environmental species have <10 sequenced genomes, which affects the power of species-level comparisons. [src: pseudomonas_carbon_ecology]
- The environment classifier is only modestly predictive. [src: pseudomonas_carbon_ecology] GapMind's 62 pathways may be too coarse for strain-level niche differences within environmental species. [src: pseudomonas_carbon_ecology]
- The 62 pathways miss genus-specific capabilities, notably toluene, naphthalene and benzoate degradation central to P. putida ecology. [src: pseudomonas_carbon_ecology]
- The dominant PCA signal separates subgenera rather than lifestyles. [src: pseudomonas_carbon_ecology]
- The subgenus comparison used only 7 Pseudomonas s.s. species against 189 Pseudomonas_E species. [src: pseudomonas_carbon_ecology]
- Within Pseudomonas_E, lifestyle categories overlap substantially. [src: pseudomonas_carbon_ecology] Differences there are subtle, and the analyses do not explicitly control for phylogenetic non-independence. [src: pseudomonas_carbon_ecology]
- Majority-vote assignment of one environment per species obscures generalist species that inhabit multiple environments. [src: pseudomonas_carbon_ecology]

The report proposes these next analyses.
- Extend to aromatic degradation using KEGG modules for toluene, benzoate and naphthalene. [src: pseudomonas_carbon_ecology] The report hypothesizes these likely carry stronger environmental signal. [src: pseudomonas_carbon_ecology]
- Use phylogenetic generalized least squares (PGLS) or phylogenetic logistic regression with the GTDB species tree to test whether lifestyle-pathway associations persist after controlling for relatedness. [src: pseudomonas_carbon_ecology]
- Analyze within-species pathway variation to look for metabolic ecotypes, meaning subpopulations adapted to different niches. [src: pseudomonas_carbon_ecology]
- Cross-reference pathway predictions with random barcode transposon sequencing (RB-TnSeq) fitness data from kescience_fitnessbrowser to validate functionally important pathways. [src: pseudomonas_carbon_ecology]
- Move to genome-level prediction using the full 789K genome-pathway matrix with genome-specific isolation sources, to gain statistical power. [src: pseudomonas_carbon_ecology]

## [[summaries/respiratory_chain_wiring__REPORT|Condition-Specific Respiratory Chain Wiring in ADP1]]

- NDH-2 has no growth data, so compensation on glucose is untested directly. [src: respiratory_chain_wiring]
- Stoichiometry is theoretical, not measured flux. [src: respiratory_chain_wiring]
- The cross-species NDH-2 result is not significant and depends on the false-positive filter. [src: respiratory_chain_wiring] Only 4 organisms lack NDH-2 [src: respiratory_chain_wiring], and text-matching NDH-2 calls may be false positives or miss orthologs. [src: respiratory_chain_wiring]
- ACIAD3522 may not be a respiratory NADH dehydrogenase. [src: respiratory_chain_wiring]
- The ADP1 wiring may be species-specific. [src: respiratory_chain_wiring]
- The planned pangenome KO co-occurrence analysis was not performed, so NDH-2/Complex I co-occurrence across Acinetobacter species remains untested. [src: respiratory_chain_wiring]

Next steps the report proposes:

- Construct an ADP1 NDH-2 deletion mutant. This is the definitive test of the prediction that NDH-2 deletion makes Complex I essential on glucose. [src: respiratory_chain_wiring]
- Measure NADH/NAD⁺ ratios per carbon source. The flux-rate hypothesis predicts higher ratios in quinate-grown than glucose-grown cells, and metabolomics could test this. [src: respiratory_chain_wiring]
- Query the full KBase Data Lakehouse pangenome for NDH-2 (K03885) and Complex I (K00330-K00343) co-occurrence across 27K species to get a much larger sample. [src: respiratory_chain_wiring]
- Characterize ACIAD3522 as a true respiratory NADH dehydrogenase or a metabolic enzyme. [src: respiratory_chain_wiring]
- Reanalyze respiratory chain proteins in Stuani et al. (2014) quinate-versus-succinate proteomics, to test whether ADP1 upregulates Complex I on aromatic substrates and NDH-2 on glucose. [src: respiratory_chain_wiring]

## [[summaries/snipe_defense_system__REPORT|SNIPE Defense System in the KBase Data Lakehouse Pangenome]]

- eggNOG Pfam annotations may miss divergent SNIPE homologues. [src: snipe_defense_system]
- Only 54/4,572 DUF4041 clusters show Mug113 co-annotation, suggesting many SNIPE nuclease domains go undetected. [src: snipe_defense_system]
- Some DUF4041 hits may represent non-SNIPE proteins. [src: snipe_defense_system]
- AlphaEarth genome coverage is 28.4% and skewed toward environmental isolates. [src: snipe_defense_system]
- The planned comparison of COG V defense gene density in SNIPE versus non-SNIPE species could not be completed via REST API, because the 93M × 132M row join requires Spark Connect. [src: snipe_defense_system]
- The NMDC metagenome ecosystem breakdown was limited, because only 2 samples matched the API query format. The report suggests interactive MCP tool queries would improve coverage. [src: snipe_defense_system]

## [[summaries/soil_frontier_genomics__REPORT|Soil Microbial Dark Matter and the Clay Shield Null Result]]

### Negative R² is not fully diagnosed

The report states that its diagnosis of the negative R² is incomplete. All three model families predict worse than the training mean. [src: soil_frontier_genomics] Three causes have not been distinguished:
- Train/test distributional shift from spatial autocorrelation within GroupKFold folds. [src: soil_frontier_genomics]
- High-leverage outlier samples in test folds that dominate the mean squared error (MSE). [src: soil_frontier_genomics]
- Genuine unpredictability of functional gene counts from the measured predictors at global scale. [src: soil_frontier_genomics]

Only genuine unpredictability supports a strong biological null. Distributional shift or outlier leverage would indicate a modelling failure. [src: soil_frontier_genomics] So the "not supported" conclusion is weaker than a clean null.

### GDI validity

- GDI is a novel index without published precedent. [src: soil_frontier_genomics]
- The formula gives a GDI of 902 even with zero genomes (completeness = 0, denominator = 1). [src: soil_frontier_genomics]
- GDI conflates sampling gap and OTU richness, and the richness term alone could dominate it. [src: soil_frontier_genomics]
- Separate reporting of richness and completeness, with a 2D scatter, would be more interpretable. [src: soil_frontier_genomics]
- Forest (902.36) and Cropland (890.82) differ by 1.3%. Without bootstrap CIs they are not meaningfully distinguishable. [src: soil_frontier_genomics]
- The report recommends describing them as jointly the highest-GDI biomes, not as a ranked order. [src: soil_frontier_genomics]
- The +0.8 pH gap needs a reverse-causality check. Alkaline soils may have fewer database genomes because fewer such samples were ever sequenced, not because the microbes are harder to assemble or less studied. [src: soil_frontier_genomics]
- Controlling for the number of 16S samples in each pH bin before computing GDI would separate assembly/annotation gaps from sampling gaps. [src: soil_frontier_genomics]

### Pending work

1. Decompose the negative R² into distributional shift, outlier leverage, and true unpredictability. This requires a rerun with spatial blocking. [src: soil_frontier_genomics]
2. Compute a rarefaction-corrected GDI, using uniform 16S sequencing depth before the richness calculation. [src: soil_frontier_genomics]
3. Compute bootstrap 95% CIs on biome-level GDI rankings. This requires a raw-data rerun. [src: soil_frontier_genomics]
4. Control the pH discovery bias for the number of 16S samples per pH bin. [src: soil_frontier_genomics]
5. Report Forest versus Cropland GDI with uncertainty before claiming a ranked ordering. [src: soil_frontier_genomics]

## [[summaries/soil_metal_functional_genomics__REPORT|Soil Metal Concentrations Drive Functional Gene Shifts]]

### Status

The report is preliminary: Spearman correlation, db-RDA, and PGLS analyses are complete in NB01–NB04, while NB05 effect size and spatial validation and NB06 figures are pending. [src: soil_metal_functional_genomics]

All reported metal-COG associations are observational. [src: soil_metal_functional_genomics]

### db-RDA interpretation

The report cautions that conditional db-RDA R² = 0.799 may describe metals' explanation of residual rather than total community COG variance if project effects account for the majority of variance. [src: soil_metal_functional_genomics]

The unconditional db-RDA R² for metals alone without removing project effects is unreported and may be substantially lower than the conditional figure. [src: soil_metal_functional_genomics]

Reporting unconditional db-RDA R² (metals only, without project accession conditioning) remains pending. [src: soil_metal_functional_genomics]

### Multiple testing and confounding

The report describes 2,355 significant associations at FDR < 0.05 in 51,748 samples from 9 metals × 435 COGs = 3,915 tests as a high 60% discovery rate. [src: soil_metal_functional_genomics]

The report asserts that co-contaminating metals make tests non-independent, that Benjamini-Hochberg FDR correction assumes independent tests and is anti-conservative under positive correlation, and that true FDR is likely higher than reported. [src: soil_metal_functional_genomics]

Co-contamination is a significant confound because Cr, Cu, Pb, and Zn co-vary in many industrial soils. [src: soil_metal_functional_genomics]

Whether individual COG-metal associations are metal-specific or reflect a generic stress response to multi-metal contamination remains unresolved, with NB05 partial correlation models pending. [src: soil_metal_functional_genomics]

The report identifies the NB05 item 3 partial correlation model as the remedy for this confounding. [src: soil_metal_functional_genomics]

The pending partial correlation model is COG ~ Cr | Cu + Zn + Pb, intended to distinguish metal-specific from general responses. [src: soil_metal_functional_genomics]

Spearman ρ effect sizes have not been systematically reported across all 2,355 associations, and many associations may be statistically significant but biologically small. [src: soil_metal_functional_genomics]

The pending effect size audit will examine the ρ distribution across 2,355 associations and flag ρ < 0.05. [src: soil_metal_functional_genomics]

### Copper proximity

The copper-specific analysis matches soil samples to KBase genomes using a 10 km proximity criterion, at which many nearby genomes may not be co-located with copper measurements. [src: soil_metal_functional_genomics]

The report states that sensitivity analyses at 5 km and 20 km thresholds are needed before attributing COG-copper associations to measured sites. [src: soil_metal_functional_genomics]

Rerunning copper proximity analyses at 5 km and 20 km thresholds remains pending. [src: soil_metal_functional_genomics]

### Other pending work

The pending spatial autocorrelation validation will test Moran's I on residuals and use SEVM if significant. [src: soil_metal_functional_genomics]

Pending mechanistic classification will assign significant COGs to resistance, stress, membrane, energy, and unknown categories. [src: soil_metal_functional_genomics]

NB05 items 1–4 require re-running analyses from the `kescience_mgnify`/`kbase_ke_pangenome` Spark tables. [src: soil_metal_functional_genomics]

No local CSV output of Spearman ρ values or model residuals is available, so the pending validations cannot be completed without Spark access. [src: soil_metal_functional_genomics]

## [[summaries/t4ss_cazy_environmental_hgt__REPORT|T4SS-CAZy Environmental HGT]]

The analysis is preliminary: NB01–NB04 are complete, while NB05 threshold validation and NB06 manuscript figures are pending. All associations are observational, and mechanistic confirmation requires experimental validation. The ≤10 kb co-occurrence threshold is not yet validated. [src: t4ss_cazy_environmental_hgt]

Pending work:
- A synteny threshold permutation test, which requires Spark unfiltered data. [src: t4ss_cazy_environmental_hgt]
- BLAST validation of Node_4915, which requires BLAST against NCBI nr. [src: t4ss_cazy_environmental_hgt]
- A housekeeping gene null baseline. [src: t4ss_cazy_environmental_hgt]
- Biome enrichment factorisation, θ = OR(T4SS-CAZy) / [OR(T4SS) × OR(CAZy)]. [src: t4ss_cazy_environmental_hgt]

## [[summaries/thermodynamic_impact__REPORT|Thermodynamic Impact of OPAM2 pKa Predictions on Metabolic Modeling]]

All models were gapfilled on complete media, which may mask thermodynamic infeasibilities that would emerge under minimal media conditions. The phenotype prediction results (NB08) highlight this: TMFA blocks growth on all alternative carbon sources. [src: thermodynamic_impact]

- The diverse organism analysis used LP-relaxed TMFA without integer variables for tractability. Full MILP TMFA may reveal additional direction-locking effects, although the E. coli analysis suggests these are minor. [src: thermodynamic_impact]
- TMFA used default concentration bounds of 1 µM – 10 mM, and organism-specific metabolomics could shift some reactions across the feasibility boundary. [src: thermodynamic_impact]
- MILP solutions came from GLPK, which may find different optima than commercial solvers (Gurobi, CPLEX) in degenerate solution spaces. [src: thermodynamic_impact]
- The study did not experimentally validate pKa accuracy. [src: thermodynamic_impact]
- The phenotype panel of 12 carbon sources captures a limited phenotypic space. [src: thermodynamic_impact]

## [[summaries/truly_dark_genes__REPORT|Truly Dark Genes — What Remains Unknown After Modern Annotation?]]

- Gene length confound: short genes are harder to annotate and to measure fitness for, so the length difference (d = −0.432) may partly explain other differences between truly dark and annotation-lag genes. [src: truly_dark_genes]
- Some strong fitness phenotypes may reflect polar effects on downstream genes rather than the truly dark gene's own function. [src: truly_dark_genes]
- Proposed next step: run AlphaFold2/ESMFold on the top-100 candidates and search Foldseek for remote structural homologs. [src: truly_dark_genes] The report calls this the most promising path to annotation for sequences with no detectable sequence homology [src: truly_dark_genes], and the next frontier for these candidates. [src: truly_dark_genes]
- Proposed validation: motility assays for PV4/5210953 [src: truly_dark_genes] and nitrogen-limitation assays for ANA3/7026383. [src: truly_dark_genes] Mobile-CRISPRi could enable rapid functional testing across organisms. [src: truly_dark_genes]
- Proposed: a focused Methanococcus analysis using high cofitness signals (r > 0.97) to map operonic structure and predict functions of archaeal-specific hypothetical proteins. [src: truly_dark_genes]

## [[summaries/webofmicrobes_explorer__REPORT|Web of Microbes Data Explorer]]

- The snapshot has no consumption data, and the GNPS2 version may have it. [src: webofmicrobes_explorer]
- The data are small (37 organisms, 5 projects) and from a single laboratory. [src: webofmicrobes_explorer] 37 organisms (20 experimental) is too few for statistical analyses across organism groups. [src: webofmicrobes_explorer]
- The 2018 Wayback Machine snapshot may not reflect current WoM. The report expects the GNPS2 version or Northen lab internal datasets to be substantially richer. [src: webofmicrobes_explorer]
- The E. coli BW25113 data are only 12 observations in one medium. [src: webofmicrobes_explorer]
- The Synechococcus match is genus-level only. [src: webofmicrobes_explorer]
- Formula-only ModelSEED matches are ambiguous, and 81 compounds are unmatched. [src: webofmicrobes_explorer]
- The GapMind link is blocked and needs a lookup table. [src: webofmicrobes_explorer]
- The report proposes using novelty rate as a phenotype against pangenome content. [src: webofmicrobes_explorer]
- The report suggests the NLDM dataset likely contains consumption data and may be available in the GNPS2 version of WoM. [src: webofmicrobes_explorer] It states that the NLDM study tested 110 soil bacteria with full consumption and production tracking. [src: webofmicrobes_explorer] It predicts that ingesting it would resolve the no-consumption limitation and increase the organism count 3–5×. [src: webofmicrobes_explorer]
- Proposed next steps: obtain the current WoM dataset from GNPS2 or the Northen lab. [src: webofmicrobes_explorer] Build a GapMind pathway-to-metabolite lookup table from the GapMind documentation. [src: webofmicrobes_explorer] Test whether metabolic output predicts gene essentiality in pseudo3_N2E3 and pseudo13_GW456_L13. [src: webofmicrobes_explorer] Test whether higher E/(E+I) ratios associate with more open pangenomes or more accessory genes. [src: webofmicrobes_explorer] Re-run data/wom_ingest/ when newer WoM data arrive. [src: webofmicrobes_explorer]


