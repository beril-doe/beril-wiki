# Research Opportunities

Concrete next analyses this corpus makes possible — every concept page's
Open Directions, gathered in one place. Follow a link for the evidence.

## [[concepts/abiotic-correlates-of-prophage-burden-in-metagenomes|Abiotic correlates of prophage burden in metagenomes]]

- Validate taxonomy-based prophage burden inference against prophage calls from the metagenomes themselves, to close the validation gap.
- Refit the pH and temperature correlations with covariates for abundant ubiquitous carrier genera, or within genus strata, to test confounding.
- Use a phylogenetic mixed model in place of categorical phylum control to test independence from shared ancestry.
- Cross-reference environment-enriched modules with prophage induction triggers.
- Test within-site temporal change in prophage burden using NMDC longitudinal samples, if available.

## [[concepts/accessory-conservation-of-metal-and-antibiotic-resistance-genes|Accessory conservation of metal and antibiotic resistance genes]]

- Test the DvH hypothesis of accessory resistance genes by checking whether they sit on mobile elements, are recently acquired, or are shared with co-occurring Oak Ridge species.
- Rerun the condition-specific versus any-defect comparison across all 22 atlas organisms with the same conservation definition, to confirm that gene selection explains the DvH discrepancy.
- Compare conservation of annotated resistance genes (efflux, czc) against fitness-defined metal genes within the same genomes.
- Test whether metal-specific genes near prophage are more accessory than those far from it, using the proximity framework.

## [[concepts/accessory-gene-content-enrichment-in-subsurface-lineages-relative-to-soil-congeners|Accessory gene-content enrichment in subsurface lineages relative to soil congeners]]

- Run the enrichment test per genus, to separate genus-specific lineage markers from OGs recurrent across subsurface-specialist genera. [src: bacillota_b_subsurface_accessory] Add clay-isolated Bacillota_B through BacDive linkage or new pangenome ingests to restore power. [src: bacillota_b_subsurface_accessory]
- Retarget the NB01–04 pipeline to within-Bacteroidota, within-Pseudomonadota and within-Acidobacteriota deep-clay versus soil comparisons. [src: bacillota_b_subsurface_accessory]
- Re-categorize the 462-OG "other" bucket with an LLM pass over eggNOG and bakta text. This would replace the scanner's 42 anaerobic-respiration count with an accurate figure. [src: bacillota_b_subsurface_accessory]
- Compare rock-attached Bacillota_B with the porewater anchor. This would close the sampling gap that the current cohort cannot test. [src: bacillota_b_subsurface_accessory]

## [[concepts/active-learning-for-selecting-growth-experiments-from-model-errors|Active learning for selecting growth experiments from model errors]]

- Run the retrospective subsampling on held-out ENIGMA data. Compare accuracy gain per labeled pair for ranked versus random addition. This closes the gap in H6.
- Test whether the three explanations for confident errors (missing feature, regulatory mismatch, biological oddity) can be told apart. One way is to check whether the KO ontology lacks the relevant gene family in the high-error genus × condition cells.
- Ablate the field-relevance doubling. This would show how much of the top 50 comes from error and uncertainty and how much from the Oak Ridge weight.
- Add FBA-model disagreements, such as the ADP1 under-predicted aromatic genes, as a second error source in the ranking. Then compare the resulting lists.

## [[concepts/adsorption-receptors-versus-defense-systems-as-determinants-of-phage-host-range|Adsorption receptors versus defense systems as determinants of phage host range]]

- Test the ManYZ-loss reading of the lambda result by scanning the 188 *E. coli* genomes for ManY/ManZ presence and integrity, then compare against infection by 411_P1 and ManYZ-dependent phages. This would turn an interpretation into a test.
- Add defense-system annotations from a larger panel to the SHAP feature set, to ask directly whether defense features rank below receptor features.
- Screen Klebsiella phages for ManYZ-dependent entry and test them against SNIPE-carrying and non-carrying isolates, to check whether SNIPE limits therapy.
- Build mutant libraries in SNIPE-carrying Klebsiella to measure fitness of SNIPE and ManYZ genes.

## [[concepts/adversarial-review-pre-registration-and-multiple-testing-discipline|Adversarial review, pre-registration and multiple-testing discipline]]

- Re-run the ADP1 TnSeq threshold comparison with a formal correction, or a permutation null across thresholds. This would show whether the reasoning that all-negative kappa makes correction moot holds up.
- Apply Bonferroni or BH-FDR within explicitly enumerated test families in amr_pangenome_atlas. This would separate exploratory per-gene and per-phylum results from confirmatory ones.
- Run standard and adversarial reviews on several more projects and record issue counts and types. The current contrast rests mainly on ibd_phage_targeting.
- Test a combined --adversarial /submit workflow, with an automatic PubMed metadata check for load-bearing citations, to see whether it catches author-list errors that DOI checks miss.
- Re-categorize other pathway-enrichment tests under both name-regex and ontology schemas. This would show how often verdicts flip as they did in ibd_phage_targeting.
- Run the missing null controls (for example, annotated accessory genes) through the biogeographic and lab–field concordance pipelines in functional_dark_matter. This would test whether the marginal 29/47 result holds against a calibrated null.
- Recompute the enigma_carbon_census_1 enrichment tests with sample-dependence handled (for example, site-level resampling). This would show which of the 83 genera remain significant.
- Complete the three-method differential-abundance consensus (ANCOM-BC, MaAsLin2, LinDA) in ibd_phage_targeting. This would close the gap left by the partial consensus.
- Recount the H3 verdict list in ibd_phage_targeting against the 8 sub-hypotheses. This would resolve why the score sums to 9 verdicts.
- Preregister a replication of the microbeatlas_metal_ecology metal-types → niche-breadth test with a fixed analysis plan and sample size. This would turn its post-hoc confirmatory label into a true confirmatory test.
- Add an automated check for p-value column names to the BH-FDR step across projects, as the pitfalls digest suggests. This would catch tests silently left out of correction.
- Re-run the plant_microbiome_ecotypes within-genus shuffle with more than 200 permutations and apply a family-wise correction across the 15 markers. This would settle whether T3SS is real or marginal.

## [[concepts/alternative-routes-to-tolerating-lipid-a-or-lps-loss-across-gram-negatives|Alternative routes to tolerating lipid A or LPS loss across Gram-negatives]]

- Run the proposed Pfam HMM searches (for example PF00155 serine palmitoyltransferase) against named RefSeq proteomes. This would test the annotation-based absence calls with a sequence-based method.
- Build a sphingolipid-expressing A. baumannii and count colistin-resistant escapers. This would test the prediction of two independent routes.
- Extend the panel to more alphaproteobacteria and Bacteroidetes. This would show whether the sphingolipid route is a lineage trait or a Caulobacter trait.
- Count lpxX/lpxL hits in M. catarrhalis. This would close the gap in genomic support for the acylation-truncation route.

## [[concepts/amr-ecotypes-and-environmental-association|AMR ecotypes and environmental association]]

- Curate isolation_source for the 6 case-study species, then rerun the ecotype–environment tests. This would address the sparsity that left only 2 testable species.
- Handle E. coli by subsampling or a scalable clustering method so the largest clinical species is included.
- Link AMR ecotypes to virulence and metabolic pathway variation, as the report proposes.
- Test marine metabolic clusters against continuous depth or nutrient variables instead of categorical source labels.

See also [[concepts/within-species-variation-of-antimicrobial-resistance-gene-content]] and [[concepts/sampling-bias-and-metadata-sparsity-in-amr-resistome-surveys]].

## [[concepts/amr-genes-in-ica-fitness-modules|AMR genes in ICA fitness modules]]

- Test whether the AMR size contrast (46 vs 27) survives re-running ICA with other membership thresholds than |weight| >= 0.3 and the 50-gene cap. This would close the threshold caveat.
- Compare the core fraction of AMR-containing modules with non-AMR modules. The AMR reports give conserved-family share but not core share.
- Ask why most AMR genes are not placed in modules. Check whether unassigned AMR genes are essential, low-variance or weakly co-regulated.
- Check whether the 99% conserved-family share exceeds that of non-AMR module assignments. This would show whether the conservation is specific to AMR.

## [[concepts/annotation-and-environmental-metadata-table-gaps-in-the-data-lakehouse|Annotation and environmental-metadata table gaps in the Data Lakehouse]]

- Run per-workflow coverage counts for pfam_annotation_gff and annotation_enzyme_commission, outside bounded SQL, for NEON soil genera. This would show whether either table fills the gap that annotation_kegg_orthology leaves.
- Tabulate annotation coverage per study and habitat across all NMDC MetagenomeAnnotation workflows, not just NEON, to see how general the habitat bias is.
- Populate `kegg_module_terms` labels from a versioned KEGG snapshot, to replace per-report external lookups.
- Re-code zeros as NaN in abiotic_features, then count how many studies have any measured abiotic values. This would show which analyses can control for environmental gradients.
- Add the quantitative `nmdc_arkin` layers (nom_gold, metabolomics_gold, proteomics_gold) to Harvard Forest, and test whether results survive a cohort restricted to samples with those layers.

## [[concepts/annotation-and-pangenome-correlates-of-gene-essentiality|Annotation and pangenome correlates of gene essentiality]]

- Repeat the annotation-richness comparison (COG, KO) on the Fitness Browser organisms. This would test whether the ADP1 contrast of 33% versus 5% holds across species.
- Recompute the core-fraction gaps after excluding likely fragments and pseudogenes, as in the ADP1 uncertain class. This would show how much they dilute the essential-versus-dispensable contrast.
- Compare ADP1 essential genes on minimal and LB media for core membership and annotation. This would separate medium-dependent from universal essentials.
- Test whether the unannotated ADP1 essentials (~8% without KO) overlap the orphan and essential-unmapped classes. This would link the two novel-function candidate lists.
- Use knockout-essential calls rather than TnSeq calls to repeat the core-membership comparison. This would show whether TnSeq's low recall biases the odds ratio of 1.56.

## [[concepts/annotation-based-false-negatives-in-comparative-presence-absence-searches|Annotation-based false negatives in comparative presence/absence searches]]

- Run the proposed Pfam HMM searches on the three comparator proteomes. This would close the unannotated-spt-paralog gap.
- Run geNomad or VIBRANT on representative genomes to calibrate annotation-based prophage prevalence.
- Check the carbon-source mapping against an independent mapping to quantify spurious false negatives.

## [[concepts/annotation-based-gene-detection-limits-in-pangenome-trait-surveys|Annotation-based gene detection limits in pangenome trait surveys]]

- Re-run xoxF, lanmodulin and Psl detection with each source separately (bakta product, eggNOG KO, name match) and report the overlap per marker. This would show how far the 8% xoxF overlap generalizes.
- Validate annotated pqqC and xoxF clusters for truncation and pseudogenes, for example with length filters against reference proteins. This closes the functional-validation gap.
- Run geNomad or VIBRANT on a sample of genomes to measure the false positive and negative rates of annotation-based detection.
- Repeat rare-gene models such as ipdC with pooled or penalized logistic methods. This avoids quasi-complete separation.
- Record the database release for every count, so version drift such as the nifH difference can be separated from biology.

## [[concepts/annotation-based-prophage-detection-prevalence-and-domesticated-remnants|Annotation-based prophage detection, prevalence and domesticated remnants]]

- Run geNomad or VIBRANT on representative genomes to estimate false positive and negative rates of the annotation proxies and calibrate module prevalence.
- Ingest geNomad or PHASTER calls as a table and compare them with the keyword-based calls.
- Compute base-pair distances from contig sequences to retest prophage-AMR proximity.
- Test whether modules A, D and F are remnants by checking co-occurrence with the structural modules B and C.
- Audit eggNOG preferred names for other propagated labels, as for lanM.

See also [[concepts/limits-of-keyword-and-marker-based-functional-annotation]] and [[summaries/prophage_ecology__REPORT]].

## [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment|Annotation coverage and annotation-density bias in functional enrichment]]

- Re-run the Bacillota_B enrichment with the LLM-assisted recount of eggNOG Description and bakta product text, to test the 80–100 of 547 estimate against the scanner's 42.
- Repeat the essential versus dispensable gene comparison in ADP1 after adding Bakta annotations, to see whether the COG gap (33% vs 5%) narrows.
- Run the annotation-density residualization on other atlas-style analyses, such as the metal-gene PGLS, to check whether suppressor behaviour recurs.
- Rerun the cog_analysis with composite COG categories split and unsplit, and with more than 32 species, to test the phylum-specific pattern caveat.
- Compare enrichment conclusions across eggNOG, Bakta, InterProScan and their union on one shared cluster set, to quantify how much the choice of source changes the answer.
- Report the Phase 1B analysis with and without the paralog fallback, to measure how much the 21.5% of fallback rows affect presence calls.

## [[concepts/annotation-coverage-and-resolution-in-genome-wide-cofitness-analysis|Annotation coverage and resolution in genome-wide cofitness analysis]]

- Rerun the AMR enrichment with Pfam domains alongside InterProScan GO. This would test whether the 88% Pfam coverage and domain granularity recover the 2 mechanism-specific terms that old KEGG found and GO missed.
- Run the fitness_modules enrichment with InterProScan GO and the AMR design with min_annotated=2. This would separate threshold effects from coverage effects.
- Subsample InterProScan GO coverage within each organism to the old SEED/KEGG levels (40–80%). This would show whether uniformity or total coverage drives detectability.
- Compare enrichment between annotated and unannotated costly+dispensable genes. This would show whether the unannotated fraction hides a different functional profile.
- Document how the 68% and 60% InterProScan GO coverage figures were computed in the AMR project. This would settle which population each describes.

## [[concepts/annotation-coverage-bias-in-chemical-class-callability|Annotation-coverage bias in chemical-class callability]]

- Repeat the physicochemical contrast on a larger compound panel with more callables. This would let a corrected test replace the n=9 directional result.
- Compare callable status with a per-compound count of KEGG, ModelSEED and genome_depot annotations. This would separate annotation coverage from biological simplicity.
- Test whether the callable-versus-dark simplicity pattern holds among compounds with measured-fitness evidence. See [[concepts/measured-fitness-as-independent-evidence-of-carbon-utilization]]. Fitness evidence does not depend on curated annotation.
- Rerun the class χ² test with enough compounds per class, or with merged sparse classes (polyketides, AA/Peptides, mixed). The current expected counts are small.

## [[concepts/annotation-pipeline-concordance-for-kegg-ortholog-calls|Annotation pipeline concordance for KEGG ortholog calls]]

- Repeat the Genome Depot versus eggNOG-mapper comparison with bakta KO calls on the same 147 genomes. This would show whether the cultured–MAG bias comes from the pipeline pair actually used.
- Break the per-genome Jaccard down by KO class or pathway. This would show whether the Depot-only calls concentrate in particular functions.
- Re-run the cultivation-coverage comparison at KO level and at pathway level on the same genomes. This would test the claim that KO level is more robust.
- Record the Genome Depot tool version. That removes the unknown-version limit on reproducing the comparison.
- Test whether bakta-only and eggNOG-only calls on AMR and PQQ genes hold up under a third, domain-based method.

## [[concepts/annotation-source-disagreement-and-coverage|Annotation source disagreement and coverage]]

- Validate the 505 eggNOG-only lanM genomes by sequence search against known lanmodulin. This would test the stale-label explanation, which is currently only suggested.
- Import full UniProt into the KBase Data Lakehouse and remeasure the UniRef50 bridge. This would show whether GO, EC, InterPro and Pfam can then be reached.
- Re-run the xoxF comparison with the regex extended to "Putative dehydrogenase XoxF". This would show how much of the 3,272-genome eggNOG-only gap is a matching artifact.
- Test whether the Bakta and eggNOG union (77.3%) changes enrichment results relative to eggNOG alone. This would show whether Bakta's unique rescues matter for enrichment.
- Explain why zero AMR clusters have Pfam hits, for example by scanning those cluster sequences directly with Pfam HMMs.
- Compare the Bakta Pfam profile set with the full Pfam-A release to test the reduced-core-set explanation for the missing secretion-system Pfams.

## [[concepts/antibiotic-dependent-fitness-flip-of-resistance-genes|Antibiotic-dependent fitness flip of resistance genes]]

- Run the full link-table analysis of AMR fitness under antibiotic stress, to widen the matched sample.
- Re-run the class-matched test per organism, to see which organisms drive the strong and the near-zero flips.
- Split beta-lactam pairs by the exact antibiotic used, to test whether the 50% flip rate reflects non-carbenicillin beta-lactams.
- Find matched experiments for macrolide, glycopeptide and polymyxin classes, which could not be validated.

## [[concepts/aromatic-amino-acid-biosynthesis-and-auxin-pathway-gene-coupling|Aromatic amino acid biosynthesis and auxin pathway gene coupling]]

- Refit the tryptophan→ipdC model with genome size and total complete-pathway count as covariates. This would show whether the OR of 2.81 survives control for general metabolic capacity.
- Repeat that test with tyrosine and phenylalanine completeness entered together. This would show whether the tyrosine result is shared signal or independent signal.
- Use a rare-event method such as Firth penalized regression, or a phylogenetically aware model, to rescue the phylum-plus-soil model. This would separate soil effects from clade effects.
- Define soil membership with finer habitat labels, and test the reversal in rhizosphere-only species. This would check whether the OR = 0.30 result is robust or a power artifact.
- Test whether TyrR is present in species that carry ipdC. This would check the proposed regulatory mechanism directly.

## [[concepts/attached-versus-planktonic-communities-in-groundwater-and-sediment|Attached versus planktonic communities in groundwater and sediment]]

- Compare same-date sediment and groundwater from the same wells, for example with the ORR metagenomes, to separate material type from the 18-month offset.
- Test whether the Geobacter enrichment in groundwater (5.5× from very low abundances) holds with higher read depth.
- Run the SSO filter-size analysis separately for each filter fraction rather than aggregated, to check how much structure aggregation hides.
- Add rock-attached genomes or MAGs to the clay comparison to test whether the missing attached signal is cultivation bias.

## [[concepts/audit-blind-spots-in-inventories-of-data-and-its-use|Audit blind spots in inventories of data and its use]]

- Re-run the realized-use audit over research plans and notebook source as well as READMEs. This would show how far the per-project tenant breadth lower bound sits below the true breadth.
- Add a catalog-prefix-independent tenant link, for example for kbase.nmdc_*. Then compare per-tenant database counts before and after.
- Report COUNT(DISTINCT) entity counts beside row totals for every table in the depth inventory. Quantify the overlap between refdata and kbase UniProt entries and between ENIGMA and genome-depot genomes.
- Verify the evaluation and lambda agency mappings against program documentation.
- Test value-space overlap for joins beyond UC1, using sampled key intersections.

## [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species|Bile-acid 7α-dehydroxylation deficit and the ecological cost of targeting bile-acid-transforming species]]

- Collect per-patient bile-acid panels in a cohort with F. plautii abundance, to test whether the ecotype-level cost holds per patient (closes the gap in [src: ibd_phage_targeting]).
- Check the paired correlations in a second paired stool-metabolomics cohort with diet and antibiotic covariates, to test the claimed robustness to confounding.
- Search F. plautii genomes for bai-operon genes, to test the presumed core encoding behind the strain-level null.
- Model the expected bile-acid pool shift for phage cocktails with and without F. plautii, using the paired correlations as effect sizes.

## [[concepts/biocatalyst-potential-of-uncultured-soil-bacterial-enzymes|Biocatalyst potential of uncultured soil bacterial enzymes]]

- Express the K14731 candidates at 15 °C and measure temperature optima against the mesophilic DCL14 MlhB (T_opt ≈ 30 °C). This would test whether the "cold-active" label holds.
- Screen the expressed enzymes on pantolactone, ε-caprolactone and zearalenone. This would test the proposed applications.
- Run the Pfam PF03157 and PF12697 re-analysis on the soil cohort. This would test whether KO-only detection undercounts LEH-family folds.
- Check the JP12 genome for a K14731 homolog. This would find out whether a cultured peat Acidobacteriota can supply the enzyme.
- Repeat the literature search with additional terms and databases. This would test how solid the "published gap" is.

## [[concepts/biome-abundance-atlases-as-a-proxy-for-catabolic-potential|Biome abundance atlases as a proxy for catabolic potential]]

- Pair the periphyton and soil occupancy results with metatranscriptomes or isotope-labeled incubations on census compounds. This would test whether the enriched genera degrade them, which occupancy cannot show.
- Add a literature anchor or an independent dataset for the Burkholderiales/Comamonadaceae periphyton reservoir. This would move it beyond a single-project observation.
- Run enrichment cultures from freshwater-biofilm inocula for aromatic utilizers. They would test the atlas-derived siting suggestion directly.
- Repeat the soil-versus-freshwater contrast with explicit denominators and detection thresholds. This would show how far the exploratory log2 values depend on them.
- Obtain shotgun metagenomes at SSO grid resolution. They would check taxonomy-to-trait inference and cover the reads lacking genus calls.

## [[concepts/biome-level-carbohydrate-active-enzyme-repertoire-differentiation|Biome-level carbohydrate-active enzyme repertoire differentiation]]

- Run the family-level repeat once arkinlab_dbcan coverage grows. It would close the class-level resolution gap.
- Fit the GT/GH ratio as a predictor of biome in a held-out genome set. It would check whether the ratio is a usable ecological metric.
- Compare the ratio with measured exopolysaccharide production or degradation phenotypes. It would test the biological reading of the ratio.
- Track CAZyme profiles within lineages that colonize new environments. It would address the cross-sectional design and the causal-direction gap.
- Test whether T4SS-linked CAZyme genes are over-represented in the biomes with extreme GH or GT loads. It would connect the transfer hypothesis to the class-level differences.

## [[concepts/biosynthetic-self-sufficiency-as-a-deep-subsurface-adaptation|Biosynthetic self-sufficiency as a deep-subsurface adaptation]]

- Ingest the deep-subsurface MAGs named above and re-run the comparison, to close the gap that uncultivated lineages are missing from the cultured cohort.
- Apply the EC-number metric to the same genomes, to test sensitivity beyond the saturated 18-pathway ceiling.
- Compare MAG-derived and cultured genomes within Bacillota_B at matched quality, to separate cultivation bias from true habitat signal.

## [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis|Black Queen dynamics in amino acid biosynthesis]]

- Replicate the analysis in additional NMDC studies with paired taxonomy and metabolomics, to test whether the leucine and arginine signals generalise.
- Obtain or generate metabolomics for the 33 Freshwater samples, to compare aquatic and terrestrial BQH dynamics.
- Add power for methionine with a larger metabolomics set.
- Include phenylalanine completeness when testing tyrosine, to check the hydroxylation explanation.
- Test whether per-species accessory-gene dependence for leu, arg and val predicts community-level completeness and metabolite intensity in the NMDC samples.

## [[concepts/calibration-and-denominators-in-environmental-abundance-contrasts|Calibration and denominators in environmental abundance contrasts]]

- Replace the per-sample rank test with a study-aware mixed model or a study-respecting sample-level permutation, to get defensible enrichment statistics. A full label-shuffling permutation needs Spark access to the raw per-sample matrices.
- Re-run the genus contrasts with study as a random effect. Then check whether the rank order of the 83 genera is stable.
- Add a rollup check to genus-level queries over the NMDC and Planet Microbe tables. For example, compare the summed species abundance with the genus-filter result.
- Build the pangenome rarefaction curve over species-per-genus thresholds. It would quantify the genus-level coverage overestimate.

## [[concepts/calibration-of-fitness-phenotype-thresholds-against-genome-background|Calibration of fitness-phenotype thresholds against genome background]]

- Run Caulobacter RB-TnSeq under bipyridyl chelation, ferric salt supplementation and hemin. This would close the untested iron axis of H2. A cross-walk to Leaden 2018's published Δfur phenotype is an alternative.
- Compute genome-background rates and fold-enrichment before pre-registering thresholds in other Fitness Browser projects. This would show how often fixed percentages fall below background.
- Re-run the ADP1 sensitivity sweep with enrichment over the 72% background, so that threshold choice is judged against the observed rate.
- Calibrate the pathway-importance threshold with a known-essentials validation set. This would separate real condition-dependence from threshold crossing.

## [[concepts/carbon-pathway-profiles-as-predictors-of-environment-and-lifestyle|Carbon pathway profiles as predictors of environment and lifestyle]]

- Replace majority-vote labels with multi-label or habitat-fraction labels for generalist species such as *P. fluorescens* and *P. putida*. Then repeat the Random Forest. This tests whether label noise limits the 0.408 accuracy.
- Add finer pathway or gene-level features beyond the 62 GapMind pathways. This tests the coarse-resolution explanation.
- Run the environment classifier within single genera, using the within-genus permutation approach of the plant study. This would show whether the signal is genus-scale or species-scale.
- Merge sparse classes such as rhizosphere (6 species) or add more genomes. This tests the small-sample explanation.
- Test lifestyle (free-living, host-associated, plant-associated) as a classification target from carbon profiles. The richness comparison alone does not show whether lifestyle is predictable.

## [[concepts/carrier-weighted-versus-binary-metrics-for-sparse-pangenome-events|Carrier-weighted versus binary metrics for sparse pangenome events]]

- Recompute the Bacillota_B iron-reduction rates and other sparse accessory-gene events with carrier-weighted rates, and compare them with binary flags. This would show whether the 1.4× versus 3.3× gap recurs outside copy number.
- Separate the metric change from the category refinement in NB01b. Run the binary flag with the refined F/H/L/V/M/K/C/J split and the weighted rate with the old split. This would show how much of the gain comes from weighting.
- Test how the binary-versus-weighted gap changes with the share of rare, single-occurrence clusters. This would test the report's explanation that those clusters dominate the binary flag.
- Rerun the ontology-sensitive IBD phage comparison with a carrier-weighted summary. This would show whether the verdict reversal is a sparsity effect or only an ontology effect.

## [[concepts/catabolic-direction-filtering-and-mis-scored-carbon-calls|Catabolic-direction filtering and mis-scored carbon calls]]

- Regenerate the ENIGMA census tables by rerunning NB03→NB04→NB08 with R02107 removed. This would confirm the carbon-callable set of 8 and show how the dark fraction shifts.
- Recompute certainty as raw `n_sig_carried / n_required` for every compound. This would show how many "high" calls rest on one-reaction signatures.
- Rerun the census under alternative direction filters, for example one that admits biosynthetic-direction signatures. This would measure how far the callable/dark boundary depends on the filter.
- Audit the 109 hand-mapped carbon-source-to-compound ID pairs against an independent mapping. This would bound the false negatives that mapping errors cause.
- Check whether the Methylobacterium, Sphingomonas and Microbacterium confident-error cells reflect mis-scored or missing reaction directions. See [[entities/microbacterium]].

## [[concepts/census-and-evidence-depth-classification-of-functionally-dark-genes|Census and evidence-depth classification of functionally dark genes]]

- Re-run the census flags on the truly_dark_genes set and the 57,011-gene set side by side. This would show why the void fraction is 3.8% in one and 7.5% in the other.
- Compare the 41.5% true-knowledge-gap share with the T1 Void count at the gene level. This would show how the two classification schemes overlap.
- Test T4 Penumbra genes experimentally in the conditions the action plans recommend. This would measure how often converging evidence yields a confirmed function.
- Check the rank discrepancy between the two top-candidate listings, for genes 202463 and 199738, against the scoring output.
- Add pLDDT and structural features to the flags once the derived collection exists. Then see whether structure moves genes between tiers.
- Compare the census top 100 with the truly dark top 100 at the gene level. This would show which candidates both scoring systems rank highly.
- Rescale the prioritization scores by the number of conditions tested per organism. This would test whether the extra conditions in organisms like MR-1 inflate their candidate share.

## [[concepts/chvg-chvi-envelope-stress-regulon-phase-structure|ChvG-ChvI envelope-stress regulon phase structure]]

- Run SigU-induction RNA-seq with ectopic vanillate-inducible SigU expression, then genome-wide differential expression. This would test whether the 49 late genes are SigU targets, which the literature gap prevents.
- Compare the SigU-responsive gene set with the ChvI late cohort, using the 89-row phase assignment table as the reference.
- Repeat the theme comparison on a larger or independent dataset. The late versus early difference (p=0.243) is underpowered with 20 early genes.
- Test whether the both-phase genes, including ChvI, CCNA_02378 and CCNA_03997, respond to ChvG-ChvI perturbation directly. This would check the autoregulation reading.

## [[concepts/clade-level-innovation-signals-and-their-rank-dependence|Clade-level innovation signals and their rank dependence]]

- Recompute PSII and PUL tests on sub-clades chosen by leaf consistency. This would test whether the rank-dependence is the same mixture effect seen in mycolic acid.
- Rerun the deferred KO-level Bacteroidota PUL retest under the pre-registered absolute criterion, to settle the UniRef50 falsification and the later relative reframing.
- Test PSII at ranks between class and genus with more taxa per rank, to see whether the n=21 class result holds under resampling.
- Build a mycolic panel that fits environmental Mycobacterium species, to check whether the panel's calibration to the M. tuberculosis complex shapes the sub-clade signal.
- Run the strict n=11 mycolic panel alongside the 715-KO pool, to measure the actual signal and sample-size trade-off the report only predicts.

## [[concepts/classifier-and-database-limits-for-estimating-eukaryotic-read-fraction|Classifier and database limits for estimating eukaryotic read fraction]]

- Compute GOTTCHA2 eukaryotic fraction on a many-study raw-read collection such as SPF. This would break the batch confound and allow a cross-study correlate analysis.
- Calibrate GOTTCHA2 eukaryotic fraction against spike-in samples or SPF estimates. This would turn ordinal values into absolute contamination estimates.
- Run the same samples through a classifier with a eukaryote-inclusive database. This would test how database-dependent the GOTTCHA2 values are.

## [[concepts/clay-content-as-a-protective-modifier-of-soil-microbial-functional-potential|Clay content as a protective modifier of soil microbial functional potential]]

- Repeat the shield test within regions or sequencing batches, so spatial autocorrelation and batch effects are controlled. This would show whether the null result comes from confounding. [src: soil_frontier_genomics]
- Test clay-by-stressor interaction terms directly, rather than through prediction gain. The soil report found some interaction but no predictive benefit. [src: soil_frontier_genomics]
- Control for lineage composition in the soil data, as the Bacillota_B work suggests, before reading gene-count differences as protection. [src: clay_confined_subsurface]
- Use a response with a measurable signal, since negative out-of-sample R² in every model leaves nothing to compare. [src: soil_frontier_genomics]

## [[concepts/clinical-and-human-associated-sampling-bias-in-genome-collections|Clinical and human-associated sampling bias in genome collections]]

- Recompute the environment–gene content and distance-decay analyses with human-associated genomes removed or downweighted, to measure how much of the weak signal the bias explains.
- Reclassify the 13,944 "Other" genomes with expanded clinical and site keywords to see how much the 38% figure changes.
- Compare isolation-source composition of AlphaEarth-covered genomes against all NCBI genomes to clarify the direction of skew in coverage.
- Rerun enrichment tests, such as the Mycobacteriaceae soil test, with clinical-balanced species representatives.

## [[concepts/clinical-sampling-bias-in-environment-embedding-analyses|Clinical sampling bias in environment embedding analyses]]

- Add genome count as a covariate to the partial-correlation models, to close the power and inflation gap.
- Repeat the ecotype analysis on environmental-only genomes, as env_embedding_explorer proposed, to test whether signal is stronger there.
- Test whether embeddings encode regional lineage structure in Klebsiella and Enterococcus, to separate epidemiological from ecological association.
- Run a per-genome within-species comparison for AMR on a sampled subset, since the full join is too large.

## [[concepts/co-contamination-and-multiple-testing-confounding-in-metal-function-associations|Co-contamination and multiple-testing confounding in metal-function associations]]

- Run the partial correlation model for each COG against all four co-varying metals, then recount the associations that survive. This would show how many of the 2,355 are metal-specific.
- Fit the metals-only db-RDA without project conditioning and report it next to R² = 0.799. This would show how much of the variance is residual after project removal.
- Report the ρ distribution for all associations, and rerun the FDR correction with a method that allows for correlated tests, such as permutation across metals.
- Apply partial PERMANOVA and site-level random effects to the other datasets that now test predictors one at a time.

## [[concepts/co-fitness-as-a-predictor-of-gene-co-inheritance-in-pangenomes|Co-fitness as a predictor of gene co-inheritance in pangenomes, including the core-gene prevalence ceiling]]

- Re-run the pairwise test using only pairs where both clusters are auxiliary (<95% prevalence). This maximizes presence/absence variance and tests how much the ceiling limits the signal.
- Obtain co-fitness data for the Ralstonia organisms, or similarly diverse low-ANI species. They would test whether the signal grows with accessory diversity.
- Stratify delta phi by prevalence bin, rather than by organism, to separate the ceiling from phylogenetic structure (see [[concepts/phylogenetic-confounding-of-gene-co-occurrence]]).
- Add organisms to the across-organism test. The current 9 give a non-significant signed-rank test.

## [[concepts/co-occurrence-and-modularity-of-catabolic-capacities-across-genomes|Co-occurrence and modularity of catabolic capacities across genomes]]

- Repeat the census co-occurrence test with a genome-size or total-pathway-completeness covariate. This would show whether the phenylethylamine×aromatic enrichment and the PGP associations reflect general metabolic capacity.
- Compute pair statistics against a phylogeny-aware null, such as within-genus permutation. This would separate clade-trait co-occurrence from portable modules in Burkholderiales.
- Denominate conservation over all genomes of each genus, not only genomes with a catabolic call. This would give absolute prevalence.
- Report Jaccard beside every odds ratio, and apply the same effect-size pair to the defense-system pairs (R-M Type II × Gabija) to check that large ORs are not driven by near-zero counts.
- Look for plasmid or island context around the rare cross-block genomes (25 of 3109) to see whether any catabolic capacity moves as a unit.

## [[concepts/co-occurrence-network-structure-and-metal-tolerance-guilds|Co-occurrence network structure and metal-tolerance guilds]]

- Regress partner count on KO density with B_std as a covariate, per stratum, to learn whether the co-occurrence signal is independent of or mediated by niche breadth.
- Compute mean phylogenetic distance between focal genera and their partners against a random null from the same network, to test whether the guild is phylogenetically structured.
- Repeat the partner characterisation at higher φ thresholds, since saturation made standard graph metrics unusable.
- Test whether the Firmicutes partner bias persists when Firmicutes focal genera are excluded, to separate guild effects from phylum effects.

## [[concepts/co-occurrence-of-plant-growth-promoting-genes-and-trait-guilds|Co-occurrence of plant-growth-promoting genes and trait guilds]]

- Test whether pqqC and acdS sit in the same genomic island or operon, or at separate loci. This would separate operon linkage from independent co-selection.
- Compare marine and aquatic diazotrophs with legume-symbiotic rhizobia and free-living soil diazotrophs in genome structure and PGP trait co-occurrence, to probe the nifH guild.
- Study hcnA–C phylogeny and its co-occurrence with biocontrol phenotypes.
- Cross-reference species with pqqC + acdS + hcnC against commercial inoculant strains to see whether the signature predicts efficacy.

## [[concepts/coarse-cog-fraction-proxies-versus-pathway-level-stress-evidence|Coarse COG-fraction proxies versus pathway-level stress evidence]]

- Re-run the ENIGMA contamination-gradient comparison with curated metal-stress gene sets and pathway-level summaries in place of COG fractions. This would test whether the null result came from proxy dilution.
- Repeat the ENIGMA analysis at species or strain resolution where genomes allow. This would separate functionally redundant turnover from effects hidden by genus aggregation.
- Compare enrichment results across annotation stacks (SEED, eggNOG, bakta) on the same gene sets. This would measure how much the annotation source changes detection of metal-response function.
- Report signals at several taxonomic ranks, as the Mycobacteriaceae case suggests. This would flag effects that exist only at one aggregation level.

## [[concepts/community-function-of-rare-earth-acid-mine-drainage-mags|Community function of rare-earth acid mine drainage MAGs]]

- Assemble a larger, independent set of REE-impacted metagenomes, to test whether the stress-dominated, methylotroph-poor profile holds beyond one bioproject.
- Place f__REEB76 phylogenomically and predict its metabolism. Search it for xoxF and lanmodulin.
- Compare the stress-gene prevalences with non-REE acid mine drainage and other MAG sets, controlling for genome size and taxonomy, to see whether the profile is specific to REE.

## [[concepts/community-level-niche-coverage-and-resource-depletion-for-competitive-exclusion|Community-level niche coverage and resource depletion for competitive exclusion]]

- Measure resource depletion directly in co-culture. Track amino acid concentrations over time in PA14 plus k=2, k=3 and k=5 consortia, to test whether collective depletion outpaces PA14 as the 1.5× argument predicts.
- Test lag exploitation. Pre-establish the commensals for varied intervals before adding PA14, to test whether the 43.1% lag advantage translates into exclusion.
- Compare niche coverage against direct antagonism, using k=2 versus k=3 in the proposed mouse model.
- Repeat coverage in sputum-like medium, since the substrate list comes from CF sputum literature and planktonic lab growth.

## [[concepts/compartment-specific-functional-differentiation-of-plant-associated-bacteria|Compartment-specific functional differentiation of plant-associated bacteria]]

- Rerun the db-RDA and PERMDISP after dropping each dominant genus in turn (Rhizobium, Mesorhizobium, Bradyrhizobium, Pseudomonas_E). This would show which lineages carry the remaining 6% location shift.
- Complete the genus-level logistic-regression phylogenetic control that failed on the logit import. This would test whether per-marker enrichments such as acdS survive lineage control.
- Add a genome-size covariate to the compartment models. This would separate size confounding from compartment signal, as the BacDive and MicrobeAtlas cases suggest.
- Reclassify compartments with independent metagenomic evidence and add endophytes. This would address the weak isolation_source metadata and the sample shortfall. See [[concepts/isolation-metadata-versus-metagenomic-cross-validation-of-plant-associated-taxa]].
- Test whether the 64.4% Random Forest accuracy changes when dominant genera are removed. This would show how much compartment prediction depends on a few lineages.

## [[concepts/complexity-hypothesis-regulatory-versus-metabolic-gene-transfer-asymmetry|Complexity hypothesis: regulatory versus metabolic gene transfer asymmetry]]

- Test whether the small consumer effect (d=−0.211) holds within single functional subclasses, such as TCS histidine kinases and transcription factors, to see which regulatory subclasses carry the signal.
- Remove MGE-bound regulators and re-run T2, to see whether the 4.13% MGE rate hides a larger vertical-inheritance effect.
- Check the architectural-promiscuity correlation against AlphaFold confidence or domain-shuffling data, which would close the exploratory gap.
- Test the proposed modularity mechanism directly, for example by asking whether host protein-interaction connectivity is lower for KOs with many domain combinations.
- Model the mixed-category Innovator-Exchange excess (0.57%) against KO annotation breadth, to separate fewer constraints from annotation bias (see [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]]).

## [[concepts/compositional-coupling-in-metagenomic-validation-of-carrier-abundance|Compositional coupling in metagenomic validation of carrier abundance]]

- Run the full label-shuffling permutation test on per-sample matrices. It would give a calibrated null for the 441/449 and 76/105 exploratory rates.
- Re-test each carrier genus after removing it from the community trait score. This would separate compositional coupling from real association.
- Correlate carrier abundance with NMDC metabolite or protein profiles to get more direct functional evidence.
- Repeat the abiotic correlations with a control set of equally abundant, ubiquitous non-carrier genera. The inflation would then be measured directly.
- Rerun the soil-versus-freshwater contrast with sample-aware or compositional methods. The q-values would then be calibrated.

## [[concepts/compound-identifier-ambiguity-in-linking-metabolites-to-metabolic-models|Compound identifier ambiguity in linking metabolites to metabolic models]]

- Resolve ChEBI IDs programmatically for the 42 string-matched ENIGMA conditions to test the estimated 60-80 matches.
- Re-run the WoM–BacDive overlap using InChIKey and CHEBI to see whether it exceeds 8 metabolites.
- Build and test the GapMind pathway-to-metabolite lookup table, then measure how many WoM metabolites it links.
- Use structure or reaction context to rank the 107 formula-only WoM matches. Check the top-ranked candidates against the 69 exact-name links.
- Check whether the 29 orphan ENIGMA compounds gain KEGG-independent links through InChIKey or ChEBI.

## [[concepts/concordance-between-cross-genus-predictive-genes-and-within-strain-gene-fitness|Concordance between cross-genus predictive genes and within-strain gene fitness]]

- Expand top-SHAP KOs to all KOs in the same KEGG module and rerun the matched-experiment test, to separate "wrong feature, right pathway" from "wrong pathway".
- Relate per-strain enrichment to strain properties, such as pathway redundancy, to test why Cup4G11 (1.72x) and pseudo1_N1B4 (0.83x) differ.
- Compare enrichment with and without correlated-block expansion to measure how much SHAP credit dilution lowers concordance.
- Test whether a fitness-cost threshold, rather than significance at |t|>4, changes concordance, since the ADP1 result suggests fitness cost and lethality diverge.

## [[concepts/concordance-between-laboratory-fitness-phenotypes-and-field-environments-of-gene-carriers|Concordance between laboratory fitness phenotypes and field environments of gene carriers]]

- Run the annotated-accessory-gene null through the same carrier-genome pipeline. This would test whether 61.7% concordance exceeds what accessory genes give by chance, and it closes the missing-null gap.
- Connect laboratory fitness to AlphaEarth environmental data for organisms from variable environments. This would test whether they hold more core trade-off genes.
- Rerun NMDC validation with a control for compositional coupling, to see how much of the 76/105 significant correlations survive.
- Extend carrier tests to genomes with better isolation-source metadata, to reduce the power loss from sparse coverage.
- Tabulate the 137/67 and 151 test sets side by side, to clarify which clusters each count covers.
- Add more pH and nitrogen-source dark genes to the concordance test, since the 100% (n=4) and 78% (n=9) rates rest on few genes.

## [[concepts/concordance-of-genome-scale-metabolic-model-predictions-with-experimental-data|Concordance of genome-scale metabolic model predictions with experimental data]]

- Test whether the 227 FBA-TnSeq discordant ADP1 genes are enriched for specific pathways or regulatory functions, to guide model refinement.
- Assess gapfill confidence using pangenome conservation data, and test whether it improves prediction reliability. The 87% gapfilling dependence is the gap this addresses.
- Rebuild initial models with gapseq instead of RAST/ModelSEED and test whether false-positive growth predictions fall. Then apply triangulation to the remaining gaps.
- Re-run the carbon-source concordance with a validated condition-to-compound mapping, to bound spurious false negatives.
- Add complex-level threshold constraints for multi-subunit enzymes such as Complex I, and map the 30 unmapped quinate-specific ADP1 genes. Then test whether essentiality predictions on aromatic substrates improve.
- Gapfill on minimal rather than complete media and re-run TMFA, to test whether the blocked alternative-carbon growth reflects real thermodynamic limits or a gapfilling artifact.

## [[concepts/condition-dependent-fitness-trade-offs-of-core-versus-accessory-genes|Condition-dependent fitness trade-offs of core versus accessory genes]]

- Test whether organisms from more variable environments carry more core trade-off genes. Connect laboratory fitness to AlphaEarth environmental data, as the synthesis report proposes.
- Control for detectability. Compare trade-off rates between core and accessory genes after matching on pathway membership and annotation depth. This would test whether the proposed explanation accounts for the 1.29x enrichment.
- Re-run the metal-specific versus general-stress split using the counter_ion_effects gene classification. This would reconcile the "less core" result with the 87.4% core result.
- Split trade-off genes by whether the burden condition is ecologically plausible. This would address the convenience bias in FB conditions.

## [[concepts/condition-dependent-respiratory-chain-configuration|Condition-dependent respiratory chain configuration]]

- Measure NDH-2 deletion growth on quinate, glucose and acetate. This would test the compensation proposal and fill the largest gap in the data.
- Test ACIAD3522 for respiratory activity, such as quinone reduction. This would settle whether it is a true respiratory dehydrogenase.
- Measure Complex I fitness directly on aromatic and non-aromatic substrates in one non-ADP1 organism. This would test whether the dependency tracks NADH flux and whether the wiring is species-specific.
- Measure NADH flux or the NADH/NAD⁺ ratio on each carbon source. This would test the flux-based explanation directly.

## [[concepts/condition-specific-fitness-correlation-across-carbon-sources|Overlap and correlation of gene importance across carbon sources]]

- Identify ADP1 urea-specific genes and test their pangenome conservation, as proposed.
- Test whether the entry-point explanation holds. Group the 8 sources by where each enters central metabolism and compare within-group with between-group correlations.
- Repeat the "any defect" independence test with thresholds other than Q25 to check that the 72% versus 90% gap is not threshold-driven.
- Compare the ADP1 correlation structure with Fitness Browser organisms that have many carbon-source experiments, using the same pairwise measure.

## [[concepts/condition-specific-fitness-of-dark-genes|Condition-specific fitness of dark genes]]

- Rerun the stress-versus-nutrient comparison on one gene set, using both the all-dark and truly dark definitions, to see whether the opposing results come from the comparison group.
- Check strong truly dark phenotypes for polar effects by testing whether downstream operon genes carry the same fitness profile.
- Run the proposed RB-TnSeq nitrogen and stress screens in MR-1 to test the Route A condition predictions.
- Test whether the mixed-community enrichment survives when controlling for how many experiments of each condition class exist.

## [[concepts/condition-specific-gene-phenotypes-and-functional-annotation-yield|Condition-specific gene phenotypes and functional annotation yield]]

- Compare ADP1 specificity profiles with Fitness Browser RB-TnSeq data for organisms grown on glucose and lactate, to test whether the same pathways are condition-specific across species.
- Infer regulatory relationships from ADP1 condition-specific gene sets, to test whether co-specific genes share transcriptional regulators.
- Replicate ADP1 growth measurements to estimate technical noise, which would test the assumption that cross-condition variation is biological.
- Test whether specificity scores track accessory versus core status once detectability is controlled, to address the niche-specificity caveat.

## [[concepts/confounding-and-robustness-in-environmental-metabolomics-genomics-association|Confounding and robustness in environmental metabolomics–genomics association]]

- Replicate the NMDC H1 analysis in additional studies with paired taxonomy and metabolomics. This would test whether the leucine and arginine signals generalise beyond a single-study cohort.
- Refit H1 with study-level random effects or a sample-level permutation that respects study structure. This would replace exploratory rankings with defensible statistics.
- Populate abiotic variables (pH, temperature, total organic carbon) for the metabolomics-overlap samples and rerun H1 as a partial correlation or mixed model. This would test the environmental confounding that could not be assessed here.
- Pair freshwater samples with metabolomics, or find freshwater studies that have it. That would test Black Queen dynamics outside soil.
- Rerun the pathway-completeness association with genome size or total pathway count as covariates, and with PC1-residualized carbon substrate range. This would separate specific coupling from general metabolic breadth.

## [[concepts/confounding-of-compound-source-with-chemical-class|Confounding of compound source with chemical class]]

- Add necromass-sourced compounds from non-aromatic classes, such as fatty acids and sugars, that have ENIGMA-isolate utilizers. This would break the phthalate confound and allow a source contrast among callable compounds.
- Add groundwater-sourced phthalate-class aromatics or close analogs. Source and class would then vary independently within one chemical class.
- Check whether the necromass skew among orphan compounds (13/24 versus 16/59) reflects annotation coverage or real chemistry. Test it by comparing KEGG linkage across chemical classes.
- Use measured fitness data ([[concepts/measured-fitness-as-independent-evidence-of-carbon-utilization]]) to extend callability beyond the 8 isolate-callable compounds, then rerun the H3 test.

## [[concepts/conservation-of-amino-acid-biosynthesis-pathways-across-bacteria|Conservation of amino acid biosynthesis pathways across bacteria]]

- Check lower-confidence GapMind predictions for a D. vulgaris serine pathway with "steps_missing" status. This would test whether the gap is a threshold artifact.
- Review the literature on whether D. vulgaris serine auxotrophy is documented.
- Grow D. vulgaris on serine-free minimal media to confirm or reject auxotrophy.
- Repeat the completeness survey on a phylogenetically broader genome set, to test the "ancestral prototrophy" interpretation beyond Proteobacteria.

## [[concepts/conservation-of-cofitness-modules-across-genomes-and-organisms|Conservation and core-genome enrichment of cofitness modules]]

- Test whether any module-family gradient appears when the baseline is removed, for example by using a non-core subset. This would check the ceiling-effect explanation.
- Extend the co-inheritance test beyond 6 organisms, and add more accessory modules, since the accessory estimate rests on 11 modules.
- Annotate the 48 accessory modules to identify the co-regulated functions that live only in the flexible genome.
- Ask whether universally essential gene families exist across all 43 organisms.
- Link DvH lab modules to mobile elements to test whether accessory modules travel by horizontal transfer.

## [[concepts/conserved-metal-phenotype-gene-families-and-novel-metal-tolerance-candidates|Conserved metal-phenotype gene families and novel metal-tolerance candidates]]

- Annotate the 89 truly unknown and 43 DUF-domain families with PaperBLAST, InterPro and AlphaFold. This would show whether their metal roles can be guessed from sequence or structure.
- Predict metal-binding sites with AlphaFold in UCP030820, YebC and DUF1043. Binding sites would help separate direct metal roles from indirect ones.
- Test the two organisms with 54 novel candidates each, which have only been tested against iron, on the standard metal panel. This would confirm or refute their candidates.
- Re-score specificity of novel and annotated families on a matched experiment count per organism. This would show whether the lower specificity of novel candidates is only the deep-profiling effect.
- Measure proline-motif content and expression of the metal transporters in YebC-dependent organisms. This would test the translation-bottleneck hypothesis.
- Recompute core/accessory status of the conserved families under more than one pangenome calling per species. This would show how much the motupan-dependent labels shape the conservation results.

## [[concepts/conserved-multi-metal-tolerance-gene-families|Conserved multi-metal tolerance gene families]]

- Test whether the 318 shared families overlap the NaCl-important records, to separate metal-specific multi-metal families from general stress families. This addresses the 39.8% overlap.
- Reconcile the 318-family and 1,182-family counts by applying one shared definition (metals, organisms) to both.
- Run the proposed ICA decomposition on metal conditions to see whether shared families form regulatory modules.
- Run the proposed AlphaFold structural comparison of shared proteins, to look for metal-binding or membrane features.
- Reprocess the 7 excluded organisms after fixing locusId formats, to test whether conclusions hold across all 31.
- Experimentally test the 149 unannotated candidates, for example by overexpression in a tolerance assay.

## [[concepts/constitutive-versus-inducible-gene-classes-in-niche-breadth-associations|Constitutive versus inducible gene classes in niche-breadth associations]]

- Test whether the cofactor signal holds when the three KOs absent from the MGnify data are measured in a dataset that detects them. This would close the gap left by the four-KO jackknife.
- Run the NB25-style permutation on the efflux-pump subcategory, which is positive and significant, to see whether it is a real exception to the inducible-null pattern.
- Estimate resistance-null confidence intervals with a power analysis, to bound the small effects the current null cannot exclude.
- Compare the ABC Lipid/LPS split (Δβ = 0.032) with the metal split directly, using the same permutation scheme, since the two values are close.
- Add a housekeeping-gene null baseline to the environmental T4SS–CAZy analysis, and test whether genome-size control shrinks the metal-diversity effect as it did the PHB H1b association.

## [[concepts/construction-and-validity-of-cofitness-gene-groups|Construction and validity of cofitness gene groups]]

- Replace the row-index operon exclusion in the AMR analysis with an exclusion based on the begin, end and strand columns. Then check whether the 0.6% excluded share changes.
- Recompute AMR cofitness with pairwise-complete Pearson correlation for a few sparse organisms. Compare the results with the zero-fill approach to test the density assumption.
- Rerun the AMR support networks at |r| > 0.4 and compare their membership with the |r| > 0.3 networks.
- Plot module quality (correlation enrichment) against experiment count, including organisms near 100 experiments. Test whether the 40% component cap, not data size, explains weak cases such as Caulo.
- Vary the 0.3 weight cutoff and 50-gene cap, and measure the effect on conservation composition.

## [[concepts/contamination-and-metal-gradients-as-drivers-of-community-functional-potential|Contamination and metal gradients as drivers of community functional potential]]

- Refit the ENIGMA defense models with species- or pathway-level stress genes, not genus-aggregated broad COGs, to test the redundancy/too-coarse explanation.
- Add more heavy-metal and Bacillota/Bacteroidota contamination isolates to BacDive to estimate the dose-dependent effect size and phylum-specific signal.
- Complete the soil effect-size and spatial validation steps, with co-contamination controls, to test whether the COG associations hold beyond observational correlation.
- Extend the ENIGMA analysis beyond 108 samples with higher mapped coverage to see whether the defense association survives global FDR.

## [[concepts/continuous-versus-binary-predictors-of-gene-essentiality|Continuous versus binary predictors of gene essentiality]]

- Evaluate fitness, essentiality fraction and expression on one shared gene set, so the AUC values compare directly, since the gene counts differ across rows.
- Build the combined predictor the report proposes, using flux balance analysis, fitness and proteomics, and test it against each single predictor with cross-validation.
- Compute the essentiality fraction on condition-matched subsets, to test whether mixing diverse conditions explains its below-random AUC.
- Test whether expression adds predictive power beyond fitness, for example by adding it to a fitness-only model.
- Repeat the comparison in another organism, since all results here come from ADP1.

## [[concepts/continuous-versus-discrete-structure-of-condition-dependent-gene-essentiality|Continuous versus discrete structure of condition-dependent gene essentiality]]

- Apply ICA to the ADP1 growth matrix, to test whether latent condition-specific factors exist that clustering misses.
- Add carbon sources, nitrogen sources and stress conditions, and test whether the ~5 independent dimensions grow.
- Run the same silhouette and PCA analysis on an *E. coli* chemical-genomics panel and on ADP1 chemical perturbations. This would separate the effect of method from the effect of organism.
- Compare module structure with the same gene sets in other organisms, using the pages on [[concepts/fitness-modules-essential-genes-and-condition-specific-gene-function]] and [[concepts/universal-versus-variable-gene-essentiality-across-bacteria]].

## [[concepts/contrast-design-and-confounding-in-testing-a-putative-lipid-a-processing-enzyme|Contrast design and confounding in testing a putative lipid A-processing enzyme]]

- Test Δlpxc against its otherwise matched parent with several replicates. This would show whether the pvalue of 0.048 holds up.
- Measure CtpA protein with a replicated, more sensitive proteome. The single-replicate outer-membrane proteome did not detect it.
- Add a Δfur-only contrast to separate Fur regulation from lipid A loss in the cumulative signal.
- Chemically assay lipid A for the predicted CPG headgroup. This would test the LpxF-substitute prediction directly.

## [[concepts/coordinate-quality-and-institutional-address-artifacts-in-genome-geolocation|Coordinate quality and institutional-address artifacts in genome geolocation]]

- Compute isolation_source homogeneity (for example, the share of the most common category) at each flagged AlphaEarth location. Test whether Rifle, Saanich Inlet and the Siberian soda lakes separate from Pittsburgh. This would validate the refinement.
- Check the Lima and other integer-coordinate clusters against their source metadata. This would show whether they are approximate real sites or institutional addresses.
- Count how many of the 30,469 flagged genomes the refined rule would reinstate. This would size the heuristic's false-positive rate.
- Parse the malformed and low-precision ncbi_lat_lon strings in GTDB metadata and measure how many are recoverable.

## [[concepts/core-genome-enrichment-of-metal-stress-fitness-genes|Core-genome enrichment of metal-stress fitness genes]]

- Rerun the DvH heavy-metals test across the 28 organisms of the tier analysis to see whether its sub-baseline core fraction is organism-specific.
- Add more organisms for cadmium, uranium and iron, where n=92, 2 organisms and n=9 leave the deltas unreliable or unresolved between neutrality and low power.
- Test manganese and tungsten in organisms beyond DvH, such as Shewanella MR-1 or archaea, to see whether their strong core enrichment is universal.
- Refit the NB20 coreness-matched permutation test per metal and per tier, to see whether any metal exceeds the pervasive streamlining background.
- Compare the pooled 84.8% versus 90.2% core split with the tier means, to settle how much of the specificity gradient survives matching for baseline core fraction.

## [[concepts/core-versus-accessory-partitioning-of-gene-functions-and-trait-genes|Core versus accessory partitioning of gene functions and trait genes]]

- Find AMR gene clusters present in both soil and clinical species, and test their nucleotide identity. This would test the acquisition reading directly.
- For species sampled across decades, test whether the accessory AMR fraction has increased over time.
- Combine the environment-AMR profiles with amr_fitness_cost to ask whether clinically enriched AMR genes cost more because they are recent, or less because of strong selection.
- When genomad_mobile_elements is available, test whether accessory AMR clusters in clinical species associate with mobile elements.
- Repeat the core/accessory comparisons with species restricted to large genome counts, to remove the threshold imprecision.
- Compare the recent-to-ancient gain ratio of PGP genes and metal KOs with the CRISPR-Cas and housekeeping controls, to test the vertical-inheritance reading of core PGP genes.
- Rerun the DISARM cluster classification with a Pfam anchor that excludes housekeeping SNF2 helicases, to see whether DISARM falls in the accessory group with the other defense systems.
- Test whether standalone pqqD copies sit on mobile elements or in recent-gain clades, to check the horizontal-spread reading of that outlier.
- Compute the plant-marker core fractions with one marker definition (cluster-based and Pfam-based), to explain why nitrogen fixation is 72.3% core in one analysis and NifH PF00142 is 32.4% core in another.
- Rerun the plant-cohort core/accessory comparison within single genera such as Pseudomonas, to test whether taxonomic scope explains the disagreement with Loper et al.

## [[concepts/costly-but-conserved-genes-laboratory-burden-versus-conservation|Laboratory burden of conserved genes and its functional distribution]]

- Use the fraction of genomes carrying each gene cluster in place of the binary core/accessory call, to test whether the costly+conserved class survives.
- Redo the function-specific excess (RNA metabolism, motility, protein metabolism, cell wall) with a burden threshold less sensitive to a single experiment, to show whether the excess is noise.
- Re-test the costly+conserved class in species with many genomes, to address the 2–9 genome sampling limit.
- Compare costly+conserved genes with fitness measured under field-like conditions, to test the natural-selection reading directly.

## [[concepts/counter-ion-confounding-in-metal-fitness-assays|Counter-ion confounding in metal fitness assays]]

- Compare metal–choline chloride overlap with metal–NaCl overlap in Fitness Browser organisms with choline chloride experiments. This would separate chloride from osmotic confounding.
- Run RB-TnSeq with matched metal chloride and sulfate concentrations in one organism under identical growth conditions. This removes the aerobic/anaerobic confound.
- Test the copper, zinc and cobalt chloride/sulfate pairs in MR-1 or DvH. These give direct within-metal tests of the null.
- Run NaCl dose-response in DvH to allow dose-matching against effective Cl⁻ from metal salts.
- Rerun the overlap with the counter_ion_effects threshold to settle the 39.8% versus 14.7% gap.

## [[concepts/coverage-and-bias-in-linking-strain-phenotype-databases-to-pangenomes|Coverage and bias in linking strain phenotype databases to pangenomes]]

- Implement GCA accession matching between BacDive and the pangenome and measure how many species it adds beyond the 38.4% name-based bridge. This would test the suggested 10–30% gain.
- Recompute power for each phenotype using the post-matching counts in the coverage table. This would show which hypotheses are testable before any analysis is run.
- Compare analyses with and without BacDive's ML-predicted phenotypes. This would size the coverage gain against the model-dependent bias.
- Build strain-to-genome mappings for Web of Microbes organisms so species-level matching becomes possible.
- Find validation organisms that include Gram-positive strains, so the Gram-stain association can be tested within the matched set.

## [[concepts/coverage-gaps-in-deletion-collections-and-their-link-to-pangenome-conservation|Coverage gaps in deletion collections and their link to pangenome conservation]]

- Test whether the 272 missing genes are enriched for short length and low annotation after controlling for each, for example with a logistic model. This would separate the effect of length from the effect of conservation.
- Repeat the missing-versus-present comparison in another species with a deletion collection and a pangenome. This would show whether the bias is general or specific to ADP1.
- Recompute core status with a population-level ADP1 pangenome. This would address the species-level resolution limit.
- Re-examine the 313 uncertain-class genes for fragment or pseudogene structure. This would test the report's interpretation.

## [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification|Cross-cohort and cross-method stability of microbiome ecotypes and metabolomic clusters]]

- Rebuild ecotypes on a functional pathway or KEGG feature matrix to test whether this breaks taxonomic-feature leakage.
- Check substudy × ecotype × diagnosis cell sizes, then run within-IBD-substudy CD-versus-nonIBD analysis stratified by ecotype.
- Combine UC-vs-HC and CD-vs-HC as IBD-vs-control to gain power for E1.
- Repeat the metabolomic clustering after ComBat, SVA, RUV or within-method quantile normalization, and re-measure LOSO ARI against the 0.113 taxonomic baseline. Also test K=2 against the plan-imposed K=4.
- Replicate the K=4 ecotypes on an external cohort, to address the missing external replication.
- Find a way to bridge polyamines between HMP2 and Franzosa beyond m/z-only matching, to test the OR=14.6 finding in a second cohort.
- Repeat the E1 filter comparison against the HMP2 replication to find why the two results differ.
- Replicate the NMDC H1 analysis in additional studies with paired taxonomy and metabolomics, including freshwater samples.

## [[concepts/cross-database-concordance-of-metabolite-evidence|Cross-database concordance of metabolite evidence]]

- Replace name matching with InChIKey and CHEBI identifiers to extend WoM–BacDive overlap beyond 8 metabolites. The same step could extend ENIGMA alignment beyond 42 matches. This targets the nomenclature gap.
- Build the GapMind pathway-to-substrate/product lookup table and rerun WoM–GapMind concordance.
- Compare WoM profiles across growth media, to address the R2A versus minimal-medium confound.
- Repeat the analysis for further organisms with WoM data, to test whether the single-organism result generalizes.
- Test the 37 WoM-only metabolites experimentally, to look for the discordances the matching cannot see.

## [[concepts/cross-organism-fitness-concordance-of-dark-gene-orthologs|Cross-organism fitness concordance of dark gene orthologs]]

- Run the proposed stress and nitrogen experiments in MR-1 and P. putida N2C3 to test OG01997, OG02907 and OG01383. This would close the gap of few organisms with matching condition classes.
- Repeat the dark-versus-annotated comparison with an equivalence test or a confidence interval. Both medians are 1.0, so p=0.17 cannot show equivalence.
- Extend ortholog calls to the 16 FB organisms without BBH coverage. This would show whether truly dark genes are excluded by missing data.
- Test whether motility-concordant groups such as OG10428 and OG10455 cluster with known chemotaxis genes by genomic neighborhood.

## [[concepts/cultivation-bias-in-genome-collections-versus-uncultivated-lineages|Cultivation bias in genome collections versus uncultivated lineages]]

- Re-run the cultured-versus-MAG KO comparison with Patescibacteria excluded, or stratified by genome size. This would test the prediction that the gap narrows and show which depletions, such as Wood-Ljungdahl, persist.
- Cross-reference the 554 MAG-only KOs with the horizontal-transfer analysis of Gios et al. (2025). This would show which of them were acquired horizontally.
- Ingest deep-subsurface MAGs from Mont Terri, Olkiluoto, MX-80 bentonite and Oak Ridge into the pangenome and re-run the clay cohort's H1/H2/H3 framework. This would test whether self-sufficiency appears once rock-attached and uncultivated lineages are present.
- Split the sulfate-reduction result by taxonomy. This would test the suggestion that dsrAB and sat/PAPSS sit in different lineages.

## [[concepts/cultivation-bias-toward-porewater-versus-rock-attached-subsurface-communities|Cultivation bias toward porewater versus rock-attached subsurface communities]]

- Re-run the IR-side comparison with corrected multi-heme cytochrome markers against the Mitzscherling null. This would show whether the porewater narrative is recovered or undercut.
- Match Opalinus genomes to Bagnoud's MAGs by ANI. Then test whether gene presence corresponds to expression-validated activity.
- Re-infer compartments with a stricter isolation_source scheme. Check whether bentonite and "rock" entries change the SR result.
- Apply the binomial diagnostic to other lithologies' cultured cohorts. This would test whether porewater bias is general.
- Add rock-attached MAGs to the comparison to fill the gap in cultured data.

## [[concepts/defense-system-burden-scaling-with-prophage-load-anti-phage-arms-race|Defense-system burden scaling with prophage load (anti-phage arms race)]]

- Refit the GLM with the GTDB tree as the phylogenetic covariance structure (for example phyr::pglmm). This would test whether the association is independent of shared ancestry.
- Repeat the partial correlation within genera. This would show whether the cross-phylum pattern is amplified from within-genus structure.
- Test which covariates predict the heterogeneity in effect size between phyla, such as Actinomycetota versus Campylobacterota.
- Refit the GLM with estimated NB-2 dispersion, to check the standard errors.
- Include MAG-rich species below the 5-genome cutoff, to test whether the pattern holds beyond well-sampled species.

## [[concepts/defense-system-co-occurrence-syndromes-and-defense-islands|Defense-system co-occurrence syndromes and defense islands]]

- Identify species carrying only R-M Type II versus both R-M Type II and Gabija, then run phage-challenge experiments in a tractable host. This would test whether Gabija adds a fitness advantage.
- Test whether co-occurring pairs sit within a short genomic distance of each other. This would separate true defense islands from species-level co-presence.
- Rerun the null with finer taxonomic strata than phylum, to check whether the odds ratios survive.
- Compare CRISPR-Cas × CBASS with the other pairs after controlling for prevalence, to explain the lone non-significant pair.

## [[concepts/depth-and-hydrogeological-zonation-of-subsurface-microbial-communities|Depth and hydrogeological zonation of subsurface microbial communities]]

- Test the plume explanation directly. Add measured contaminant concentrations per segment as a covariate in a PERMANOVA that includes zone. This would show whether zone adds explanatory power beyond contamination.
- Re-fit the well term with a design that nests depth within well. This would check whether the non-significant well effect is only a small-sample result, given 37 segments.
- Compare VZ and VSZ directly with SZ1 and SZ2 in pairwise zone contrasts. This would show which boundaries drive the zone effect.
- Check the shallow versus deep phylum trends in an independent set of cores. Only one dataset supports them.

## [[concepts/disagreement-among-deltag-estimation-methods|Disagreement among deltaG estimation methods]]

- Check whether the 840 sign-reversing and 311 extreme-change reactions cluster in multi-protic compounds. This would link the tail to the pKa divergence pattern.
- Compare the Marvin–OPAM2 and eQuilibrator–dGPredictor differences on the same reaction set. That would make the 7x ratio directly comparable.
- Validate OPAM2 and Marvin pKa values against experimental pKa measurements, which this study did not do.
- Test whether the sign-reversing reactions change flux predictions under realistic concentration bounds.

## [[concepts/distance-decay-of-environmental-embeddings-with-geographic-distance|Distance-decay of environmental embeddings with geographic distance]]

- Test whether the 3.4x versus 2.0x contrast holds within finer environment categories (soil, marine, plant) with each stratum's own distance bins. This would show whether the 3.4x ratio hides heterogeneity.
- Recompute the binned table separately for environmental and human-associated pairs. This would show how much small, mixed near-distance samples (such as the 231-pair <100 km bin) distort the curve.
- Regress gene-content similarity on embedding distance within environmental genomes only. This would test whether the geographic signal predicts gene content.
- Compare which genomes have embeddings (28% coverage) with those without, by sample type. This would show whether coverage bias affects the decay curve.

## [[concepts/dna-versus-rna-pool-sensitivity-to-environmental-perturbation|DNA versus RNA pool sensitivity to environmental perturbation]]

- Repeat the paired DNA/RNA design across several dates and seasons at Harvard Forest. This would test whether an early or seasonal RNA lead exists that a single timepoint cannot see.
- Obtain direct organic-horizon metagenomes, or enough direct samples in both pools. This would give a fully unconfounded organic DNA-versus-RNA comparison.
- Quantify transcripts by read mapping (TPM) instead of contig annotation counts. This would check whether assembly bias hides an RNA treatment signal.
- Rerun the Roy Chowdhury et al. comparison with the same pipeline and timepoint. This would show whether their larger transcript-level effect survives matched methods.
- Test the global down-regulation idea by comparing total transcript yield per category between heated and control plots.

## [[concepts/documentation-discovery-and-currency-gaps-in-lakehouse-catalogs-and-tooling|Documentation, discovery and currency gaps in lakehouse catalogs and tooling]]

- Apply the schema page and the `berdl` skill NMDC module, then measure how quickly new NMDC projects reach the right resource.
- Add currency and provenance annotations to `berdl_inventory.py` output, so disambiguation is dynamic.
- Diff `nmdc.metadata` and `nmdc.ncbi_biosamples` against live upstream record counts to quantify completeness lag.
- Compare the documented PhageFoundry database list with the live catalog, to close the 5-versus-7 gap.

## [[concepts/domain-based-marker-detection-and-annotation-method-bias|Domain-based marker detection and annotation-method bias]]

- Rerun the defense prevalence survey with operon-level rules (multi-Pfam plus gene order) for Retron, DISARM and Gabija. This would test whether DISARM's core fraction stops being near-baseline.
- Run one audit that compares every marker Pfam across bakta_pfam_domains and interproscan_domains, using prefix matching for versioned IDs. This would turn the per-project gap lists into a general rule for which markers bakta misses.
- Rebuild the phaC Pfam-to-domain-name map and reclassify the 11,792 clusters into PHA (polyhydroxyalkanoate) synthase Class I-IV.
- Compare eggNOG-description and specific-Pfam detection for other families beyond CRISPR, such as prophage modules, using geNomad or VIBRANT as a reference. This would show how far the ~40-point gap generalizes.
- Search DUF4041 clusters with a PF13455 profile directly, rather than relying on eggNOG Pfam calls. This would test how many SNIPE nuclease domains the 54/4,572 co-annotation misses.

## [[concepts/dual-nature-plant-associated-bacteria-and-the-validity-of-marker-based-cohorts|Dual-nature plant-associated bacteria and the validity of marker-based cohorts]]

- Rebuild the cohorts with markers restricted to plant-specific functions. Test them against the neutral controls (*E. coli*, *M. tuberculosis*, *D. radiodurans*, *T. thermophilus*) and the non-plant genera to see whether the false dual-nature calls disappear.
- Enlarge the ground-truth panel beyond 7 vs 7 species, so the pathogenicity-ratio signal (p = 0.027) can be tested at a larger sample size.
- Fit dual-nature rate against genome size as a continuous covariate, with phylogenetic control, to separate the 54% versus 87% gradient from genuine plant adaptation.
- Define a negative-control gene category whose density does not scale with specialisation, and use it to calibrate the dual-nature rate.
- Test whether gene presence translates to expression in plant-associated genomes, since the classification rests on presence alone.

## [[concepts/ecological-and-phenotypic-grounding-of-gene-flow-signatures|Ecological and phenotypic grounding of gene-flow signatures]]

- Test the Mycobacteriaceae soil null by re-running the enrichment on non-clinical representatives only. This would show whether clinical-isolate skew explains it.
- Extend BacDive anchoring to Cyanobacteriia (n=4 now) with other phenotype sources, so that PSII is not anchored by biome alone.
- Add direct tolerance measurements to the metal analyses to replace genome-predicted scores. That would turn the associations into phenotype-to-phenotype tests.
- Compare enrichments computed only on genomes with MGnify or AlphaEarth coverage against all genomes. This would quantify how partial coverage shifts the fold values.
- Query MGnify per-sample taxa-coverage matrices to test whether finer-grained ecology still matches the categorical biome results.
- Build a non-genome validation for M22, the item the report defers to P4-D1/P4-D3.

## [[concepts/ecological-memory-and-historical-contingency-in-serially-passaged-communities|Ecological memory and historical contingency in serially passaged communities]]

- Add replicates and more passage rounds to the bacterial design. This would test whether the memory index of about 0.50 decays and whether the n=12 PERMANOVA result is stable.
- Increase fungal sampling or sequencing depth. This would show whether the non-significant ITS result (p=0.090) reflects a lack of power or a lack of memory.
- Track strain-level or functional composition of the retained core taxa. This would test the proposed priority-effect mechanism, in which copiotrophs resist convergence.
- Compare time-resolved field sampling with the geochemical snapshots. This would test whether colonization history explains composition beyond the geochemistry measured at one time.

## [[concepts/ecosystem-differentiation-of-community-metabolic-potential|Ecosystem differentiation of community metabolic potential]]

- Resolve the 61 Unknown NMDC samples with ENVO annotations or study metadata. Then test whether the Soil/Freshwater PC1 separation holds with finer habitat classes.
- Rerun amino acid pathway tests after PC1 residualization or within ecosystem strata. This would show whether the 17/18 differentiation survives control for the carbon axis.
- Repeat the PCA with genome size or total pathway count as a covariate. This would test whether GapMind completeness differences reflect overall completeness rather than specific pathways.
- Compare the NMDC PC1 loadings with NEON habitat-enriched modules. This would test whether the two datasets share the same carbon-driven axis.

## [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing|Ecotype-aware per-patient phage cocktail design and state-dependent dosing]]

- Collect multi-patient longitudinal metagenomes to test whether E1→E3 drift is common and whether the Jaccard of 0.60 recurs.
- Test in E3 patients whether F. plautii co-occurs less with the main pathobionts and needs a separate phage.
- Run a prospective cohort with paired M. gnavus qPCR and metagenomics to calibrate the 5-fold threshold.
- Add AIEC strain-resolution diagnostics (pks-island, Yersiniabactin, Enterobactin genes) so E. coli phage inclusion can be assigned per patient.
- Query INPHARED and IMG/VR for H. hathewayi and M. gnavus lytic phages to close the main phage gap.
- Measure the full pairwise interaction matrix for formulation members to test the additive scoring.

## [[concepts/effect-of-pka-source-on-flux-predictions-across-diverse-organisms|Effect of pKa source on flux predictions across diverse organisms]]

- Repeat the 10-organism comparison on minimal-media gapfilled models, to test whether the complete-media caveat hides larger Marvin-versus-OPAM2 effects.
- Report LP-relaxed FVA blocked-reaction counts for all 10 organisms in a table. Only E. coli and B. subtilis are tabulated, and this would settle the apparent mismatch with the newly blocked reactions seen in P. putida.
- Enumerate alternate optima, for example by sampling, for E. coli and P. putida. This would test whether the 1–10 kJ/mol deltaG shifts only select between equivalent optima.
- Check rxn00499 and the transport-coupled reactions in non-Proteobacteria. This would test whether the recurring affected reactions are specific to one lineage.

## [[concepts/engraftability-and-lung-adaptation-of-candidate-commensals|Engraftability and lung adaptation of candidate commensals]]

- Test engraftability directly. Compare post-administration airway sampling with the prevalence × log(activity ratio) score, which would close the proxy gap.
- Expand lung metadata. Add respiratory annotations to pangenome genomes beyond the 21 now found, so species comparisons are less sparse.
- Check respiratory isolation-source labels for institutional artifacts, using the homogeneous-versus-diverse source check the env-embedding report proposes.
- Look for lung-adapted species that cover Micrococcus luteus metabolic functions, to ease the coverage versus persistence tension.

## [[concepts/entity-class-depth-and-data-volume-of-a-biological-data-platform|Entity-class depth and data volume of a biological data platform]]

- Rerun the inventory with COUNT(DISTINCT) on key columns (genes, samples) to separate row totals from distinct entities. This closes the gap left by the COUNT(*) caveat.
- Count the pangenome annotation tables (genome_ani, interproscan_domains, bakta_db_xrefs) in the same inventory, since the approximate digest figures are not from a stated count.
- Count distinct protein_id values against feature rows in kbase_genomes to measure how much sequence sharing the deduplicated protein table hides.
- Compare per-class depth with per-class use in analyses (see [[concepts/audit-blind-spots-in-inventories-of-data-and-its-use]]) to find deep but little-used classes.
- Repeat the counts at a later date to track growth, since UniRef counts are stamped 2026-01.
- Extend the 65-table list to tables not yet counted, so the inventory covers every tenant.

## [[concepts/environment-dependent-resistance-mechanism-composition|Environment-dependent resistance mechanism composition]]

- Test whether the 15,550 unclassified clusters are spread evenly across environments, for example by re-running the fractions with a sensitivity bound. This would close the classification-bias gap.
- Control for phylogeny, sampling bias and metadata sparsity in the environment effects, to separate niche selection from taxon composition.
- Measure metal and antibiotic concentrations in matched environments to test the proposed selective pressures directly.
- Reconcile the two efflux figures (table versus digest) by checking how the environment groups were defined.
- Link mechanism composition to gene-level conservation with the pangenome data.

## [[concepts/environmental-and-clinical-distribution-of-antimicrobial-resistance|Environmental and clinical distribution of antimicrobial resistance gene content]]

- Infer community AMR load from nmdc_arkin metagenome profiles and compare it with species-level predictions, to test the environment effect outside isolate genomes.
- Run the per-genome Fisher's exact test within species instead of the species-level proxy. This would settle the borderline accessory-fraction result.
- Run the unexecuted PERMANOVA and a phylogeny-controlled model to separate environment from phylogeny.
- Re-run the niche-breadth correlation (rho=0.466) with clinical-genome fraction as a covariate, to test whether embedding diversity adds to the clinical effect.

## [[concepts/environmental-association-of-lanthanide-dependent-methanol-oxidation-genes|Environmental association of lanthanide-dependent methanol oxidation genes]]

- Recruit REE-mining tailings, leachate and bioreactor metagenomes from sequence archives to test whether REE supply selects for the cassette. This would turn the n=37 descriptive signal into an inferential one.
- Fit a phylogeny-aware mixed model of xoxF against environment class, to replace the within-phylum stratification.
- Run a coverage-restricted AlphaEarth embedding analysis on the 1,457 xoxF genomes with coordinates, and compare it with the class-based result.
- Re-test the soil, marine and host classes with a stricter ncbi_env classification, for example splitting host_associated into gut, skin and oral.

## [[concepts/environmental-biome-enrichment-of-mobile-cazy-gene-content|Environmental biome enrichment of mobile CAZy gene content]]

- Run the θ factorisation to test whether the marine sediment, barley and maize ORs exceed what separate T4SS and CAZy enrichment predicts.
- Run the housekeeping-gene null baseline and the synteny permutation test on Spark unfiltered data. Check whether the ORs of 5.5, 10.4 and 4.1 hold against them.
- Add bootstrap confidence intervals to the biome ORs. Test them with phylogeny-aware controls.
- Check the T4SS-CAZy biome pattern in MGnify, as was done for T3SS, to give an independent replication beyond the internal 70/30 split.

## [[concepts/environmental-drivers-of-genus-niche-breadth-and-metal-gene-density|Environmental drivers of genus niche breadth and metal-gene density]]

- Refit the SOM-augmented models with pH and SOM jointly to test whether pH is mediated by SOM, closing the confounding gap in the pH signal.
- Test the ultramafic-soil reading directly by comparing niche breadth in genera from serpentine sites with genera from non-ultramafic sites.
- Repeat the latitude, bedrock and SOM models with genome size as a covariate to see whether the niche-breadth association is independent of genome size.
- Add the six missing TIER1 KOs through another annotation source and recompute per-KO environmental specificity.
- Extend the SoilTemp model beyond n = 207 genera to firm up the climate-stability test.
- Refit the db-RDA without conditioning on project, or partition project and metal variance, to see how much total COG variance metals explain.

## [[concepts/environmental-enrichment-of-plant-growth-promoting-genes-in-soil-and-rhizosphere|Environmental enrichment of plant-growth-promoting genes in soil and rhizosphere]]

- Re-run the soil/rhizosphere versus other contrast with genus-clustered inference for acdS, pqqC, hcnC and nifH. The plant-association GLM used this and the species-level PGP test did not, so it would show which enrichments are species-level and which are cassette-level.
- Rebuild the soil label from broader "environmental" isolation sources and rerun it. This would test the report's expectation that the odds ratios are underestimates.
- Run the nifH test within Bacillota_A and within rhizobial lineages separately. This would check the host-associated versus free-living explanation for depletion.
- Explain the ipdC reversal under phylum control, for example by stratifying by phylum and listing which phyla drive the depletion.
- Check the soil/rhizosphere PGP results against metagenome-based abundance, as the acdS sequencing study did. This would show whether presence-based enrichment reflects abundance.
- Apply the within-genus shuffle to the soil/rhizosphere label for hcnC and pqqC, to see whether they behave like the three species-level plant markers or like the cassette-level ones.

## [[concepts/environmental-niche-association-of-defense-system-carriers|Environmental niche association of defense-system carriers]]

- Map the 22 significant SNIPE dimensions, starting with A19, to named environmental variables using the AlphaEarth documentation. This would close the interpretability gap.
- Run the deferred environment layer, crossing defense repertoires with isolation source or embeddings, to test whether defense syndromes are habitat-specific.
- Repeat the carrier test for other defense systems, with phylogenetic control, to see whether SNIPE's modest shift is typical.
- Compare results restricted to embedded genomes with an isolation-source analysis on all genomes, to quantify the effect of the 28.4% coverage bias.

## [[concepts/environmental-specificity-of-prophage-terminase-lineages|Environmental specificity of prophage terminase lineages]]

- Rerun the constrained-permutation enrichment test at 50% and 80% AAI. This would show whether the null result depends on the lineage definition, since counts range from 4,001 to 16,283.
- Test the 325 specialist lineages separately against a host-family-matched null. This would show whether their concentration in animal_associated, freshwater and marine environments exceeds host ecology.
- Apply the same constrained null to modules and to TerL lineages in the same genomes. This would test directly whether modules and lineages decouple.
- Reanalyse the 6,921 singleton lineages by pooling them at a coarser threshold. They have too few members for enrichment tests at 70%.

## [[concepts/environmental-structuring-of-prophage-gene-modules-beyond-host-phylogeny|Environmental structuring of prophage gene modules beyond host phylogeny]]

- Re-run the module × environment test with a cleaner prophage call, such as one that excludes host integrases and cell-wall lysins. This would show whether the 8 enrichments survive the classifier over-counting.
- Raise the PERMANOVA permutations well above 99 on the full species set, to give finer p-values and effect-size comparisons between environment and phylogeny.
- Fit a phylogenetic logistic regression for modules B, C and G against environment, as the PHB report suggests for its own result.
- Test whether the human-associated enrichment holds in sampling-balanced subsets, since clinical sampling may bias it. See [[concepts/clinical-sampling-bias-in-environment-embedding-analyses]].
- Test the free-living versus host-associated contrast on module-level outcomes. The null so far covers environment effects overall.

## [[concepts/environmental-variability-and-storage-polymer-pathway-enrichment-feast-famine-hypothesis|Environmental variability and storage-polymer pathway enrichment (feast/famine hypothesis)]]

- Run phylogenetic logistic regression of PHB presence on environment category. This would test whether the gradient survives shared ancestry, the gap the report itself names.
- Improve environment labels for the "other_unknown" species. See [[concepts/harmonizing-free-text-isolation-source-and-environment-metadata]]. Then recompute prevalence and the chi-squared test to see whether the signal grows.
- Link PHB-carrying organisms to laboratory fitness data under fluctuating versus constant carbon. This would move from genomic association to fitness measurement.
- Test whether stress-resistance roles, not carbon fluctuation, explain the enrichment in soil and plant environments. This would address the multiple-selective-pressure caveat.

## [[concepts/environmental-versus-phylogenetic-drivers-of-gene-content|Environmental versus phylogenetic drivers of gene content]]

- Repeat the partial-correlation test using stratified embedding distances. Use environmental genomes only, to see whether the 3.4x geographic gradient produces a stronger environment effect than the pooled 2.0x curve.
- Subset gene content by COG category (V-Defense, L-Mobile) or by transport and secondary metabolism, to test whether environment acts on gene subsets rather than the whole genome.
- Compare gene content between ecotype clusters, using core-genome trees to separate adaptive ecotypes from demographic subpopulations.
- Repeat the analysis with structured ENVO terms from env_broad_scale, to test whether better environment classes change the null.
- Run the family-level within-family environment test from the AMR project on general gene content, to check whether the 20/141 family result generalizes beyond AMR.
- Refine the location heuristic using isolation_source homogeneity, then re-run the embedding-based analyses without institutional addresses.
- Add the pathway-variability predictor to the openness-versus-effect tests, to see whether metabolic variability links to either environmental or phylogenetic effect sizes.
- Extend embedding coverage beyond the 6.8% of species with at least 5 embedded genomes, to test whether the niche-breadth correlations hold in under-covered clades.

## [[concepts/essential-genes-and-core-genome-conservation|Essential genes and core genome conservation]]

- Test whether the organisms without significant enrichment (15 of 33) have smaller clades, to check the larger-clade explanation directly.
- Reconcile the 7,084 orphan essential genes with the 4,683 in the hierarchy table by documenting the filtering step.
- Re-run the analysis as FB taxonomic coverage expands, to test whether the 15 pan-essential families remain universal.
- Check essential-unmapped genes with divergent ribosomal proteins against pangenome clustering thresholds, to test whether they are clustering artifacts or true divergence.
- Compare transposon-based essentials with deletion-collection essentials in the same species to see how the core-enrichment estimate changes.
- Recompute every essential-gene core percentage with both all-gene and mapped-gene denominators, to show how much of the 82% versus 86% gap is denominator alone.

## [[concepts/essential-genes-as-a-blind-spot-of-transposon-fitness-screens|Essential genes as a blind spot of transposon fitness screens]]

- Run the proposed E. coli K-12 CRISPRi knockdown of the top 20 essential dark genes. This would test whether operon-context hypotheses, such as ion transport for Keio:14796, predict growth defects.
- Compare the 211 knockout-essential, TnSeq-dispensable ADP1 genes with CRISPRi knockdown. This would test the partial-function explanation.
- Repeat the dark-gene ranking with varied weights and check how the 6 always-top-50 genes fare experimentally. The top 50 depend on tractability and neighbor weights.
- Estimate how much of the essential set reflects short-gene insertion bias rather than true essentiality. This would calibrate the upper-bound definition.
- Seek non-orthology evidence for the 4,385 orphan hypothetical essentials that the module-transfer method cannot predict.
- Test whether the higher essential fraction of truly dark genes (18.0% vs 13.4%) holds when essentiality is called by a method other than absence from genefitness.

## [[concepts/essentiality-and-annotation-caveats-in-transposon-based-resistance-gene-fitness-analysis|Essentiality and annotation caveats in transposon-based resistance gene fitness analysis]]

- Re-estimate the AMR cost bound by imputing a cost for the ~4.6% of AMR genes absent from fitness matrices. For example, use insertion-density or gene-length models to test whether they are the costliest genes (gap: censoring).
- Compare transposon fitness with clean deletion fitness for a set of AMR genes in one organism, as was done for ADP1 essentiality, to test whether partial-function insertions mask costs.
- Use operon maps to separate AMR genes inside operons from those outside them, then compare their fitness effects to estimate polar-effect bias.
- Manually curate a sample of Tier 2 keyword matches, including efflux transporters, and add fosfomycin and tellurite rules. Then check whether the cost estimate holds on curated genes only.
- Extend fitness measurements to host-associated or clinical isolates, or at least test mobile-element AMR genes separately, to address the environmental-strain bias.

## [[concepts/field-only-accessory-gene-content-absent-from-cultured-pangenomes|Field-only accessory gene content absent from cultured pangenomes]]

- Annotate the 173 missing MAGs, soil first, to replace imputed scenarios with measured field-only KO counts. This would close the habitat-biased annotation gap.
- Repeat the per-MAG contrast with ribosomal and other core-like KOs excluded or re-defined. This would test how far housekeeping modules inflate the enrichment list.
- Repeat the contrast at species level, where pangenome data allow. This would test whether genus-level mapping hides species-specific signal.
- Rerun the module enrichment per habitat, soil separately from water. This would separate niche-specific modules from the cyanobacterial weighting.
- Rerun the Oak Ridge cultured-versus-MAG KO test with genome size as a covariate. This would test whether the 813 MAG-enriched KOs and 554 MAG-only KOs hold up beyond the report's interpretation.

## [[concepts/field-relevant-versus-laboratory-fitness-as-a-predictor-of-gene-conservation|Field-relevant versus laboratory fitness as a predictor of gene conservation]]

- Repeat the field/lab stratification in several other Fitness Browser organisms with the same condition classes. This would test whether the DvH pattern generalizes beyond one organism.
- Enlarge the condition-specific gene sets, or use a permutation or effect-size analysis. This would close the power gap behind the non-significant field-specific versus lab-specific test (p=0.27).
- Connect laboratory fitness to AlphaEarth environmental data. This would test whether organisms from more variable environments have more core trade-off genes.
- Redo the classification with an independent second annotator. This would measure how much the subjective edge-case mapping affects the odds ratios.

## [[concepts/field-validation-of-metal-diversity-genera-in-contaminated-groundwater|Field validation of metal-diversity genera in contaminated groundwater]]

- Correlate per-sample CWM with covered-read fraction in PRJNA1084851, as the report recommends. This tests whether the plume and time trends survive the 16.8% read coverage.
- Repeat Track A with a larger groundwater set or a matched non-metal-impacted control. This would show whether the null fold enrichment reflects low power or a general breadth effect.
- Add well-level uranium, nitrate and pH covariates to the Track B models. This would separate metal selection from electron-acceptor effects such as the Sulfurimonas decline.
- Check the SILVA-to-GTDB name matching for Citrobacter and Thermodesulfovibrio. This would show whether their absence is real.

## [[concepts/fitness-cost-of-antimicrobial-resistance-genes|Fitness cost of antimicrobial resistance genes]]

- Compare AMR knockout fitness in FB experiments with and without the relevant antibiotic, using the same genes and the full FB–pangenome link table, to see whether the relative cost reverses under stress. This closes the gap left by the non-antibiotic-only design.
- Re-run the core-versus-accessory test restricted to species with at least 20 genomes, or with a stricter prevalence rule, to check whether the null holds as sampling improves.
- Add fosfomycin and tellurite rules to the Tier 2 classifier and repeat the mechanism tests to see whether reclassifying ~25 genes changes the null.
- Test whether acquired determinants (beta-lactamases, acetyltransferases) differ in cost from target-modification genes, to evaluate the proposed explanation for the modest estimate.
- Compare lab-adapted organisms with recently isolated strains, where available, to test whether compensation has hidden larger natural costs.
- Relax the 100% identity threshold in the FB–pangenome link and test whether the AMR versus non-AMR fitness difference changes, to size the undercount.
- Test H3 once FB coverage overlaps more GTDB species, comparing prophage-proximal and other AMR genes.

## [[concepts/fitness-data-coverage-gaps-for-defense-genes|Fitness-data coverage gaps for defense genes]]

- Curate and analyze the external K. pneumoniae Tn-Seq datasets. This would give the first bacterial SNIPE and ManYZ fitness phenotypes and address the Klebsiella gap.
- Screen all 6 PF13455-carrying Fitness Browser organisms for condition-specific phenotypes. This would test whether the nuclease-domain-only genes behave like the M. maripaludis gene.
- Tally, for other defense systems, how many Fitness Browser organisms carry each one. This would show which systems can be tested at all, and whether the SNIPE gap is typical.
- Check whether phage-challenge conditions are missing from the 129 M. maripaludis experiments. Their absence could explain the mild phenotype.

## [[concepts/fitness-measurement-of-novel-singleton-genes-and-assay-limits|Fitness measurement of novel singleton genes and assay limits]]

- Test whether singleton genes with good transposon coverage (many TA sites) still show near-zero fitness. This would separate true neutrality from poor coverage.
- Rerun the singleton and core contrast with gene length as a covariate or a matched set. This would remove the structural and length effects.
- Extend fitness data to Actinobacteria and Firmicutes and to uncultured lineages. This would test whether the near-zero singleton result holds beyond Proteobacteria.
- Add ecologically motivated conditions, or community co-culture, and check whether novel genes gain detectable fitness.
- Check polar effects, for example with operon-aware filtering, to see how many strong dark-gene phenotypes survive.

## [[concepts/fitness-modules-essential-genes-and-condition-specific-gene-function|Fitness modules, essential genes and condition-specific gene function]]

- Run the held-out benchmark again at the process level (for example GO or KEGG pathway terms). This would test whether modules beat ortholog transfer where the KO-level result (<1% precision) is the wrong yardstick.
- Measure ADP1 growth with an NDH-2 deletion on glucose and quinate. This would test the NDH-2 compensation hypothesis, which currently has no growth data.
- Test ACIAD3522 for NADH-linked activity on acetate-grown cell extracts. This would address its unknown role.
- Recompute the 48-organism essential-family counts with a stricter essential-gene definition. This would show how far short genes and scaffold edges inflate the upper bound.
- Check whether the ADP1 continuous essentiality pattern holds in an RB-TnSeq organism with many conditions, since the K=3 result rests on 8 conditions in one organism.
- Test across more organisms whether experiment count predicts module strength, since the pilot gives only Caulo (198 experiments) as weakest and Ponti (104) as still stable.
- Test a sample of orphan essential genes, which are only 49.5% core, for strain-specific essential functions. This would check the novel-biology hypothesis.
- Compare module-transfer predictions for essential genes with direct experimental evidence. This would show whether diverged function undermines the indirect predictions.

## [[concepts/function-prediction-for-uncharacterized-genes-by-guilt-by-association-and-ortholog-transfer|Guilt-by-association and ortholog-transfer inference of function for uncharacterized genes]]

- Test the 1,382 module-transfer predictions for essential genes with CRISPRi knockdown under conditions the module context predicts. This would show whether diverged functions undermine them.
- Characterize the 7,084 orphan essentials, which ortholog-based transfer cannot reach. Ask whether they sit on mobile elements, were recently acquired or evolve rapidly.
- Benchmark module predictions at the process or pathway level, rather than strict KO, so that module methods are compared fairly against ortholog transfer.
- Test the 10,150 synteny pairs conserved in ≥3 organisms against co-fitness in organisms with fitness data.
- Measure Complex I fitness on aromatic substrates in a single organism to replace mixed ortholog-transferred signals.
- Rerun the dark-gene synteny scoring on a broad taxonomic genome sample with gene-fusion and phylogenetic-profile signals, to test whether the 0.95 median conservation is a lower bound.

## [[concepts/functional-annotation-of-amr-genes-and-mechanism-classification|Functional annotation of AMR genes and mechanism classification]]

- Map `bakta_db_xrefs` cross-references to CARD ARO terms to give an ontology-based classification. Then measure how far this shrinks the 22% Other/Unclassified fraction.
- Check whether the 18.7% of unclassified clusters (15,550) in the environmental resistome data are unevenly spread across environments. This would show whether the mechanism fractions are biased.
- Add fosfomycin and tellurite handling to the Tier 2 classifier, and re-run the fitness analysis to see whether the ~25 "unknown" genes change the mechanism-level results.
- Cross-reference unclassified AMR proteins with AlphaFold/PDB structures to look for novel resistance folds.
- Repeat the cofitness enrichment with additional annotation sources, to test how much of the SEED-to-InterProScan difference depends on annotation quality.

## [[concepts/functional-characterization-of-plant-enriched-gene-families|Functional characterization of plant-enriched gene families]]

- Predict structures with AlphaFold, or cross-reference pathway databases, for COG3569, COG1845, COG0843 and COG0316, as the report proposes. [src: plant_microbiome_ecotypes]
- Measure oxygen tolerance ranges in plant-associated versus non-plant strains to test the microaerobic-adaptation hypothesis. [src: plant_microbiome_ecotypes]
- Prioritize the 19 category-S OGs for experimental characterization, for example by mutant fitness assays in plant-associated strains. [src: plant_microbiome_ecotypes]
- Re-run the enrichment with product-description-aware gene detection. This would test whether annotation gaps hide further plant-enriched families. [src: pgp_pangenome_ecology]

## [[concepts/functional-composition-of-antimicrobial-resistance-cofitness-support-networks|Functional composition of antimicrobial-resistance cofitness support networks]]

- Repeat the enrichment with a null matched for dispensability, such as non-AMR genes with equal fitness-defect breadth. This would test whether flagellar and biosynthesis enrichment exceeds shared dispensability.
- Rerun the mechanism-specific GO tests at |r| > 0.4, with more organisms per mechanism. This would show whether the histidine efflux-versus-metal hint (q = 0.18) survives.
- Test the proton motive force hypothesis directly. Compare fitness cost of AMR genes with and without flagellar partners under conditions that perturb proton motive force.
- Repeat the analysis outside the lab-adapted, Pseudomonas-heavy set, or reweight by clade, to test generality.
- Remove the broadest GO terms, or use finer annotations, to see whether specific signals emerge.

## [[concepts/functional-differentiation-of-gene-content-ecotypes-across-cog-categories|Functional category differences between gene-content ecotypes]]

- Test whether V and L show stronger environment effects than whole-genome distance. This would tell whether environment acts on functional subsets.
- Compare gene content between ecotype clusters, including mobile-element and defense-island co-localization. This would test the phage-selection hypothesis directly.
- Test the scale-dependent mobilome hypothesis by comparing L content at genome and genus level within the same species. This would show whether strain-level shedding and genus-level inflation coexist.
- Repeat the adaptive-versus-housekeeping comparison with composite COG categories split rather than counted once. This would show whether the result depends on that choice.
- Resolve the unknown-function (S) signal by annotating the genes behind it, since S has the largest effect.

## [[concepts/functional-gene-responses-to-soil-warming|Functional gene responses to soil warming]]

- Test whether the methanotrophy-up signature reproduces across sites using the NMDC SPRUCE peatland and Alaskan permafrost thaw studies. This addresses the single-site limit.
- Identify which MAGs in the 298-MAG cohort carry upregulated pmoA/pmoB, and whether they are USCα methanotrophs or spread across phyla. This would tie the gene signal to taxa.
- Test the ruderal-subset hypothesis against Choudoir et al. 2025 pangenome data.
- Increase replication, or use gene-set tests, for the RNA pool. Per-KO FDR is not reached at n=11+11, so this would show whether the directional signals hold.
- Add shotgun metagenomics at matched resolution wherever functions were inferred from taxonomy.

## [[concepts/functional-redundancy-versus-complementarity-among-co-occurring-genera|Functional redundancy versus complementarity among co-occurring genera]]

- Repeat the genus-pair complementarity test at reaction level or with substrate-specific pathways. This would show whether redundancy holds below the 80-pathway resolution.
- Run the deferred sensitivity analysis for the 62 unmatched NMDC genera, for example by bounding the effect of adding partners. This would show whether the redundancy signal is artifactual.
- Re-score GapMind completeness with a relaxed core-level threshold. This would show whether the 0% completeness hides compartment differences.
- Repeat the complementarity test on freshwater samples, once paired metabolomics exist. This would extend the soil-only evidence.

## [[concepts/funding-agency-and-topic-coverage-of-a-shared-data-platform|Funding-agency and topic coverage of a shared data platform]]

- Verify the evaluation and lambda mappings against program documentation, to close the agency gap.
- Re-run the agency × topic heatmap after the phagefoundry and msyscolo corrections, to replace the earlier Defense / HHS reading.
- Reconcile the 15-topic and 17-topic counts, to state what DOE-BER coverage means for the whole inventory.
- Use Planet Microbe, NETL and USGS tables as external validation of DOE-BER-anchored analyses, to test whether results hold beyond the backbone.
- Compare table share with realized use per tenant, as in [[concepts/realized-versus-theoretical-cross-collection-data-reuse]], to see whether the dominant topics are also the ones projects use.
- Check the audit blind spots in [[concepts/audit-blind-spots-in-inventories-of-data-and-its-use]] against this inventory.

## [[concepts/fungal-community-responses-to-lignin-and-labile-carbon|Fungal community responses to lignin and labile carbon]]

- Rerun the Round 2 fungal enrichments with more replicates, to test whether Pleurotus in LC-LC and Malassezia dominance recur. This would address the 0.99–1.00 within-group BC.
- Add a quantitative fungal measure alongside ITS relative abundance, such as qPCR or lignin-loss assays. This would show whether Fusarium and Fusicolla, or Chrysosporium and Aspergillus, actually degrade lignin, rather than inferring lifestyle from genus.
- Sequence deeper or pool replicates to see whether the 3–8 OTU groups reflect real selection or stochastic sampling.

## [[concepts/fur-derepression-and-transcript-buffering-by-regulator-co-deletion|Fur derepression and transcript buffering by regulator co-deletion]]

- Test the two genetic predictions above, Δlpxc on Δfur alone and on ΔsspB alone. This would test the dual-release switch directly.
- Measure Fur and sspB effects under real iron limitation. This would separate constitutive derepression from an iron-limitation response, which the single PYE condition cannot do.
- Test the cbb3/fix operon with targeted perturbation of respiration in the rescued strain. Genome-wide fitness could not discriminate this set from background.
- Test whether TBDT and iron-uptake machinery take part in CPG trafficking via Lpt. This is proposed but undemonstrated.

## [[concepts/gene-fitness-importance-as-a-predictor-of-pangenome-conservation|Gene fitness importance as a predictor of pangenome conservation]]

- Identify the 5,526 costly and dispensable genes. Test them against mobile-element annotations and recent-acquisition signals to see whether they are genes on their way out.
- Connect laboratory fitness to AlphaEarth environmental data. Test whether organisms from more variable environments carry more core trade-off genes.
- Re-test the importance gradient with a baseline that corrects for the high overall core rate. This would show whether the flat module-breadth result is a ceiling effect.
- Compare lab-measured costs with field-relevant conditions for the costly+conserved set. This would test the purifying-selection reading directly.
- Repeat the DvH analysis with the fraction of genomes carrying each gene cluster in place of binary core status, and with continuous fitness scores as predictors. This would raise power for the small field-specific and lab-specific comparison.
- Repeat the field-versus-lab comparison in an organism with a larger accessory genome and more genomes. This would test whether the DvH compression of effect sizes hides a context effect.
- Repeat the Active Dependency versus Latent Capability conservation comparison in organisms with less complete core genomes. This would test whether the 0.986 versus 0.975 gap is small only because the model organisms are well annotated.
- Test whether the breadth of conditions a species encounters constrains pathway loss, as the Black Queen reading proposes. Use condition-type fitness for pathways in organisms with known niches.

## [[concepts/gene-loss-and-black-queen-hypothesis-tests|Gene loss and Black Queen hypothesis tests]]

- Replace pathway-level conservation with per-gene dN/dS or gene presence/absence across a phylogeny. This would close the partial-erosion gap.
- Track costly+dispensable genes across multiple sequenced strains and close relatives to see whether they are being lost.
- Identify recent gene-loss lineages in latent pathways and verify real deletion events.
- Use ENIGMA CORAL community data to test co-occurrence of gene-poor organisms with potential suppliers, and test latent fractions against public-goods pathways.
- Investigate whether phage invasion, IS element expansion or genomic islands explain the psRCH2 outlier.

## [[concepts/gene-metabolite-association-discovery-in-small-exometabolomic-datasets|Gene-metabolite association discovery in small exometabolomic datasets]]

- Permutation-test the 940 associations against random KO sets of the same size. This would show how many |r| > 0.7 hits arise by chance with 6 strains.
- Apply a multiple-testing correction, as in [[entities/fisher-s-exact-test-with-benjamini-hochberg-fdr]]. This would show how many of the 940 associations survive.
- Add strains and re-run both GBDT and univariate correlation. This would show the n at which multivariate models begin to work.
- Validate the top links, such as K02613 with lactate, with knockout or growth assays.

## [[concepts/generalizability-limits-of-planktonic-single-strain-inhibition-assays|Generalizability limits of planktonic single-strain inhibition assays]]

- Run the inhibition assays against PAO1 and ExoS+ clinical isolates, including mucoid variants, to test whether PA14 results hold for the 94% ExoS+ majority.
- Compare PA14 biofilm challenge on CFBE cultures with planktonic inhibition for the same formulation organisms, to measure how far the planktonic ranking carries over.
- Repeat competition on the expanded substrate panel (N-acetylglucosamine, polyamines, iron limitation, pH 6.5) to see whether rankings change.
- Extend growth kinetics beyond 32 isolates and reweight the 142-isolate cohort by the full-collection genus shares, to see whether R² shifts for under-represented taxa.
- Test cofitness enrichment against a dispensability-matched control gene set, to separate shared dispensability from co-regulation.

## [[concepts/genome-encoded-metal-resistance-repertoire-versus-phenotype-as-predictor-of-metal-tolerance|Genome-encoded metal resistance repertoire versus phenotype as predictor of metal tolerance]]

- Test the repertoire against measured tolerance, such as MIC data, if the API tests in the BacDive caveat can be obtained. This would close the genome-derived circularity gap.
- Rebuild the models with condition-specific scores such as uranium-only fitness. This would show whether the aggregate score hides metal-specific gene effects.
- Compare gene count with metal type diversity as predictors in one phylogenetically blocked model. This would reconcile the BacDive and niche-breadth results.
- Repeat the contamination-versus-environment test at pangenome scale in phyla where the BacDive-linked samples were too small.

## [[concepts/genome-gc-content-as-an-ecological-signal|Genome GC content as an ecological signal]]

- Rerun the GC test with core-genome-tree controls inside species, as the gene-content ecotype caveat suggests. This would show whether GC ecotypes are demographic substructure.
- Test GC and gene-content ecotypes on the same species and genomes. This would show whether the ~40% of species with a GC signal overlap the species where gene content is phylogeny-dominated.
- Repeat the geographic sensitivity analysis for the species too sparsely georeferenced to be tested. This would address the sampling-bias confounder.
- Check whether species with large GC effects differ in recombination rate between soil/plant and gut/clinical genomes. This would test the recombination-and-oxidation hypothesis.

## [[concepts/genome-predicted-pathway-completeness-and-community-metabolite-chemistry|Genome-predicted pathway completeness and community metabolite chemistry]]

- Pair metatranscriptomics with metabolomics in a subset of NMDC samples. Compare expressed pathway completeness, genomic potential and metabolite abundance. This tests whether expression, not just gene presence, drives the BQH signal.
- Improve KEGG compound annotation in metabolomics_gold for cysteine, histidine and lysine. This would raise the testable set from 13 to 16 pathways and add statistical power.
- Rerun the NMDC correlations with `frac_likely_complete` and with alternative representative clades. This would close the gaps in threshold and taxonomy-tiebreak sensitivity.
- Add genome size or total pathway count as covariates to analyses that use trp and tyr completeness scores. This separates specific coupling from general completeness.
- Test the commensal versus PA prebiotic prediction experimentally.

## [[concepts/genome-sampling-depth-and-downsampling-effects-on-partial-correlation-estimates|Genome sampling depth and downsampling effects on partial correlation estimates]]

- Re-extract a subset of the 183 species both downsampled (max 250) and in full, and compare partial correlations species by species. This would show how much of the 27x gap comes from downsampling itself.
- Refit the environmental versus human-associated comparison with genome count as a covariate. This would test whether the clinical-species power effect inflates the human-associated correlations.
- Rerun the ecotype analysis at several fixed subsample sizes per species. This would map how partial correlation and NaN rate vary with genome count.
- Recover Klebsiella pneumoniae by chunked gene cluster extraction. This would show whether the largest clinical species changes the group comparison.
- Re-estimate core versus accessory status for the 2–9-genome species as genome sampling increases. This would measure how often a core label flips.

## [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations|Genome sampling depth, genome size and phylogeny as confounders of gene-content and pangenome associations]]

- Rerun the CAZyme–cloud-fraction analysis with rarefaction to equal genomes per species, to test whether ρ = 0.101 survives without the genome_count covariate.
- Fit PGLS with a GTDB species tree for the CAZyme biome effects, closing the gap left by within-phylum stratification.
- Add genome count as a covariate in the ecotype reanalysis and compare with the 250-genome downsampled version, to separate power from inflation.
- Apply the genome-size, GC, isolation-source, latitude and biome covariate panel to BacDive metal scores, to test the suspected genome-size inflation.
- Add core-genome-tree controls within species for gene-content ecotypes, especially species with few ANI clusters.
- Build the species-level AMR table stratified by genome count and run a multi-threshold species-per-genus rarefaction curve for the metal-type effect.
- Rerun the pathway–openness partial correlation with a phylogenetic control such as independent contrasts or PGLS, to test whether the strengthening after genome-count adjustment survives.
- Run phylogenetic logistic regression on PHB enrichment within genome-size quartiles, to test whether the quartile-wise enrichment survives shared ancestry.
- Add total pathway completeness or genome size as a covariate in the ipdC–trp completeness regression, to separate aromatic-amino-acid coupling from global metabolic capacity.
- Rerun the within-genus plant-label shuffle with thousands of permutations and a multiple-testing correction, to resolve T3SS.
- Run a permulation test against the full GTDB tree for the 48 genome-size-controlled novel OGs, to test whether they are species-scale or genus-scale signals.
- Implement sequential or partial PERMANOVA on the prophage module data with phylogeny and genome size entered together, to quantify unique environmental variance.

## [[concepts/genome-size-and-taxonomic-composition-confounding-of-cultured-versus-mag-functional-comparisons|Genome-size and taxonomic composition confounding of cultured-versus-MAG functional comparisons]]

- Repeat the cultured–MAG KO comparison within phyla present in both cohorts, with size-matched genomes. This separates cultivation selection from genome streamlining.
- Rerun the comparison with Patescibacteria excluded, and test the prediction that the gap narrows.
- Annotate the 623 ORFRC-specific MAGs once their assembly FASTAs are accessible, to build a site-matched cultivation-coverage table.
- Test whether per-Mb metal-gene density is robust to completeness thresholds, stratified by taxon.

## [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists|Genome streamlining and genome size in ecological specialists]]

- Partition the extra ~1 Mbp in deep-clay Bacillota_B by COG and KEGG pathway, flagging mobile elements, sporulation and anaerobic respiration. This would show where the expansion lies functionally.
- Repeat the within-phylum size comparison in other cultivable subsurface phyla and in non-CPR uncultivated lineages. This would test whether expansion is general or specific to Bacillota_B (one phylum, n=10 anchors).
- Rerun per-Mb density tests with a size-matched genus pairing instead of a zero null. This would separate density inflation from real content enrichment.
- Narrow the genome-size attenuation estimate (95% CI [43.9%, 318.2%]) with more genera or a different permutation design.
- Run the genome-size-partitioned analysis that would reconcile carbohydrate KO density with GapMind carbon breadth.
- Compare cultured and MAG cohorts within size-matched phyla to separate cultivation selection from streamlining.

## [[concepts/genome-type-and-sampling-bias-in-metagenome-assembled-genome-surveys|Genome-type and sampling bias in metagenome-assembled genome surveys]]

- Rerun the copy-number analysis (NB03) on genomes with checkm_completeness ≥ 95 and checkm_contamination ≤ 2. This would show whether fragmented assemblies inflate the L effect.
- Normalise the metal-resistance MAG hotspots by log(n_MAGs). This would test whether they survive sampling-effort correction.
- Query MGnify per-sample taxa-coverage matrices. This would replace the coarse biome labels with finer-grained ecological inference.
- Reweight or subsample the NEON H4b cohort by habitat. This would separate water-skew effects from field-only KO effects.
- Add clay-isolated Bacillota_B genomes. This would raise the power of the per-genus analysis.

Related pages: [[concepts/clinical-and-human-associated-sampling-bias-in-genome-collections]], [[concepts/genome-size-and-taxonomic-composition-confounding-of-cultured-versus-mag-functional-comparisons]].

## [[concepts/genomic-discovery-gap-indices-and-database-representation-bias|Genomic discovery gap indices and database representation bias]]

- Compute bootstrap 95% CIs on biome-level GDI. This needs a raw-data rerun, and it would show whether Forest and Cropland can be ranked.
- Recompute GDI with rarefaction to a uniform 16S sequencing depth before the richness step. This would test whether richness alone drives the index.
- Control for the number of 16S samples per pH bin, then recompute GDI and the pH gap. This would separate assembly or annotation gaps from sampling-effort gaps.
- Report richness and completeness as a 2D scatter by biome and compare it with the scalar ranking. This would show which biomes the zero-genome behaviour of GDI misplaces.
- Apply a completeness-aware index to other biomes (marine, aquatic, subsurface). This could answer which biomes are most underrepresented.

## [[concepts/genus-level-aggregation-tree-choice-and-trait-distribution-assumptions-in-phylogenetic-comparative-analyses|Genus-level aggregation, tree choice and trait distribution assumptions in phylogenetic comparative analyses]]

- Rerun the genus-level PGLS and Pagel's λ on an NCBI tree, a SILVA 16S tree and another GTDB release. This would close the untested tree-sensitivity gap.
- Check PGLS residual normality for the metal-types models. Fit the reverse direction, with metal type count as the response, using MCMCglmm with Poisson or negative binomial families.
- Compare genus-representative pruning with a within-genus analysis that keeps species tips. This would show how much structure the pruning discards.
- Add per-(clade × KO) tuple-level bootstrap confidence intervals to the gene-function analysis. This would close the deferred part of the non-independence caveat.
- Apply PGLS or independent contrasts to the 28-organism cross-resistance set, and phylogenetic logistic regression to the PHB enrichment, to test whether those results survive.

## [[concepts/genus-level-amplicon-resolution-and-rare-taxon-limits-in-matching-reference-organisms-to-field-data|Genus-level amplicon resolution and rare-taxon limits in matching reference organisms to field data]]

- Use metagenomic data, if present in the ENIGMA CORAL genome/assembly tables, to match FB organisms at species or strain level. This would close the genus-resolution gap.
- Add *Rhodanobacter* to the Fitness Browser and test its link to uranium and contamination at Oak Ridge. This would fill a reference gap for a dominant genus.
- Re-test *Desulfovibrio* with more sites or a method suited to low abundance, to separate true absence of association from low power.
- Build strain-to-genome mapping for the WoM organisms to test species-level matching.

## [[concepts/genus-level-taxonomy-bridging-to-pangenome-clades-and-its-coverage-limits|Taxonomy bridging from community profiles to reference pangenome clades]]

- Build a species- or strain-level bridge for ENIGMA from metagenomic or higher-resolution taxonomy, and quantify the gains over genus and species-proxy modes. This would close the low-coverage gap in species-proxy mode.
- Characterise the 862 unmapped ENIGMA genera: how much they contribute to contamination gradients, and where the bridge could be expanded.
- For PRJNA1084851, test whether the ~83% of reads outside the CWM differ in metal resistance from the covered genera, to bound the upward bias.
- Recompute the NMDC completeness scores under alternative representative-clade rules, such as random or abundance-weighted choice rather than alphabetical, and compare them with the ~6.5% bound.
- Add shotgun metagenomics at matching spatial resolution for SSO, to check the taxonomy-to-trait inferences and the 56% of reads lacking genus labels.
- Rerun the plant microbiome H3 complementarity analysis with the 62 unmatched NMDC genera examined, to test whether the redundancy signal survives.

## [[concepts/geochemical-and-contamination-plume-control-of-subsurface-community-structure|Geochemical and contamination-plume control of subsurface community structure]]

- Load the SSO geochemistry into CORAL and test directly for the predicted NE→SW gradient. This closes the gap that all environmental inferences now rest on community composition alone.
- Extract the Brick 460-462 pump test ASV data and test whether Rhodanobacter peaks at M5. This addresses the missing M5 groundwater coverage.
- Fit CCA or RDA models with pH, redox and carbon covariates, and with co-varying metals, to test whether uranium effects separate from co-varying geochemistry.
- Refit ENIGMA models with depth, location cluster and date covariates to test whether the null genus-level result persists.
- Repeat 16S profiling across seasons to test whether the plume corridor is persistent.
- Test the metal-diversity selection hypothesis in plume wells against geochemistry, once available, rather than plume status alone.

## [[concepts/geographic-and-biome-distribution-of-environmental-metal-resistance|Geographic and biome distribution of environmental metal resistance]]

- Count distinct sample_accession prefixes in each of the 11 hotspots, starting with Atacama and the USA clusters. This would show whether the hotspots are single-study artefacts.
- Re-run the grid test with log(n_MAGs) normalisation. This would show whether the hotspots reflect sampling effort.
- Test whether soil enrichment holds within grid cells. This would separate biome effects from geography, because soil dominates some cells.
- Compare the grid results with the coordinate-quality filters used for the ecotype analysis. This would show how missing coordinates change the hotspot set.

## [[concepts/habitat-and-soil-chemistry-structuring-of-metagenomic-functional-gene-content|Habitat and soil-chemistry structuring of metagenomic functional gene content]]

- Fit a nested NEON soil PERMANOVA with pH × horizon interaction to test whether horizon's 2.2% R² is absorbed by pH. This closes the gap left by the unregistered test.
- Repeat the habitat and pH PERMANOVA after stratifying by taxonomic composition, or on taxon-adjusted KO profiles. This would show how much of the habitat signal is abundance shift in universal modules.
- Fill or replace the empty kegg_module_terms labels so module interpretation does not depend on external references.
- Test whether the NMDC prophage-burden correlations with pH hold after controlling for habitat and taxonomy.
- Add more archaeal MAGs beyond the 40 soil ones for a cross-domain functional comparison.

## [[concepts/harmonizing-free-text-isolation-source-and-environment-metadata|Harmonizing free-text isolation source and environment metadata]]

- Cross-validate ENVO-based and keyword-based labels on the 42% of AlphaEarth genomes with env_broad_scale, to measure classification accuracy.
- Extend the keyword list with clinical body sites, underground laboratories and generic water terms, using env_broad_scale as a fallback. Then re-measure the 17% Other share.
- Repeat the ecotype analysis with ENVO terms in place of isolation-source keywords, to test whether the null result holds.
- Supplement NCBI isolation source with BacDive or GTDB environmental labels, and test whether marine ecotype–environment associations then become detectable.
- Resolve the habitat identity of Unknown NMDC samples through ENVO annotations or study-level metadata, and check whether H2 power improves.
- Re-run the Pseudomonas carbon analysis after reducing its "other" class, to test whether misclassification has attenuated the ecological signal.

## [[concepts/horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes|Horizontal gene transfer and mobile elements as a source of novel and dark genes]]

- Replace the transposase/integrase and MGnify proxies with direct GeNomad mobile-element annotations once they are available, and re-test the plant microbiome result.
- Split COG L clusters into IS-element loci and true DNA repair loci, to test whether the L signal is transposase-driven.
- Build a phaC gene tree and compare it with the species tree to find incongruent branches directly, then apply the same approach to other core/accessory-based transfer calls.
- Test dark islands for prophage content and metabolic-cassette content, to separate the competing hypotheses.
- Check whether GC deviation survives controls for membrane-protein composition and amelioration.

## [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration|Horizontal gene transfer inference metrics and control-class calibration]]

- Run a DTL reconciliation (for example Liu 2021 DTLOR or Bansal 2013) on a subset of KOs and compare it with M22 gain depths. This would close the benchmarking gap.
- Benchmark M22 against López Sánchez 2026 on a shared substrate.
- Rebuild ribosomal_strict from universal r-proteins only, using current KO membership. This tests whether the three ribosomal failures come from range contamination.
- Replace the cross-phylum dispersion null with an intra-phylum null. This tests the clumping explanation for AMR.
- Do the deferred composition-based confirmation (M25) for donor-like genera.
- Add Monte Carlo error propagation to the Sankoff attribution.
- Build a phaC gene tree and run M22-style gain attribution on it, to test the core/accessory proxy behind the 311 putative events.

## [[concepts/horizontal-transfer-of-carbohydrate-active-enzymes-via-conjugative-machinery|Horizontal transfer of carbohydrate-active enzymes via conjugative machinery]]

- Run the pending BLAST of Node_4915 against NCBI nr. This would test whether the 8-phylum event holds up outside the MAG set.
- Finish the NB05 threshold validation. Vary the ≤10 kb window to see whether the 92 CAZy families and the GT2 top hit survive.
- Test the integrative-element model directly. Map IME/ICE boundaries around GT2–T4SS loci, since ICEfinder found no plasmid-borne CAZy genes.
- Check whether GH23 and other cell wall remodelling genes fall inside the same mobile units as GT2–T4SS loci.
- Test the mechanism experimentally, for example by transferring a GT2 locus in a conjugation assay. All current associations are observational.

## [[concepts/horizontal-transfer-of-storage-pathway-genes-inferred-from-pangenome-core-accessory-status|Horizontal transfer of storage-pathway genes inferred from pangenome core/accessory status]]

- Reconstruct a phaC gene tree and compare it with the species tree to find incongruent branches. This tests whether the 311 discordant species are true acquisitions rather than proxy artefacts.
- Check the 60.1% versus 32.3% accessory contrast with a different core threshold than >90%. This would show whether the result depends on the motupan calling noted in the limits.
- Apply the family-prevalence discordance test to other PGP genes, starting with pqqD. This would show whether discordance explains its low core fraction.
- Add mobile-element annotations such as GeNomad to the phaC acquisition set. This would resolve the mixed transposase and singleton signal.

## [[concepts/horizontal-transfer-signatures-of-metal-resistance-genes|Horizontal transfer signatures of metal-resistance genes]]

- Test double-signal resistance KOs with more plasmid-bearing genomes, so that merD no longer drives the result and gesA, gesB and nrsD become testable.
- Reclassify efflux transporters such as czcA/czcB and aph in BV-BRC, then rerun the category comparison to see if the NCBI result is reproduced.
- Add the five double-signal KOs missing from MGnify (nrsD, merE, merD, shp, doxDA) to environmental enrichment tests.
- Check whether clonal inheritance within lineages explains low λ, by comparing D and λ against strain-level lineage structure.
- Reconcile the null category-level niche-breadth result with the significant metal-type PGLS result by running both on one phylogeny and trait set.

## [[concepts/host-adaptation-pathway-loss-in-pseudomonas-carbon-catabolism|Host-adaptation pathway loss in Pseudomonas carbon catabolism]]

- Test the ancestral-streamlining claim by mapping sugar pathway loss onto a Pseudomonas phylogeny. This would show whether losses occur once at the base of the P. aeruginosa group or repeatedly.
- Compare clinical and environmental P. aeruginosa isolates for the pathways at 25–29% completeness (ribose, galacturonate, mannitol, sorbitol). This would show whether the partial retention reflects within-species variation.
- Check whether rhamnose and fucose completeness differs with a larger sample or finer pathway scoring. This would settle the non-significant rhamnolipid-linked trend.
- Run the same subgenus comparison on other host-associated and free-living genera. This would test the nutrient-rich-environment prediction beyond Pseudomonas.

## [[concepts/housekeeping-versus-substrate-specific-fitness-genes|Housekeeping versus substrate-specific fitness genes]]

- Apply a breadth cut-off like the FW300-N2E3 one (all 21 conditions versus 1-2) to ADP1 and other Fitness Browser organisms. This would show whether the housekeeping set is always amino acid biosynthesis.
- Recompute ADP1 condition specificity (625 genes) after removing the housekeeping set. This would show how much of the 0.38 correlation the housekeeping genes explain.
- Test whether the roughly 370 substrate-specific FW300-N2E3 genes are less conserved than the housekeeping genes. This would link the split to the core-versus-specific pattern in the Fitness Browser.
- Rerun the WoM–FB integration with housekeeping genes removed. This would check whether the Emerged versus Increased difference survives.

## [[concepts/independent-continuous-environment-embeddings-versus-categorical-isolation-source|Independent continuous environment embeddings versus categorical isolation source]]

- Re-run the embedding-versus-label comparison on all species testable by both methods, not just the 17 in the intersection. This would show whether the 59% agreement holds.
- Cluster the embeddings at coarser DBSCAN settings and test whether clusters then match isolation categories better than at eps=0.5.
- Replace the linear PCA plus Pearson test with a nonlinear association test, to check whether the orthogonal 75% hides nonlinear links to labels.
- Map the recurrent dimensions (A06, A02, A48 and others) to the land-cover and climate variables they encode, to explain what the label-orthogonal signal is.
- Run the full 64-dimensional PHB+ versus PHB- embedding map, to find which environmental axes differ.

## [[concepts/interpreting-negative-out-of-sample-r-in-environmental-predictive-models|Interpreting negative out-of-sample R² in environmental predictive models]]

- Rerun the soil models with spatial blocking and compare against the current GroupKFold folds. This tests cause (a), distributional shift.
- Compute per-sample squared error and refit with the highest-leverage test samples removed. This tests cause (b), outlier leverage.
- Add an empirical baseline, such as a spatially blocked permutation or a training-mean predictor. This would show whether R² near −0.2 to −0.3 is distinguishable from pure unpredictability (cause c).
- Rerun the shield-efficiency comparison once the models are diagnosed, so the clay null rests on a model that works.

## [[concepts/intrinsic-versus-acquired-resistance-gene-conservation|Intrinsic versus acquired resistance gene conservation]]

- Test acquired versus intrinsic labels directly. Intersect the core/accessory calls with mobile-element or plasmid context for each cluster, and check whether the 44% and 13% accessory fractions track mobility.
- Rerun the efflux split (emhABC-like versus acquired pumps) at the gene-family level across the atlas. This would show how much of the 30.9% core efflux fraction comes from intrinsic pumps.
- Recompute the phylogenetic-signal comparison with a metric that does not depend on prevalence variance, to separate the artifact from real biology.
- Test the cost-optimized-donor hypothesis by comparing fitness cost of accessory AMR genes with a recent-transfer indicator.
- Rerun the atlas tests with multiple-testing correction, and exclude singleton clusters that may be annotation artifacts.
- Split metal-important genes into specialized resistance operons and core cellular-process genes, then test mobile-element association for each group to reconcile the accessory and core-robustness readings.

## [[concepts/iron-acquisition-as-an-aiec-specific-genomic-specialization-in-crohn-s-disease|Iron acquisition as an AIEC-specific genomic specialization in Crohn's disease]]

- Run the proposed kbase_genomes survey of pks, Yersiniabactin and Enterobactin co-occurrence. Cross-reference it with Kumbhari strain frequencies to estimate how much of E. coli carries the AIEC signature.
- Recompute the iron_siderophore enrichment against a matched-niche comparator (gut Proteobacteria plus CD-associated Firmicutes). This would replace the inflated OR of 44 with a defensible effect size.
- Annotate PhageFoundry E. coli strains against literature AIEC isolates to estimate AIEC phage coverage.
- Repeat the pathway enrichment with menaquinol pathways excluded, to test whether the iron/heme signal holds on E. coli-specific pathways alone.
- Where cohort data allow, test a species × BGC interaction on data with species-stratified BGC abundance, to separate it from the main effects.

## [[concepts/iron-and-sulfate-reduction-signatures-in-clay-subsurface-porewater-versus-rock-attached-communities|Iron- and sulfate-reduction signatures in clay subsurface porewater versus rock-attached communities]]

- Re-test the deep cohort with a larger set of deep-clay genomes, since n=9 gives little power for the non-significant IR comparisons.
- Compare the multi-heme detector's three signals separately, to see which drives the deep cohort's 5/9 positives.
- Test the SR contrast with taxonomy-aware controls, linking to [[concepts/phylum-level-confounding-of-habitat-specific-anaerobic-gene-content]].
- Check the Oak Ridge sat/PAPSS versus dsrAB split in the clay cohorts, to see whether SR gene subsets differ by taxon.

## [[concepts/isolation-environment-validation-of-genome-predicted-metal-tolerance|Isolation-environment validation of genome-predicted metal tolerance]]

- Collect more heavy metal isolates, for example by expanding the species bridge beyond exact GTDB names. This would narrow the d=+1.00 estimate and recover some of the 31 planned isolates.
- Add more contamination isolates from Bacillota and Bacteroidota. This would separate the real-biology explanation from the power explanation for the null phyla.
- Pull MIC and growth-inhibition data from the BacDive API. This would give a larger direct phenotype test than the 24 matched records.
- Fit models with genome size and phylum as covariates, using the host-associated group as a negative control. This would test whether the genome-size inflation explains d=+0.14.
- Predict multi-metal tolerance across 27K species from cross-resistance signatures and test against BacDive polymetallic isolation sites. This would replace the 20-species FB-scale null with a powered test.
- Recompute MicrobeAtlas niche breadth with a finer environment taxonomy. This would test within-category heterogeneity.

## [[concepts/isolation-metadata-versus-metagenomic-cross-validation-of-plant-associated-taxa|Isolation-metadata versus metagenomic cross-validation of plant-associated taxa]]

- Re-score the 487 pangenome plant genera against MGnify detection at species level. This would show whether the 11.7% Jaccard overlap is a genus-aggregation artefact.
- Test whether the 390 pangenome-only genera are opportunistic soil bacteria. Compare their abundance in MGnify soil with their isolation-source diversity.
- Check whether the 341 MGnify-only genera lack GTDB representatives. That would test the uncultured-lineage explanation.
- Obtain rhizosphere-biome BGC and mobilome annotations. That would allow a direct rhizosphere versus bulk-soil comparison.
- Repeat the T3SS comparison with family-level stratification, to compare with the family-specific results of Gonzalez-Vallina et al.
- Enlarge the Pseudomonas rhizosphere class (6 strains) and add finer pathway resolution, to test whether soil versus rhizosphere overlap limits environment classification.

## [[concepts/join-key-validity-and-identifier-format-mismatches|Join key validity and identifier-format mismatches]]

- Run the 15–30 min SQL probes for UC2–UC5. This would test value-space overlap for use cases that currently have only schema evidence.
- Measure value overlap for the highest-span keys (sample_id, genome_id, ncbi_taxon_id, feature_id). This would turn schema bridges into ranked, tested ones.
- Check whether the atlas's genome_id bridges mix UPA, accession and hash values. A per-pair format audit would show where silent zero-row joins are likely.
- Check the ADP1–Lakehouse cluster mapping for split or merge cases. This would test the stated edge-case risk.
- Add a locus-tag and ID-format consistency check before each Fitness Browser join. This would catch Dyella79-type and locusId failures early.
- Add a prefix and type check on genome_id and locusId columns, with row-count assertions after each join. This would catch silent drops like the NB12 and metal_specificity cases.

## [[concepts/labile-carbon-effects-on-lignin-degrading-community-structure|Labile carbon effects on lignin-degrading community structure]]

- Measure lignin degradation rates in L and LC cultures, for example by loss of lignin substrate over passages. This would test whether the copiotrophic shift changes degradation.
- Isolate Acinetobacter, Aeromonas and Enterobacter from LC and test them on lignin-derived aromatics alone. This would show whether they are co-dominant copiotrophs or degraders.
- Run a labile-carbon dose series with replicate enrichments. This would test whether evenness falls gradually, and whether the effect is more than the single contrast reported.
- Return LC-history communities to lignin-only medium for more passages. This would measure how long the copiotroph signature persists.

## [[concepts/laboratory-fitness-as-a-predictor-of-field-abundance|Laboratory fitness as a predictor of field abundance]]

- Compute per-metal fitness scores and correlate them with the matching metal concentrations at each Oak Ridge site. This would test whether the aggregate score diluted the signal.
- Use metagenomic data to match FB organisms at species or strain level. This would close the genus-resolution gap.
- Add Rhodanobacter to the FB, so the dominant contaminated-well genus can be tested.
- Connect lab fitness to AlphaEarth environmental data to ask whether organisms from more variable environments carry more core trade-off genes.
- Add pH, oxygen and carbon-source covariates to the abundance model, to address the uncontrolled confounders.

## [[concepts/lakehouse-namespace-migration-tenancy-and-authentication|Lakehouse namespace migration, tenancy and authentication]]

- Audit the live catalog to list which collections are dotted-only, underscore-only or both. This would replace the current guidance that migration is "still ongoing" with a concrete map.
- Test whether `get_group_sql_warehouse` and `DESCRIBE` permissions diverge across principals. This would show how widespread the metadata-versus-data access gap is beyond the NMDC case.
- Re-check whether `genomad_mobile_elements` or `bakta_amr` has been ingested. The IS-element versus DNA repair split of COG L clusters depends on it.
- Measure how often long sessions hit token expiry, to decide whether an automatic refresh outside JupyterHub is worth building.

## [[concepts/lanmodulin-clade-restriction-and-xoxf-co-occurrence|Lanmodulin clade restriction and xoxF co-occurrence]]

- Compute the clade-restriction rate for housekeeping and other marker families at the same 62-genome resolution. This would show whether 100 % restriction for lanmodulin is unusual against an empirical baseline.
- Repeat the lanmodulin survey on a larger genome set. This would test whether the restriction holds beyond the 62-genome resolution.
- Inspect the 13 lanmodulin-without-xoxF genomes for missed xoxF annotations and other lanthanide-handling genes. This would separate annotation incompleteness from alternative pathways.
- Align representative lanmodulin proteins from the 22 M. extorquens genomes, as the report proposes.
- Recompute the 79.0 % co-occurrence with a baseline-calibrated threshold in place of the fixed 80 %. This would show whether the H3b null result depends on the threshold.

## [[concepts/limits-of-keyword-and-marker-based-functional-annotation|Limits of keyword and marker-based functional annotation]]

- Run the proposed LLM pass over eggNOG Description and bakta product text for the 462-OG "other / unannotated" Bacillota_B bucket. Recount categories against the keyword scan to measure the undercount.
- Re-run the clay_confined_subsurface iron-reduction comparison with PFAM plus CXXCH detection in place of K07811, K17324 and K17323. This would test whether the rock-attached signature survives.
- Rebuild the ribosomal housekeeping class from KEGG's modern bacterial r-protein KO list. Check whether the bimodal Sankoff/n_present distribution disappears.
- Audit other generic KOs for specificity, as was done for K02030, by comparing KO hit counts with bakta product matches.
- Check which PFAMs in other marker panels are silently absent, as PF14537 is, before relying on PFAM-only detection.

## [[concepts/limits-of-transposon-based-essentiality-calls|Limits of transposon-based essentiality calls]]

- Test whether the 227 FBA–TnSeq discordant ADP1 genes are enriched for pathways or regulatory functions. This would show whether discordance reflects model error or partial-function tolerance.
- Relate variably essential families to metabolic pathway completeness, including absence of alternative pathways.
- Cross-reference the Database of Essential Genes to find families essential outside the Fitness Browser organisms. This would check the Proteobacteria sampling bias.
- Correct essential-gene calls for gene length and test how many short-gene calls survive. This would size the insertion bias.
- Run the 48 organisms against a BBH-independent orthology method to see how many orphan essentials gain orthologs.

## [[concepts/lineage-novelty-and-reference-database-culture-bias-across-environmental-gradients|Lineage novelty and reference-database culture bias across environmental gradients]]

- Run the proposed SILVA NR99 full-length 16S phylogeny on NEON alkaline-soil OTUs. This would separate true divergence from poor GTDB representation.
- Compare sequencing effort per pH range in public databases. This tests the reverse-causality concern about sampling effort.
- Repeat the pH analysis with a second taxonomy or reference set, using the same per-record OLS and logistic tests. This checks whether the trend depends on GTDB alone. See [[concepts/genomic-discovery-gap-indices-and-database-representation-bias]].
- Repeat the analysis in the benthic and surface-water NEON studies against a relevant gradient. This asks whether the culture-bias signal appears outside soil.

## [[concepts/linking-exometabolic-phenotypes-to-pangenome-gene-content|Linking exometabolic phenotypes to pangenome gene content]]

- Build a strain-to-genome mapping for the WoM organisms, starting with Bacillus and Rhizobium, which have many genomes. This would allow species-level matching.
- Compute E/(E+I) per organism and test it against pangenome openness and accessory gene counts at genus level. Compare genera with few genomes, such as Escherichia coli with 2, against deep genera.
- Test whether Emerged metabolites are tied to accessory-cluster genes, using GapMind pathway completeness as an intermediate. Add transcriptomics where available.
- Repeat the genus-level analysis at species level on a subset, to measure how much signal genus resolution loses.

## [[concepts/linking-fitness-assay-genes-to-pangenome-clusters|Linking fitness-assay genes to pangenome clusters]]

- Rerun the AMR and conservation links at a looser identity threshold (for example 90%), with a paralog filter. Compare the number of linked genes and AMR fitness measurements, to size the undercounting from the 100% threshold.
- Repeat the core versus accessory tests with FB species stratified by genome count (under 20 versus 20 or more). This would show whether the null result holds where core calls are more reliable.
- Fix the Dyella79 locus-tag mapping, for example through a tag crosswalk, and add it back to Phase 2. This would test whether one organism changes the downstream results.
- Check whether the 4 unmatched organisms and the 10 low-coverage organisms differ taxonomically from the retained set. That would test the claim that exclusion causes no systematic bias.
- Add a link route for the 17,479 unlinked dark genes, such as relaxed-identity search. This would shrink the 31% coverage gap.

## [[concepts/linking-isolate-and-strain-records-to-reference-genome-databases|Linking isolate and strain records to reference genome databases]]

- Run the GCA→`genome_id` join for BacDive, with prefix and version handling. Measure how much of the 55,107 unmatched strains it recovers and compare with the 38.4% and 43.4% species-name figures.
- Compare the 10 versus 31 heavy-metal isolates after accession matching, to see whether the validation sample grows.
- Apply the genus-consistency check to all ENIGMA linkages and to other short-identifier projects. Count false matches avoided.
- Test whether metagenomic data in the ENIGMA CORAL genome/assembly tables allow species-level matching to Fitness Browser organisms.
- Run the deferred NMDC genus-loss sensitivity analysis.

## [[concepts/literature-coverage-bias-and-text-mining-limits|Literature coverage bias and text-mining limits]]

- Replace the heuristic domain classification with an NCBI taxonomy lookup. This would quantify domain coverage accurately and show how many of the 14,798 Unknown organisms can be assigned.
- Run a temporal trend analysis of literature concentration. It would show whether a broader or narrower set of genes is studied each year.
- Build a negative-control set, such as genes with known characterization in non-PMC sources. It would estimate how often text mining misses real literature.
- Repeat the ENIGMA literature-rescue channel with abstract or full-text screening instead of titles only. It would test whether the zero result survives a deeper search.
- Compare PaperBLAST counts for environmental bacteria with curated sources such as Swiss-Prot. This would size the open-access bias.
- Apply the same Gini and top-share measures to other gene-literature collections. This would test whether the concentration seen in PaperBLAST is general.

## [[concepts/matching-exometabolite-profiles-to-gene-fitness-experiments|Matching exometabolite profiles to gene-fitness experiments]]

- Run the proposed gene-fitness versus metabolite-production analysis in pseudo3_N2E3 and pseudo13_GW456_L13, to test whether metabolic output predicts essentiality.
- Resolve conditions programmatically by ChEBI ID to enlarge the anchor frame for FB concordance checks.
- Use metagenomes instead of 16S amplicons to reach species or strain level for field-to-FB matching.
- Obtain consumption data beyond the 2018 WoM snapshot to test whether consumed metabolites predict essentiality.
- Add WoM data for E. coli BW25113 beyond the 12 sulfur-focused observations, so the Keio strain match can be used.

## [[concepts/measured-fitness-as-independent-evidence-of-carbon-utilization|Measured fitness as independent evidence of carbon utilization]]

- Test whether the reference-organism lauric acid call transfers to ENIGMA isolates. Run growth assays on the isolates, or check their genomes for orthologs of the genes that carry the measured fitness. This would close the gap between a reference-bacterium call and an isolate call.
- Run the InChIKey re-match across all Fitness Browser carbon-source experiments and count how many other compounds gain measured-fitness calls. This would show whether lauric acid is an exception.
- Audit the 109 manual condition-to-compound mappings against structural identifiers. This would measure how many false negatives the mapping creates.
- Compare measured-fitness calls with annotation-filtered calls for the same compounds. This would show how much each route adds to the other.

## [[concepts/mechanisms-and-confounders-of-copy-number-variation-in-pangenomes|Mechanisms and confounders of copy-number variation in pangenomes]]

- Split COG L clusters into IS-element loci and true DNA repair loci, using mobile-element cross-references, to test whether the signal is transposase-driven.
- Restrict to high-completeness, low-contamination genomes and rerun NB03, to test whether fragmentation inflates the L effect.
- In species with 200+ high-quality genomes, compare copy-count distributions conditional on cluster presence between adaptive and housekeeping clusters.
- Correlate paralog copy count with fitness in the ~30 Fitness Browser–pangenome-linked species, to test dosage selection.
- Run dN/dS on paralog pairs together with mobile-element context to separate purifying, neutral and mechanistic explanations.
- Test the natural_expansion null on families not selected for paralog count ≥ 3, to remove the circularity.

## [[concepts/mechanisms-of-ecology-linked-gc-shifts|Mechanisms of ecology-linked GC shifts]]

- Estimate recombination rates per lineage in the species with the largest GC effects, and test whether GC offset tracks recombination (gBGC).
- Compare the substitution spectrum, especially G→T, between niche-defined lineages to test the oxidative-damage candidate.
- Estimate Ne and mutation rate for focal species to check whether the drift-barrier argument holds for them.
- Run within-species codon usage analyses controlled for GC to test nutrient-responsive selection.
- Use divergence times to test whether offsets scale with generations since lineage split.

## [[concepts/metabolic-capability-versus-fitness-dependency|Metabolic capability versus fitness dependency]]

- Redo the dependency classification with GapMind per-step gene assignments in place of SEED proxies. This tests whether the 15.8% latent fraction and the category contrast survive less noisy mapping.
- Link FB organisms to GapMind clades through a correct taxonomy key. This would allow a clade-level H2a conservation comparison.
- Recompute latent fractions using only condition-matched experiments, for example carbon-source assays for carbon pathways. This would show how much laboratory bias inflates the latent fraction.
- Run the deferred NB04 pathway-step mapping for FW300-N2E3 tryptophan. This would separate biosynthetic, catabolic and regulatory fitness genes.
- Apply one threshold set and one pathway list to both the 7-organism classification and the 48-organism analysis. This would show whether their latent shares can be compared.
- Calibrate the importance threshold against known essentials from essential_metabolome, and test whether "all latent pathways become important" survives a null that applies the median threshold to random condition subsets.

## [[concepts/metabolic-competition-versus-direct-antagonism-in-pathogen-inhibition|Metabolic competition versus direct antagonism in pathogen inhibition]]

- Cross-validate the taxonomy-augmented model (R² = 0.360). This would show whether the direct-antagonism share survives out of sample.
- Run the proposed comparative genomics of the top antagonist isolates against low-inhibition conspecifics. This would identify the antagonism mechanisms.
- Add biofilm, pH and iron assays to test the unmeasured 64%.
- Test in the mouse model whether direct antagonism outweighs niche coverage.

## [[concepts/metabolic-guild-co-occurrence-and-redox-driven-segregation|Metabolic guild co-occurrence and redox-driven segregation]]

- Test the syntroph–fermenter pairing with metagenomic or metatranscriptomic evidence of H₂, formate and acetate exchange genes. This would move the +0.55 coupling beyond correlation.
- Measure nitrate, oxygen and sulfate directly along the plume at each well. This would test whether the −0.67 and −0.75 exclusions track electron acceptor availability.
- Sample more than 9 wells, or repeat over time, to give the guild correlations more statistical power. Compare them with a null model that accounts for plume-entry position.
- Check whether the Bdellovibrio–fermenter coupling holds after correcting for total biomass or compositional effects.

## [[concepts/metabolic-model-prediction-of-growth-defects-among-dispensable-genes|Metabolic model prediction of growth defects among dispensable genes]]

- Regress continuous FBA flux on growth rate across all dispensable genes, to test whether flux carries information that binary class lacks.
- Run FBA with the carbon source matched to each assay, and check whether the glucarate sign reversal disappears.
- Compare the class-level test with the per-carbon-source correlations on the same gene sets, to see whether weak per-condition flux signals survive class-level grouping.
- Repeat the analysis on organisms with a larger TnSeq-essential subset, since all 478 triple-covered ADP1 genes are dispensable.
- Expand FBA flux coverage beyond 15% of genes to raise the number of genes in the comparison.

## [[concepts/metabolic-pathway-gap-filling-by-unannotated-genes|Metabolic pathway gap-filling by unannotated genes]]

- Run direct EC and domain matching of the 5,398 high-confidence candidates against the specific missing step in each gapped pathway. This would close the gap between organism-level co-occurrence and gene-to-step assignment.
- Predict structures with AlphaFold for the top candidates in Marinobacter, D. desulfuricans ME-23 and P. stutzeri, then test the best ones enzymatically.
- Check lower-confidence GapMind calls (steps_missing) for serine biosynthesis in D. vulgaris.
- Apply ICA-based methods to fitness data of gapped organisms to find gene modules that per-gene analysis misses.
- Extend beyond GapMind's carbon and amino acid scope with pathway sources covering other metabolism.

## [[concepts/metabolic-versatility-oxygen-tolerance-and-metal-tolerance|Metabolic versatility, oxygen tolerance and metal tolerance]]

- Challenge sulfate-reducing bacteria with zinc and copper, alongside H2S-negative controls, to test H2S → chalcophilic metal tolerance. More negatives than 8 would close the power gap.
- Rerun the oxygen-tolerance comparison with more anaerobes in the Fitness Browser–BacDive validation, to replace the n = 1 *Methanococcus* case.
- Fit enzyme-breadth models with genome size and phylogeny as covariates, to test whether the small negative association survives. See [[concepts/phylogenetic-confounding-of-phenotype-metal-tolerance-associations]].
- Test the shared-driver scenario by adding genome size, versatility and biofilm capacity to the niche-breadth PGLS (phylogenetic generalized least squares) model.

## [[concepts/metabolite-production-versus-utilization-discordance|Metabolite production versus utilization discordance]]

- Run the GapMind step mapping (NB04) on the 231 tryptophan fitness genes to settle overflow versus active catabolism.
- Repeat the WoM, FB and BacDive comparison for Pseudomonas stutzeri RCH2 to test generality.
- Compare trehalose and tryptophan WoM profiles across media, including R2A, to separate constitutive from overflow production.
- Test tryptophan cross-feeding with paired sample-level data, as NB09c did for the CD module, before community modelling.

## [[concepts/metadata-and-annotation-coverage-gaps-biasing-environmental-genome-cohorts|Metadata and annotation coverage gaps biasing environmental genome cohorts]]

- Re-run the species-level ecotype tests on the 3,838 NaN-embedding genomes after tracing their coordinates. This would show whether the NaNs come from ocean or polar sites.
- Compare ENVO-based classes with keyword harmonization on the genomes that have env_broad_scale, to measure the accuracy of the keyword mapping.
- Extend geographic-sensitivity testing to the 24 GC species that lack enough lat_lon, by recovering coordinates from geo_loc_name.
- Re-estimate annotation-gap resolution after weighting by organism annotation quality, to separate real gaps from reference bias.
- Try alternative embedding distances or environmental metadata directly, to see whether the null ecotype result depends on the AlphaEarth metric.
- Run the PySpark coverage scan of pfam_annotation_gff and annotation_enzyme_commission per NEON workflow, to see whether soil genera can re-enter the H4 analysis.
- Check sample_accession prefixes per metal-resistance hotspot and normalise by log(n_MAGs), to test whether the Atacama and USA clusters are sampling artefacts.
- Redo the Pseudomonas environment prediction at genome level with genome-specific isolation sources, to test whether majority-vote labels and the 53% P. aeruginosa share weaken the signal.

## [[concepts/metadata-introspection-versus-data-read-access-in-spark-based-catalogs|Metadata introspection versus data-read access in Spark-based catalogs]]

- Run DESCRIBE DATABASE EXTENDED under principals with different grants, and compare the results with COUNT(*) on the same tables. This would show whether the ForbiddenException is specific to the kesciencero/microbialdiscoveryforge principal.
- Write an audit helper that deduplicates get_databases() to dotted names and records, for each database, whether introspection and counts succeed. This would give a reusable access-surface map.
- Re-run the NMDC audit with a principal that can read database descriptions. This would recover any steward-authored notes missed so far.

## [[concepts/metagenome-based-cross-validation-of-genomic-trait-predictions|Metagenome-based cross-validation of genomic trait predictions]]

- Run the full NMDC permutation test that shuffles sample labels, using Spark access to raw per-sample matrices. This would replace the partial null approximations with a proper null for the coupling inflation.
- Populate NMDC abiotic data for the metabolomics-overlap samples. Then rerun H1 with partial correlation or mixed-effects models on pH, temperature and total organic carbon.
- Test the taxonomy-based inference independently for prophage genes, for example by comparing inferred burden with directly measured prophage content in samples that have assemblies.
- Repeat the PHB and prophage correlations on a subset of NMDC samples balanced across environment types, to check the terrestrial/soil bias.
- Compare genus-level SSO patterns with the 78%-coverage class-level traits, to test sensitivity to the genus-annotation coverage gap.
- Run shotgun metagenomics at the same spatial resolution in the SSO study, to test taxonomy-based inferences and capture reads lacking genus-level classification.
- Use metagenomic data, if present in ENIGMA CORAL genome/assembly tables, to match Fitness Browser organisms at species or strain level.

## [[concepts/metal-coverage-gaps-and-proposed-validation-experiments|Metal coverage gaps and proposed validation experiments]]

- Run the proposed Mn, Cr, U and W RB-TnSeq panels in the named organisms. Then repeat the core-enrichment test, to see whether the uranium null reflects neutrality or low power.
- Run the La/Ce panel in Putida, Cup4G11, Keio and Marino. Compare the La and Ce profiles to test shared versus element-specific tolerance.
- Add the standard metal panel for the two *M. maripaludis* strains, to validate the 54 novel candidates per strain and the archaeal gap.
- Build libraries for *Acidithiobacillus*, *Geobacter* and *Leptospirillum*, to remove the no-TnSeq-data gap for validating bioleaching predictions.
- Add iron-limitation conditions to the Caulobacter compendium. This would allow the untested iron-flux hypothesis arm to be tested.

## [[concepts/metal-fitness-breadth-and-magnitude-across-metals-and-organisms|Metal-fitness breadth and magnitude across metals and organisms]]

- Test uranium, chromium, mercury, cadmium, selenium and manganese in at least 5 organisms each. This would show whether the DvH and psRCH2 patterns for rare metals generalize.
- Run metal experiments on Pseudomonas putida KT2440, the only FB organism with none.
- Recompute the 12.3% (Fe) and 11.2% (Mo/W) versus 2.7-4.4% (toxic metals) comparison after removing genes that also show NaCl fitness defects. This would separate metal-specific magnitude from shared osmotic vulnerability.
- Normalize important-gene fractions by experiment count per organism. This would test whether the high values for DvH and SynE reflect biology or profiling depth.
- Apply the counter_ion_effects gene classification to the atlas's metal-only genes. This would test the report's suggestion that it refines the finding that these genes are less core.

## [[concepts/metal-gene-density-and-ecological-niche-breadth|Metal-gene density and ecological niche breadth]]

- Pre-register and run the inverse PGLS (niche breadth predicting metal density) on a held-out genus set, to settle the direction of the association.
- Re-test archaea with more genera, or with a pooled power calculation, to see whether β ≈ −0.014 is real or underpowered.
- Compare the BacMet-only and all-non-ambiguous KO sets with explicit multiplicity control, to explain why the sets differ in strength.
- Complete the BacDive culture-based niche breadth replication, which is still pending.
- Test density and metal type diversity together in one PGLS on the same genera, to separate the two predictors.

## [[concepts/metal-resistance-co-occurrence-with-mobile-gene-transfer-hubs|Metal resistance co-occurrence with mobile gene-transfer hubs]]

- Test whether the GT2–T4SS enrichment holds after controlling for phylogeny, since the 376-genome result is a raw Mann-Whitney comparison.
- Check whether metal resistance genes lie physically near T4SS or GT2 loci, to separate co-location from genome-level enrichment.
- Compare GT2-hub genomes with the metal type diversity measure used in the niche-breadth PGLS, to see if hubs have broader repertoires.
- Repeat the comparison in the 22,356 MAGs with coordinates to see if the enrichment tracks biogeography.

## [[concepts/metal-resistance-genes-within-amr-catalogs|Metal resistance genes within AMR catalogs]]

- Recompute AMR prevalence by environment with mer and ars families separated from classical antibiotic classes, to see how much of the habitat contrast survives.
- Run the proposed co-localization analysis of metal and antibiotic resistance genes against IS elements and integrons, to test the mobile-element interpretation of the COG P enrichment.
- Repeat the metal ecology tests with the "other" category excluded, to see whether weaker hits affect the results.
- Test whether reclassifying metal efflux genes out of the transport category changes the BV-BRC resistance comparison.

## [[concepts/metal-resistance-repertoire-breadth-and-ecological-niche-breadth|Metal resistance repertoire breadth and ecological niche breadth]]

- Analyse time-series genomes of metal resistance alongside range shifts, or run longitudinal metal-enrichment experiments on defined communities. This would separate expansion-driven from acquisition-driven scenarios.
- Reconcile the positive type-diversity result with the negative per-Mb KO density result. Compute both metrics on the same genera and tree.
- Test shared-driver candidates such as metabolic versatility and biofilm capacity as explicit covariates in PGLS.
- Test whether measured metal tolerance phenotypes track repertoire breadth. Gene presence alone failed validation elsewhere.

## [[concepts/metal-responsive-ica-fitness-modules|Metal-responsive ICA fitness modules]]

- Re-run the module-level metal-specificity test using the atlas's pre-computed z-scores, to see whether the 0 metal-specific modules result survives.
- Apply ICA to metal conditions alone to test whether cross-resistance genes form coherent regulatory units.
- Compare modules defined at several |weight| cutoffs and recompute core fractions, to test whether the membership threshold changes conservation.

## [[concepts/metal-specific-versus-pleiotropic-stress-gene-classification|Metal-specific versus pleiotropic stress gene classification]]

- Test shared-stress versus metal-specific genes for functional enrichment with COG, KEGG and PFAM annotations and hypergeometric tests, closing the gap that the current comparison is descriptive.
- Run the NB05 partial correlation models in soil_metal_functional_genomics to test whether COG-metal associations are metal-specific or a generic multi-metal stress response.
- Rerun metal_specificity with the counter_ion_effects rule on matched organisms, to test whether the 14.7% versus 39.8% osmotic overlap gap is methodological.
- Repeat the conservation analysis using only genes important for metals but not other stresses, to separate core stress response from metal-resistance evolution.
- Validate the classes against the Fitness Browser specificphenotype table.
- Sweep the sick-rate threshold finely, with per-organism experiment counts, to see where per-metal rankings change.

## [[concepts/metal-tolerance-determinants-and-shared-stress-confounding|Metal tolerance determinants and shared-stress confounding]]

- Run per-metal phenotype tests (catalase for copper, urease for nickel) instead of composite scores, to see whether specific phenotypes predict specific metals.
- Profile per-metal fitness of urease+ and urease- bacteria within one class, ideally Gammaproteobacteria, to separate nickel-specific from general tolerance.
- Run RB-TnSeq on matched urease+/- strains under nickel versus other metals.
- Test the shared-stress versus metal-specific classification for functional enrichment with hypergeometric tests, and re-run it with experiment-count-aware NaCl thresholds.
- Repeat the conservation analysis using only genes important for metals but not other stresses, to separate core stress response from metal-resistance gene evolution.
- Run the pending NB05 partial correlation models on soil COG-metal associations, to test whether they are metal-specific or generic.
- Test the YebC proline-rich transporter hypothesis, for example by checking YebC fitness against proline-rich metal transporter expression under metal stress.
- Control genome size in the host-versus-environment comparison, to test the genome-size explanation.

## [[concepts/meter-scale-spatial-structure-and-distance-decay-of-subsurface-communities|Meter-scale spatial structure and distance-decay of subsurface communities]]

- Resample the grid at several times to test whether the east-west axis and the U3-M6-L7 corridor persist. This would close the single-timepoint gap.
- Link the residuals to measured plume geochemistry at each well. This would test whether the corridor tracks the flow path.
- Add wells along the east-west axis, or use a denser grid, to see whether the borderline directional Mantel result (p = 0.092) strengthens.
- Recompute the full pairwise Bray-Curtis matrix to settle whether U3–M4 or U3–L9 is the most dissimilar pair.
- Repeat the analysis at larger spacings to compare meter-scale decay with kilometer-scale studies.

## [[concepts/mobile-element-origin-of-costly-non-conserved-genes|Mobile-element origin of costly, non-conserved genes]]

- Run the proposed genomic context analysis: test whether costly+dispensable genes cluster in genomic islands, near tRNA genes or at scaffold edges. This would move the claim beyond keyword and annotation evidence.
- Repeat the burden classification with a stricter rule than a single experiment with max_fit > 1, to see whether the mobile-element enrichment survives fitness-data noise.
- Re-link genes below the 90% identity threshold and widen the ortholog set beyond 48 organisms, to check how many orphans and singletons are artifacts.
- Compare mobile-element enrichment among costly+dispensable genes with length-matched costly+conserved genes, to separate the length confound from origin.
- Annotate the unannotated half with sequence- or structure-based tools, to learn whether it is also mobile-element debris.

## [[concepts/mobile-elements-and-horizontal-transfer-of-plant-interaction-genes|Mobile elements and horizontal transfer of plant-interaction genes]]

- Ingest or obtain geNomad mobile-element predictions and replace the transposase and MGnify proxies, to resolve the genus-versus-genome discrepancy.
- Reconstruct gene trees for plant markers and compare them with species trees to identify incongruent HGT branches directly.
- Test the shedding hypothesis by comparing mobile-element counts per genome with core fraction within the same plant-associated genera.
- Repeat the mobilome comparison with rhizosphere biome data if it becomes available, to remove the soil-only limit.

## [[concepts/mobile-genetic-element-context-of-horizontally-acquired-gene-families|Mobile genetic element context of horizontally acquired gene families]]

- Complete the batched or full-Spark neighborhood scan for Bacteroidota PUL and Mycobacteriaceae mycolic-acid. This would test the report's expectation that those scans leave the headline unchanged.
- Add an ICE-specific detector, such as relaxase or integrase-plus-conjugation-module neighborhoods, to the cargo scan. This would close the stated blind spot for PUL transfer.
- Examine the PSII subunits at the high end (K02720 at 22.1%) against a Poisson baseline per KO. This would show whether the spread of 3.5% to 22.1% exceeds chance.
- Split COG L clusters into IS-element loci and true DNA repair loci, using mobile-element annotation if available, to test whether the L signal is transposase-driven.
- Compute dN/dS on paralog pairs together with mobile-element context to separate the copy-number explanations.
- Replace the proxy-based HGT measures in the plant microbiome and truly dark gene analyses with direct mobile-element annotations once available, to check whether proximity and singleton signals hold.

## [[concepts/mobile-genetic-element-retention-in-cultured-isolates-versus-episomal-loss|Mobile genetic element retention in cultured isolates versus episomal loss]]

- Run the bakta-based accessory comparison of plasmid- and prophage-borne content between cultured isolates and subsurface MAGs. It would test whether episomal MGE-borne metal resistance is specifically depleted.
- Add direct mobile-element predictions, such as geNomad, once they are ingested. They would replace the transposase/integrase proxies and show whether the genus-versus-genome mobilome signal is real.
- Compare plasmidome sequencing from ORFRC with isolate genomes from the same site. This would show which episomal elements cultivation or genome sequencing misses.
- Test whether virB4/virD4 enrichment in cultured genomes is chromosomal or plasmid-linked by checking contig context. That would check the integrated-machinery explanation.

## [[concepts/modular-architecture-and-co-occurrence-of-prophage-genes|Modular architecture and co-occurrence of prophage genes]]

- Test several species within a few well-sampled phyla. This would show whether the one-species-per-phylum pattern holds within phyla. [src: prophage_ecology]
- Run the proposed split analysis: core backbone (A, D, F) against accessory functions (B, C, E, G). [src: prophage_ecology]
- Validate the E and G module definitions, for example with curated integrase and anti-defense gene sets. This would show whether their weak co-occurrence reflects biology or definition. [src: prophage_ecology]
- Pool sparse head morphogenesis (B) data across more genomes to test whether its weak signal is due to sparsity. [src: prophage_ecology]

## [[concepts/module-level-enrichment-artifacts-from-broad-substrate-enzymes|Module-level enrichment artifacts from broad-substrate enzymes]]

- Re-run the other NEON module-level enrichments with per-KO step assignment, to find modules driven by one housekeeping KO.
- Test whether K14731 in the palsa-peat Acidobacteriota co-occurs with K14733-carrying community members, to check the partner-supply interpretation.
- Dissect the merD-driven mer operon enrichment KO by KO, with more double-signal KOs, to see whether it survives without merD (see [[entities/mercury-resistance-mer-genes]]).
- Compare field-only calls under alternative core definitions, to quantify how many ribosomal-style artifacts remain.

## [[concepts/multi-criterion-design-of-protective-microbiome-formulations|Multi-criterion design of protective microbiome formulations]]

- Measure the full 10-pair interaction matrix for the five-species core. This would test the additive-scoring assumption and could re-rank the formulations.
- Run the proposed mouse comparison of k=2, k=3 and k=5 to test coverage against engraftability.
- Screen Micrococcaceae and other respiratory Actinobacteria for a lung-adapted replacement for M. luteus.
- Re-run the bootstrap with uncertainty in engraftability as well as inhibition, to see whether sizes separate once both are varied.

## [[concepts/multi-evidence-triangulation-of-metabolic-annotation-gaps|Multi-evidence triangulation of metabolic annotation gaps]]

- Test the 44 high-confidence gene-reaction assignments by CRISPRi knockout on the specific carbon sources. Start with rxn02185 and rxn03436 across 9 organisms. This would supply the validation the tiers lack.
- Run enzyme prediction tools (DeepEC, CLEAN) on the 50 EC-less reactions, and follow with biochemistry. This targets the weakest-resolved class.
- Check which of the 105 unresolved pairs have candidate genes with no detectable sequence homology, and apply structure prediction and Foldseek remote-homolog search to those. This would test whether structure-based search reaches gaps that BLAST cannot.
- Assess ADP1 gapfill confidence using pangenome conservation. This would show whether the tiering approach transfers to a model that depends heavily on gapfilling.
- Map fitness-important genes to specific GapMind pathway steps. This would show whether they are biosynthetic, catabolic or regulatory.

## [[concepts/notebook-provenance-and-session-isolation-in-agent-assisted-analysis|Notebook provenance and session isolation in agent-assisted analysis]]

- Audit every project's README and REPORT for NBxx references and compare them with `git log` notebook history. This would show how common the missing-history gap is beyond genotype_to_phenotype_enigma.
- Check committed notebooks across projects for empty output cells or zero outputs, to measure how often in-place execution lost results.
- Test whether worktree-per-session isolation removes wrong-branch commits in multi-session use. The evidence so far is one observed incident.
- Compare adversarial and standard review on the same notebooks, with provenance checks added, to see which gaps each catches.

## [[concepts/ontology-versus-name-pattern-categorization-in-pathway-enrichment-tests|Ontology versus name-pattern categorization in pathway enrichment tests]]

- Re-run v1.7 with a regex that includes heme and iron terms. Compare it to the v1.8 hierarchy result to separate schema coverage from schema type.
- Run the v1.8 hierarchy test species-resolved (NB07b). Check whether the iron/heme theme appears per species, where the v1.7 test was untestable.
- Audit regex-defined gene sets elsewhere, such as the Caulobacter peptidoglycan set, against a curated hierarchy. Count false positives and false negatives.
- Apply KEGG BRITE or the GO biological-process subontology to KEGG/EC-level data. Test whether any verdict flips.
- Check whether the 12-theme overlay was fitted after seeing the data. A pre-registered theme list would test that.
- Re-run the iron/heme test after per-KO step assignment, to check that no broad-substrate enzyme drives a theme. This addresses the housekeeping-enzyme caveat.
- Repeat a GapMind-based complementarity test at finer than 80-category resolution. This would test whether the plant_microbiome_ecotypes null reflects category coarseness.

## [[concepts/operon-organization-versus-functional-coupling-of-pathway-support-genes|Operon organization versus functional coupling of pathway support genes]]

- Map the position of pqqC and acdS in genomes where both occur, to tell operon or island linkage from independent co-selection. This closes the gap left by the pgp_pangenome_ecology proposal.
- Compute the distance and cofitness of cross-subsystem gene pairs (Complex I, PQQ, iron acquisition) in ADP1. This tests whether the coupling is purely biochemical.
- Repeat the extra-operon versus near-operon partner split for the ADP1 support network. This would let it be compared directly with the AMR figures.
- Check whether the single cross-category operon within the aromatic pathway is conserved in other aromatic degraders.

## [[concepts/organism-coverage-and-attrition-in-cross-organism-fitness-conservation-analyses|Organism coverage and attrition in cross-organism fitness conservation analyses]]

- Re-run the metal specificity analysis after fixing the locusId type mismatch for the 7 excluded organisms. Compare specificity profiles of recovered and retained genes, to test whether attrition biased the results.
- Repeat core-enrichment tests with metal concentration normalized to MIC (minimum inhibitory concentration). This would show whether dose differences drive the cross-species differences.
- Apply phylogenetic independent contrasts alongside strain deduplication. This extends the 22-to-18 organism check.
- Test the rare metals (manganese, chromium, uranium, tungsten) in at least 5 organisms each. This would settle whether the DvH and psRCH2 patterns hold more widely.
- Link the 26 unlinked organisms to pangenomes, perhaps with a looser identity threshold than 100%. Then test whether the conservative threshold undercounts effects.
- Cap or standardize experiment numbers per organism, as the SynE outlier suggests. Then recompute shared-stress fractions.

## [[concepts/organism-selection-and-taxonomic-coverage-bias-for-experimental-characterization-of-dark-genes|Organism selection and taxonomic coverage bias for experimental characterization of dark genes]]

- Rerun the covering sets with tractability weights varied, to see whether Bacteroides thetaiotaomicron (tractability 0.3) enters the selected set. This would test how much the Route B ranking depends on the tractability assumption.
- Recount top-500 dark genes by clade from the underlying tables, to settle the 78% versus 417 discrepancy.
- Extend the NB11c genus-level mapping beyond the 25 organisms to archaeal and Epsilonproteobacteria candidates, since those clades have severe or high FB gaps.
- Test whether the ~100 universal dark-gene families show concordant phenotypes in one added Firmicute and one added Actinobacterium, to check the cross-phylum testing proposal.
- Compare the 10 Phase 2 organisms excluded for low DIAMOND coverage against the extended set, to see whether better coverage would restore taxonomic breadth.

See also [[concepts/reference-database-coverage-and-phylogenetic-bias-in-annotation-gap-estimates]] and [[concepts/organism-coverage-and-attrition-in-cross-organism-fitness-conservation-analyses]].

## [[concepts/organism-specific-versus-mechanism-specific-wiring-of-amr-support-networks|Organism-specific versus mechanism-specific wiring of AMR support networks]]

- Test the co-regulation versus compensation interpretations by comparing cofitness partners under conditions where the pump is and is not expressed.
- Repeat the Jaccard comparison with organisms matched for phylogeny and gene count, to check the dispensability confound directly.
- Test whether resistance-island members share partners within an organism more than non-island AMR genes.
- Compare partner sharing for core versus accessory AMR genes, to test whether acquisition history shapes integration.

## [[concepts/pairwise-interaction-among-commensals-in-competition-assays|Pairwise interaction among commensals in competition assays]]

- Run the 10-pair matrix to close the gap of 5 untested pairs, then compare measured pair effects with the additive scores and correct the NB05 and NB05b rankings.
- Use the full matrix to pick the 3- and 4-member subsets to advance to mouse models.
- Obtain true per-substrate co-culture data, because the current carbon-utilization table duplicates the interaction table.
- Clarify whether the 3 pairs in the assay description or the 5 unique pairs in the synergy table define the tested set.
- Related design questions for phage cocktails are in [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]].

## [[concepts/pan-bacterial-prevalence-phylum-distribution-and-mobility-of-anti-phage-defense-systems|Pan-bacterial prevalence, phylum distribution and mobility of anti-phage defense systems]]

- Recompute the prevalence of every family with family-specific Pfam markers, as was done for Cas1, to bound the annotation-driven inflation.
- Run the SNIPE versus non-SNIPE COG V density comparison with Spark Connect.
- Add mobile-element annotations such as GeNomad to test whether low-core defense clusters sit near mobile elements.
- Repeat the core/accessory splits per phylum, restricted to species with at least 20 genomes.

## [[concepts/pangenome-conservation-of-metabolic-model-discordant-genes|Pangenome conservation of metabolic-model discordant genes]]

- Repeat the discordance test with a population-level pangenome for ADP1 strains. This would show whether the species-level resolution limit hides an effect.
- Test the 227 discordant genes for pathway and regulatory-function enrichment, which the pangenome test did not cover.
- Run the discordance test in other Acinetobacter species. This would show whether the null result is species-specific or universal.
- Compare discordant genes against the missing dispensable genes. This would show whether the two sets overlap.

## [[concepts/pangenome-openness-and-its-correlates|Pangenome openness and its correlates]]

- Re-run the AMR and CAZyme openness correlations with a fixed-size genome subsample per species. This would test how much of each signal survives removal of the genome_count confound.
- Vary the 5% frequency threshold in the AMR variability index. This would test whether rare-gene accumulation explains the negative correlation with openness.
- Estimate AMR gene gain and loss rates from phylogenetic tree distances. This would show whether acquired resistance genes are gained faster than lost.
- Track CAZyme gain and loss across related species in different biomes. This would separate adaptive acquisition from ancestral retention in Bacillota_A and Bacteroidota.
- Test whether pathway variability still predicts openness in a lineage-aware model with sampling depth as a covariate, using the 18/21 groups result as the baseline.
- Repeat the openness analysis with alternative openness metrics, gene-function strata and a lifestyle interaction, to test whether the null for environment and phylogeny effects depends on one metric.
- Test whether the negative PGP-richness correlation with openness survives control for genome count, as the singleton-fraction metric may carry the same sampling confound seen for CAZymes.

## [[concepts/pangenome-scale-prediction-of-metal-tolerance-from-gene-content|Pangenome-scale prediction of metal tolerance from gene content]]

- Run the H3 test across 27K species and check it against BacDive polymetallic isolation environments, closing the gap that the 27K-species cross-resistance prediction is untested.
- Apply per-species hypergeometric enrichment and check whether the environmental dose-response survives, closing the residual genome-size confound.
- Measure P. putida on a full metal panel to test the atlas's top-ranked Fitness Browser prediction.
- Build a regulatory or expression-based model and compare it with presence/absence on the same validation set.

## [[concepts/paralog-expansion-and-gene-copy-number-constraint|Paralog expansion and gene copy-number constraint]]

- Repeat the 2×2 class × core-status copy-number test with J and C analysed as separate mixed classes. This would show whether they behave like housekeeping in core clusters and like adaptive in accessory clusters.
- Extend the stratified test beyond the ~20% of clusters in the F, H, L, V, M, K partition. A finer functional annotation would close the extrapolation gap for "other" clusters.
- Compute per-phylum core and accessory ratios. This would test whether the 4.0× to 15.4× spread reflects accessory-genome size and mobility.
- Rerun the P4-D3 HPK versus recent-LSE correlation within strata of annotation density and cultivation status, excluding DPANN and CPR. This would test whether sparse HPK detection explains the drop from Alm's 207-genome r ≈ 0.74.
- Compute per-genome HK-family paralog counts directly, as Alm 2006 did, alongside the tree-aware gain attribution on the same genomes. This would separate the operationalization difference from the scale difference.
- Run HPK and TCS family copy numbers through the core/accessory stratification. This would link the correlations to the paralog-expansion question.
- For the 20 universally essential families that contain paralogs, check whether the paralogs are core or accessory. This would test the context-dependence interpretation of essentiality.

## [[concepts/pathobiont-co-occurrence-modules-versus-cross-feeding-with-commensals|Pathobiont co-occurrence modules versus cross-feeding with commensals]]

- Test the shared-environment reading directly. Fit the E1_CD A. caccae × pathobiont pairs with covariates for inflammation, bile-acid and oxygen proxies, and see whether the coupling disappears.
- Repeat the paired sample-level triangle test in a second cohort. This would tell whether the NB09c null is a single-cohort data-scope limit.
- Measure butyrate with a targeted short-chain fatty acid assay in paired samples. This would show whether the weak HMP2 butyrate signal comes from LC-MS undersampling.
- Test whether E3 modules show metabolic structure with oral-taxa-aware or stratified analysis. This would settle whether E1-specific cocktail rules fail in E3.
- Check the ecotype switching of F. plautii and E. coli with bootstrapped module stability. This would show whether per-patient cocktail specificity is robust.
- Quantify collateral depletion by simulating removal of 3+ module members and tracking A. caccae and bile-acid transformers in the network.

## [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy|Pathobiont target prioritization for IBD phage therapy]]

- Run a multi-cohort meta-analysis of E3 candidates (M. gnavus, F. plautii, B. wexlerae) to replace single-study support.
- Reformulate E1 differential abundance so ecotype-markers separate from CD drivers.
- Test strain-resolved AIEC targeting against the pks/iron-positive subset.
- Annotate each candidate with cross-cohort support and ecological cost before cocktail drafting.
- Check E. bolteae for biosynthetic clusters missed by the catalog, to test the blind spot.

## [[concepts/pathogen-metabolic-adaptation-in-the-lung-and-stability-of-competition-targets|Pathogen metabolic adaptation in the lung and stability of competition targets]]

- Test the inhibition assay against ExoS+/PAO1-type strains. This would close the gap between identical predicted catabolism and unvalidated measured inhibition.
- Compare GapMind predictions with measured growth on the seven PA14 substrates in several lung isolates. This would check whether pathway completeness predicts utilisation.
- Characterise the 53-genome TCA-deficient minor cluster by growth and by competition with commensals. This would test the suggestion that it is more vulnerable.
- Re-run the metatranscriptome comparison for amino acid catabolism genes specifically, in stable versus exacerbation samples. This would show whether the target pathways stay expressed while others are downregulated.
- Measure carbon profiles of *A. baumannii* and *K. pneumoniae* against the same commensal set. This would show how pathogen-specific a formulation must be.

## [[concepts/pathway-completeness-inference-from-ko-annotations-and-pleiotropic-enzymes|Pathway completeness inference from KO annotations and pleiotropic enzymes]]

- Re-run the phaC class analysis after mapping Pfam accessions to eggNOG domain names, to assign Class I-IV across all 11,792 clusters.
- Test phaR with an independent search, such as profile HMMs, to separate annotation failure from true absence.
- Check whether precursors-only species carry phaC-adjacent genes or genomic context, to split true partial PHB capability from housekeeping thiolase and reductase hits.
- Repeat module enrichment with per-KO step assignment, to measure how often one shared enzyme drives a call.
- Compare KO-based pathway calls with GapMind calls for the same genomes, to quantify missed divergent enzymes.

## [[concepts/peptidoglycan-remodeling-and-tol-pal-engagement-after-outer-membrane-lps-loss|Peptidoglycan remodeling and Tol-Pal engagement after outer-membrane LPS loss]]

- Run pulse-chase lipidomics after exogenous fluorescent phospholipid loading in rescued Caulobacter. This would turn the retrograde-transport inference into a measurement.
- Test Tol-Pal function in conditional-depletion strains, which avoid the essentiality problem.
- Re-run the PG-remodeling set with the two false positives removed, to confirm the 28-locus count and direction.

## [[concepts/ph-driven-niche-partitioning-and-genus-co-occurrence-in-contaminated-subsurface-communities|pH-driven niche partitioning and genus co-occurrence in contaminated subsurface communities]]

- Run compositionally aware SparCC on the full 100WS ASV matrix to test whether the two clusters survive.
- Resolve sample-to-location names and link strain-isolation wells to per-well geochemistry, closing the local-versus-global gap.
- Measure pH-dependent growth of Cluster A and B strains, and test whether genomic features predict pH tolerance.
- Test whether metal-gene-rich genera cluster at lower pH, using the speciation prediction.

## [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap|Phage availability for gut pathobionts and the gut-anaerobe phage gap]]

- Query INPHARED and IMG/VR for phages of H. hathewayi, F. plautii and lytic M. gnavus, to test whether the gap is real or reflects curation (see also [[concepts/literature-coverage-bias-and-text-mining-limits]]).
- Screen the 5- and 8-phage cocktails against AIEC isolates from patient stool, to replace PhageFoundry strain coverage with patient coverage.
- Check whether the cocktail members are tail-fiber-driven Myoviridae or narrow Siphoviridae, using the family host-range rates, to judge how robust coverage is to receptor variation.
- Add CRISPR-spacer host prediction to the HMP2 viromes, to assign the 80 % Unknown fraction to hosts.
- Test the cocktail in vivo, since no HMP2 phage name matches PhageFoundry.
- Evaluate lytic-locked engineering of M. gnavus phages or the glucorhamnan-synthesis target as non-cocktail routes.

## [[concepts/phage-resistance-versus-metabolic-cost-trade-off-at-receptor-transporters|Phage resistance versus metabolic cost trade-off at receptor transporters]]

- Measure growth on D-mannose and D-glucosamine in matched SNIPE-bearing and SNIPE-free strains. This would test directly whether SNIPE leaves transporter function intact.
- Compare the fitness cost of carrying SNIPE with the cost of man knockouts in one genetic background. This would put a number on the claimed absence of cost.
- Screen genomes for SNIPE alongside ManXYZ presence or loss. This would test whether the co-occurrence holds beyond the cited organism.
- Test whether phages that evolve alternative injection mechanisms escape SNIPE as well as man mutants. This would show whether the resolution is durable.

## [[concepts/phylogenetic-breadth-and-pangenome-conservation-of-dark-genes|Phylogenetic breadth and pangenome conservation of dark genes]]

- Map the 415K paradox clusters onto the GTDB phylogeny to find the phyla and families with the most conserved-yet-novel proteins.
- Test whether the top kingdom-level true knowledge gaps (COG0468, COG0443, COG0491) are essential under all conditions, to check the untested suggestion that essentiality hides them from Route A.
- Compare the top-50 and top-100 lists from the species-count ranking and the original ranking, to see which genes drop out.
- Check whether the larger species-tier share by gene than by OG comes from the FB-only fallback assignments, by recounting tiers without those 19,014 genes.
- Intersect the widespread domain families with the metal-conservation tiers, to test whether pangenome breadth tracks fitness pleiotropy.
- Place truly dark genes into the full-pangenome OG tiers, to test whether their lower core fraction matches the kingdom-level share seen for dark OGs.

## [[concepts/phylogenetic-confounding-of-environment-amr-associations|Phylogenetic confounding of environment-AMR associations]]

- Fit a phylogenetically corrected model of AMR composition on environment, using a tree rather than categorical taxonomy. This would test whether the family-level result holds with finer structure.
- Partition AMR variance between phylogeny and environment. This would test the report's statement that phylogeny likely explains much more.
- Find families that span several environments but are not mostly clinical, and test them. Most families were untestable for lack of environment spread.
- Repeat the within-family test using a within-phylum HGT-aware null. This would address the masking by the parent-phylum anchor.

## [[concepts/phylogenetic-confounding-of-gene-co-occurrence|Phylogenetic confounding of gene co-occurrence]]

- Resolve the reference-genome mapping in the co-inheritance data, then recompute stratified phi for all 9 organisms. This addresses the 7-of-9 limit.
- Add species with far-stratum genomes, or sample more distant genomes, to test whether cofit-pair phi falls further with distance.
- Replace phylum-level partial correlation in the phage-defense analysis with a phylogenetic mixed model. This tests whether the arms race is within-genus.
- Rerun the ecotype analysis with core-genome trees to separate adaptive ecotypes from demographic subpopulations.
- Fit PGLS on the cazyme data if a resolved species tree becomes available.

## [[concepts/phylogenetic-confounding-of-phenotype-metal-tolerance-associations|Phylogenetic confounding of phenotype–metal tolerance associations]]

- Fit phylogenetic generalized least squares (PGLS) or phylogenetic PCA to test phenotype–metal associations with phylogeny removed. This would replace class-stratified checks with a formal test.
- Profile per-metal fitness of urease-positive and urease-negative bacteria within one class, ideally Gammaproteobacteria. This would test nickel-specific tolerance.
- Expand matched metal-utilization phenotypes beyond 24 records, to allow a real validation.
- Use lineages where Gram stain varies within class, to separate Gram stain from taxonomy.

## [[concepts/phylogenetic-distribution-of-phb-synthesis-across-bacteria-and-archaea|Phylogenetic distribution of PHB synthesis across bacteria and archaea]]

- Repeat the family tests with a phylogenetically aware model, to check that enrichment is not just shared ancestry within Pseudomonadota.
- Compare the 0% phyla (Campylobacterota, Gemmatimonadota, Nanoarchaeota, Marinisomatota) against genome completeness, to separate true absence from missing annotation.
- Improve environmental metadata for the "other_unknown" species, then re-test the freshwater/wastewater versus marine/host skew. See [[concepts/environmental-variability-and-storage-polymer-pathway-enrichment-feast-famine-hypothesis]].
- Test the Pieja et al. methanotroph split (Type I versus Type II) across GTDB methanotroph genomes.

## [[concepts/phylogenetic-signal-of-gene-content-and-traits|Phylogenetic signal of gene content and traits]]

- Run subsampled ANI Mantel tests for species with >500 genomes, including E. coli and K. pneumoniae, as the report proposes.
- Re-test core versus acquired signal with a metric insensitive to low variance, to separate artifact from biology.
- Estimate λ for AMR traits in archaea with more genera, since the 48-genus result is ≈0.
- Test whether the clonal-lineage interpretation of acquired AMR holds with MGE context data.
- Re-estimate archaeal B_std λ with non-amplicon data to test whether the low value reflects sparse 16S sampling.

## [[concepts/phylogenetic-structure-versus-ecological-adaptation-in-gene-content-patterns|Phylogenetic structure versus ecological adaptation in gene-content patterns]]

- Overlay core-genome phylogenetic trees on ecotype assignments to separate ecological adaptation from demographic substructure.
- Test whether ecotype-defining COG categories correlate with environmental source in species with soil, host-associated or aquatic metadata.
- Re-run ecotype clustering with HDBSCAN to test sensitivity to clustering method.
- Scale the ecotype analysis to all 456 eligible species.
- Apply stricter phylogenetic control to species with few ANI clusters but many genomes, and extend geographic tests to species with sparse lat_lon.
- Use nonlinear methods in place of linear partial correlations to look for ecological effects they may miss.
- Test whether pathway gaps cluster by phylogeny or by ecology.
- Run PGLS or phylogenetic logistic regression on Pseudomonas lifestyle-pathway associations with the GTDB species tree.
- Replace categorical phylum control in the phage-defense analysis with a phylogenetic mixed model.
- Add explicit phylogenetic correction to the Salmonella and Phenylobacterium metabolic cluster–environment tests.

## [[concepts/phylum-level-confounding-of-habitat-specific-anaerobic-gene-content|Phylum-level confounding of habitat-specific anaerobic gene content]]

- Run the within-phylum test inside Bacteroidota, Pseudomonadota and Acidobacteriota, to see whether enrichment survives outside Bacillota_B.
- Run a genus-level Bacillota_B pangenome analysis separating Desulfosporosinus, BRH-c8a and BRH-c4a. This would show whether the 5-versus-19 comparison hides lineage structure.
- Check sulfate-reduction operon integrity at strain level, for example dsrA functionality, to test the annotation-propagation caveat.
- Add genomes from more deep sites to increase the n=5 anchor set within Bacillota_B.

## [[concepts/porewater-bias-as-a-general-signature-of-cultivation-based-subsurface-collections|Porewater bias as a general signature of cultivation-based subsurface collections]]

- Apply the SR/IR marker framework to granite-hosted Olkiluoto, basalt-hosted Oak Ridge and salt-cavern cohorts, to test lithology generality.
- Run [[entities/cultivation-bias-diagnostic]] at other sites that have both cultured and MAG collections, to test whether the signature is universal.
- Resolve the IR-side clay narrative by testing whether iron-reduction markers beyond multi-heme cytochromes separate porewater from rock-attached fractions.
- Check whether the Oak Ridge enrichments hold within single phyla, to separate cultivation bias from Pseudomonadota-heavy collection composition.

## [[concepts/pqq-cofactor-biosynthesis-support-in-xoxf-bearing-genomes|PQQ cofactor biosynthesis support in xoxF-bearing genomes]]

- Run the sequence-level analysis of the ~897 no-PQQ-detected xoxF genomes described above, to separate fragmentation, pseudogenization and community-PQQ acquisition.
- Use an independent detection tool, as the prophage report proposes for its own case, to estimate bakta's over-calling rate for PQQ.
- Test whether the partial eggNOG pqq class (1–4 of A-E) is mostly annotation gaps, by checking it against bakta products gene by gene.

## [[concepts/predictability-of-binary-growth-phenotypes-from-gene-content|Predictability of binary growth phenotypes from gene content]]

- Test whether adding GapMind pathway-completeness features to the GBDT improves the conditions with no GapMind or CSP coverage. This targets the ~76% coverage gap.
- Collect more training pairs for nitrogen, antibiotic and metal conditions. Then check whether the AUC below 0.5 for nitrogen is a data-size effect or a feature limit.
- Calibrate FBA false positives against the GBDT per condition class. This would show whether combining them keeps FBA's high recall while improving precision.
- Extend condition-specific interaction features to organic acids, the weakest class in the full model.
- Run the genus-blocked test on conditions with rare catabolic pathways, such as turanose and adonitol, to see if any feature set rescues them.

## [[concepts/predictability-of-continuous-growth-kinetics-from-gene-content|Predictability of continuous growth kinetics from gene content]]

- Compute gRodon S-value or ENC from the CGCMS GenBank files and test whether it explains µmax variation under the same genus-blocked holdout. This closes the gap on whether ribosomal efficiency adds signal.
- Control for GC content, or restrict comparisons to similar-GC genera, when testing CUB. This addresses the GC confound.
- Add expression data or enzyme-kinetic proxies to the KO model. This tests whether the biological-limit explanation holds.
- Repeat the holdout with more than 7 strains in the cross-strain test, and compare within-genus with cross-genus splits. This separates phylogenetic confounding from a true absence of signal.

## [[concepts/production-versus-consumption-coverage-in-exometabolomic-databases|Production versus consumption coverage in exometabolomic databases]]

- Re-run the WoM ingestion pipeline once newer data exist, then check for organism Decreased actions. This closes the missing-consumption gap.
- Ingest the NLDM dataset, or check GNPS2 for it, and recompute E/I novelty rates on a larger organism set.
- Once consumption exists, test whether consumed metabolites predict gene essentiality.
- Trace how the 486 consumption associations were derived from a snapshot without a consumption action. This would settle the tension above.

## [[concepts/prophage-anti-defense-genes-and-host-phage-arms-races|Prophage anti-defense genes and host-phage arms races]]

- Test whether module G anti-defense genes co-localize with defense-system genes in the same genomes. The prophage ecology report proposes this to test the arms race at the genomic level. [src: prophage_ecology] This would check the defense-island interpretation directly.
- Relate per-genome anti-defense repertoire to per-genome defense-system counts, using the phylum and genome-size controls of the defense GLM. This would link the environmental enrichment to the defense-burden scaling.
- Repeat the arms-race tests on the full 293K-genome tree, including MAGs, to check the extrapolation that the report calls untested.
- Compare AMR gene distances to prophage markers with anti-defense gene distances, as in [[concepts/prophage-proximity-and-amr-gene-conservation]]. That would show whether anti-defense genes sit unusually far from the prophage backbone.

## [[concepts/prophage-density-and-amr-repertoire-breadth-across-species|Prophage density and AMR repertoire breadth across species]]

- Test whether AMR genes sit physically near prophage markers within genomes of high-density species. This would separate direct transduction from shared accumulation in open pangenomes.
- Add pangenome openness as a covariate in the species-level model to test the open-pangenome explanation.
- Repeat the analysis with a stricter, intact-prophage definition. This would show whether over-counting and domesticated remnants inflate rho.
- Run a phylogenetic regression, such as PGLS (phylogenetic generalized least squares), on the species data. This would test the within-phylum argument formally.
- Include niche breadth from AlphaEarth together with prophage density to see whether each adds explanatory power for AMR breadth.

## [[concepts/prophage-proximity-and-amr-gene-conservation|Prophage proximity and AMR gene conservation]]

- Re-run the proximity test on all genomes per species instead of 20, to check whether the OR of 1.10 and the threshold pattern hold. This closes the sampling gap.
- Repeat the analysis with base-pair distances rather than gene ordinals, to see whether the reversal at 3–5 genes survives.
- Model species-level ORs against covariates such as phylogeny, AMR burden and prophage marker density, to explain why only 33 of 74 species have OR>1.
- Separate core phage components from cargo near markers, for example by checking whether the closest neighbors are phage structural genes, to test the reversal hypothesis.
- Compare proximity effects between strict prophage markers and annotation-broad prophage definitions, to see how false positives change the result.

## [[concepts/provenance-overloading-of-dataset-labels-in-the-data-lakehouse|Provenance overloading of dataset labels in the data lakehouse]]

- Apply the provenance audit to other tenants that co-host external mirrors, to test whether the six-class framework generalizes.
- Test the inferred harm directly. Compare the resources chosen in past projects with the best-fitting NMDC resource, to see whether the label caused wrong choices.
- Check whether catalog prefix grouping hides other cross-tenant resources the way it hides nmdc_arkin, nmdc_mags and nmdc_neon.
- Verify the evaluation and lambda agency mappings against program documentation.

## [[concepts/pseudomonas-aeruginosa-strain-diversity-and-representativeness-of-reference-strains|Pseudomonas aeruginosa strain diversity and representativeness of reference strains]]

- Run the PAO1 and mucoid PROTECT isolate assays, to test whether the PA14 result transfers to ExoS+ strains.
- Correlate strain-group virulence, biofilm and resistance traits with the 1,358-gene accessory genome.
- Re-annotate the 291 intermediate PROTECT genomes for T3SS effectors, to remove the annotation gap in the PAO1-like and PA14-like counts.
- Test whether the minor TCA-lacking lung cluster of 53 genomes responds differently to the formulation.
- Test spatial refuge in biofilm-adapted strains against metabolic advantage, to settle which mechanism explains resistance to exclusion.

## [[concepts/realized-versus-theoretical-cross-collection-data-reuse|Realized versus theoretical cross-collection data reuse]]

- Re-run the realized-use audit on notebooks and research plans, not only READMEs. This would show how far the 77% figure and the five zero-use bridges are artifacts of README-only reading.
- Pilot one analysis per idle bridge, starting with kbase ↔ refdata through gtdb_taxonomy and kescience ↔ refdata through AlphaFold IDs. Each pilot would test whether shared keys give usable joins.
- Test the explanation for concentration by checking whether documentation quality and topic overlap, rather than table count, predict a tenant's project count.
- Before building any nmdc bridge, split the nmdc tenant by provenance so the BioSample mirror and Pfam vocabulary are not counted as NMDC data.

## [[concepts/reannotation-lag-versus-genuinely-unannotatable-dark-genes|Reannotation lag versus genuinely unannotatable dark genes]]

- Re-run the Bakta reclassification on the 6,427 truly dark genes with a newer database release, to see whether the residue keeps shrinking.
- Check whether reclassified product descriptions are specific or generic, such as "putative" or DUF names. This would test how much of the 83.7% is real resolution.
- Test the genomic-island hypothesis by mapping truly dark genes against island predictions, not only the 12% near mobile elements.
- Repeat the resolved-versus-resistant comparison on archaeal genomes beyond Methanococcus. That would measure the database-coverage bias.
- Extend pangenome linkage to the 17,479 unlinked dark genes and run Bakta on them. That would show whether the 83.7% rate holds outside the linked subset.

## [[concepts/reference-database-coverage-and-phylogenetic-bias-in-annotation-gap-estimates|Reference-database coverage and phylogenetic bias in annotation-gap estimates]]

- Re-run the AlphaFold MSA depth analysis with a taxonomically balanced subsample, or with weights by genus, to see how much the 29.3% bridge coverage shifts the depth distributions.
- Compare annotation-gap resolution rates in a larger, non-Proteobacterial organism set, such as all 48 Fitness Browser organisms. This would test whether Bacteroides thetaiotaomicron's 20% is a clade effect.
- Characterise the 70.7% of clusters without a UniRef100 bridge by taxon, to test the claim that they skew toward poorly characterised organisms.
- Re-check dark genes in Methanococcus and other archaea against UniProt, InterPro and newer bakta database versions to separate annotation lag from real novelty.
- Use more than the representative sequence per cluster when looking up MSA depth, to measure the representative-sequence bias.

## [[concepts/reference-database-table-choice-and-pfam-versioning-in-lakehouse-queries|Reference-database table choice and Pfam versioning in Lakehouse queries]]

- Run the 22-marker plant_microbiome_ecotypes audit on all of `bakta_pfam_domains` with version-stripped joins. This would show whether the gaps come from missing hits or from ID format.
- Add the version-mismatch rule between `signature_acc` and `pfam_id` to the `kbase_ke_pangenome` pitfalls file, where it is currently undocumented.
- Redo the phb_granule_ecology PHA synthase class analysis using InterProScan accessions, and compare it with the proposed name mapping on the 11,792 phaC clusters.
- Test GCA-to-genome_id matching for BacDive in Spark and measure the coverage gain.

## [[concepts/reliability-and-coverage-limits-of-gapmind-pathway-predictions|Reliability and coverage limits of GapMind pathway predictions]]

- Run GapMind on E. coli genomes, or use eggNOG EC-to-KEGG mapping, to test whether the 7-organism pilot result holds across all 45 Fitness Browser organisms.
- Obtain step-level GapMind output to test exact concordance with ModelSEED gapfilling, which pathway-level step counts could not do.
- Count rows per genome-pathway pair in the Lakehouse table to settle whether it holds one row or one per step.
- Compare core-level scoring with genus-level max-aggregation on the same plant-compartment data to quantify how much scope alone changes completeness.
- Repeat the FW300-N2E3 check in more organisms, including cases where GapMind predicts growth but the pathway is unused.
- Add a finer-than-pathway layer, such as gene-level annotations or KEGG aromatic-degradation modules, to test the niche-specific and strain-level signals that the 18-, 62- and 80-pathway sets cannot resolve.
- Analyze within-species Pseudomonas pathway variation to test whether metabolic ecotypes exist.

## [[concepts/reliability-of-kegg-ortholog-markers-for-multi-heme-cytochrome-iron-reduction|Reliability of KEGG ortholog markers for multi-heme cytochrome iron reduction]]

- Re-run the corrected detector on other KBase Data Lakehouse cohorts that used KEGG KOs for omcS or mtrCAB-type genes, to find other silent substitutions the NB04 note suggests.
- Validate the triple-signal detector against genomes with known Geobacter and Shewanella iron-reduction phenotypes, to measure its false-positive rate. Nitrite-reductase-like PFAM hits are one likely source.
- Check each signal separately on the anchor_deep cohort (n=9), to see which one drives the 5/9 result and how the small sample limits the null comparisons.
- Add a KO-identity check, comparing the KO name with the intended function, to marker-mining workflows before thresholds are applied.

## [[concepts/reliability-of-species-level-bacdive-consensus-phenotypes|Reliability of species-level BacDive consensus phenotypes]]

- Report n, raw record count and the four utilization categories for every compound in the FW300-N2E3 comparison. This would show which discordances other than tryptophan can be called.
- Resolve why tryptophan is given as n=50 in one place and n=52 in another, by tracing the strain deduplication.
- Rerun the trehalose and other variable-compound calls at the GTDB subclade level within Pseudomonas_E fluorescens_E. This would test whether species consensus hides clade structure.
- Repeat the metal-utilization validation with a broader metabolite match, so that more than 24 records are available.

## [[concepts/representativeness-of-reference-genome-collections-for-environmental-field-isolates|Representativeness of reference genome collections for environmental field isolates]]

- Compare phenotype predictions for ENIGMA isolates from models trained on clinical-dominated data versus environment-matched data. This would test whether the transfer-learning bias is real.
- Quantify, for each ENIGMA genus, the share of reference genomes from non-clinical sources, as was done for Pseudomonas and Rhodanobacter. This would extend the genus-level profile beyond two genera.
- Repeat the Microbial Atlas comparison at finer than genus resolution. This would close the genus-level limit.
- Test whether the pH gap in soil frontier areas also appears in subsurface sites.

## [[concepts/resistance-islands-and-co-occurrence-of-amr-genes|Resistance islands and co-occurrence of AMR genes]]

- Map islands to plasmid versus chromosome location, integron boundaries and IS elements. This would test the mobile-element reading.
- Build a PanKA-style model on island co-occurrence to predict which AMR genes will be co-acquired. Hold out species to check predictive power.
- Compare island co-occurrence with physical gene distance, as proposed for pqqC and acdS. This would separate linkage from co-selection.
- Test whether islands of intrinsic core genes differ from accessory islands in phi and size.

## [[concepts/resource-darkness-of-compound-catabolism|Resource-darkness of compound catabolism]]

- Run a PaperBLAST and abstract-level literature pass on the alkaloid and terpenoid dark compounds. This would test how many of the 74 move from dark to callable, and it closes the title-only screen gap.
- Query MIBiG for the six biosynthesis-known compounds. This would show whether catabolic routes are documented before any enrichment is committed.
- Re-run the dark call with audited compound mappings and added pathway coverage. This would separate identifier and scope failures from real absence of determinants.
- Start anonymous enrichment and metagenomics on a few necromass-heavy fully orphan compounds. This would test whether the hardest bucket yields determinants at all.

## [[concepts/robustness-and-replication-of-niche-breadth-associations|Robustness and replication of niche-breadth associations]]

- Rerun the coreness-matched permutation with other matching variables, such as genome size or functional category, to see which feature of the null sets matches the observed β.
- Test the Firmicutes and Bacteroidetes within-phylum results with more genera or a pooled model with phylum interactions, to separate low power from true absence of effect.
- Find a genus set outside the 1,073 primary genera and a niche-breadth metric with phylogenetic signal, to give a truly independent replication.
- Compare KO sets that differ in BacMet-only versus broader curation, to explain why the BacMet-only set is borderline.
- Fit the AusMicrobiome subset with phylogenetic-diversity-matched subsamples of P1, to test the proposal that reduced diversity inflates β.
- Sweep the MicrobeAtlas prevalence threshold between the original and the strict 5% level, and compare β and its standard error at matched genus numbers, to separate sample-size loss from a real change in effect.
- Recompute MicrobeAtlas niche breadth with a finer aquatic taxonomy (marine, freshwater and others) to test whether the aquatic category's outsized contribution reflects real habitat diversity.
- Add genome size as a covariate in the metal-density and metal-types niche-breadth models, as the PHB analysis did, to test whether those associations are confounded in the same way.

## [[concepts/robustness-of-exploratory-associations-to-coverage-fraction-and-site-covariate-specification|Robustness of exploratory associations to coverage, fraction and site covariate specification]]

- Fit mixed-effects ENIGMA site models with well/location random effects, to close the gap left by coarse location_prefix terms.
- Add depth, location cluster and sampling date covariates with compositional controls to the ENIGMA adjusted models.
- Collect more high-coverage samples, especially for the species-proxy mode where n=1, to test whether the q=0.046 result holds.
- Apply the allowlist p-column correction to every model table so no adjusted p-values escape BH-FDR.
- Run the CWM coverage-fraction robustness check for PRJNA1084851 and the 5 km and 20 km copper sensitivity analyses.

## [[concepts/sampling-bias-and-metadata-sparsity-in-amr-resistome-surveys|Sampling bias and metadata sparsity in AMR resistome surveys]]

- Re-run the species-level clinical versus environmental AMR comparison after reweighting or subsampling to equalise clinical and environmental genome counts per species. This would test how much of the "clinical carries more AMR" result is sequencing bias.
- Compare AMRFinderPlus results with a homology- or profile-based search for novel resistance genes in environmental genomes. This would measure how much the known-gene focus biases the comparison.
- Re-run the temporal trend test using only genomes with curated, validated collection dates, including the *S. aureus* and *K. pneumoniae* positive controls. This would check whether the null reflects the data or real absence of trends.
- Test whether the 18.7% of AMR clusters without mechanism and the Other/Unknown species bins are random with respect to environment. This would bound the bias they introduce.
- Pilot manual or model-assisted curation of isolation source for a sample of Other/Unknown genomes. This would show how many could be placed in an environment and how that changes the ecotype tests.

## [[concepts/sampling-scope-and-generalizability-of-pangenome-wide-tests|Sampling scope and generalizability of pangenome-wide tests]]

- Repeat the copy-number class test with CPR, Patescibacteria, additional Spirochaetota and archaeal species added. This would show whether the result holds beyond the five covered phyla.
- Rerun the copy-number test on the tightest-quality genome subset, conditioning on completeness and N50. This would address the quality caveat.
- Run the test on species outside the 50–300-genome range. This would check the oversampling of well-studied taxa.
- Test finer functional partitions for the clusters currently labelled "other". This would show whether the class effect extends beyond the housekeeping and adaptive classes tested.
- Add several species per phylum to the prophage and defense tests. This would give within-phylum replication.

## [[concepts/selective-filtering-of-communities-by-lignin-enrichment|Selective filtering of communities by lignin enrichment]]

- Test whether the Pseudomonas/Acinetobacter takeover is lignin-specific. Enrich the same base community on a non-aromatic carbon source and compare 16S profiles. This would separate aromatic selection from general selection for fast growers.
- Resolve the Sphingomonas result. Measure aromatic catabolic gene content and abundance across rounds to see why a known aromatic degrader declines.
- Track the 163 surviving OTUs across rounds to learn whether the filter tightens further or stabilizes after the first passage.
- Check the base community's rare Pseudomonas and Acinetobacter for lignin-derived aromatic catabolism genes, which would show whether selection acts on pre-existing rare members.

## [[concepts/selective-prebiotics-for-commensal-consortia|Selective prebiotics for commensal consortia]]

- Run the proposed sole-carbon-source growth test of the five core species and PA14 on the six candidate substrates. This tests the genomic prediction directly.
- Compare measured selectivity ratios with the expectation of >10 for sugar alcohols, against <1 for tested amino acids.
- Run the k=2, k=3 and k=5 mouse arms with and without xylitol plus xylose, pairing xylitol with *S. salivarius* and xylose with *N. mucosa*.
- Test single prebiotics against a multi-prebiotic cocktail to check the species-specificity hypothesis.
- Check in mixed culture whether commensal use of these substrates also feeds PA14. This would address the cross-feeding concern.

## [[concepts/sequence-clustering-resolution-and-protein-family-definition|Sequence clustering resolution and protein family definition]]

- Re-run the PaperBLAST clustering at more thresholds, for example 40% and 70%. Check whether singleton fractions and the largest families change smoothly or jump. This would test how much the 50% cutoff shapes family counts.
- Aggregate the UniRef50 HK clusters to HK family level and repeat the Alm 2006 test. This would show whether the lost signal comes from the cluster unit.
- Carry out the planned KO aggregation of the HGT analysis. Compare its effect sizes with the UniRef50 ones to test the stated expectation.
- Measure within-cluster MSA depth variation, not just the representative's depth. This would size the representative-sequence bias.
- Compare the 90% DIAMOND matches with a looser threshold for fast-evolving genes. This would show how many genes the 90% cutoff misses.

## [[concepts/sequence-composition-and-conservation-of-unannotatable-genes|Sequence composition and conservation of unannotatable genes]]

- Refit the truly dark versus annotation-lag comparisons with gene length as a covariate (or length-matched controls) to see which differences in core fraction, GC and essentiality survive.
- Re-test ortholog breadth with a more sensitive homology search than BBH, to check whether narrow breadth is partly missed distant homologs.
- Extend ortholog coverage to the 16 FB organisms lacking it, to test whether the 3-of-65 concordance result holds.
- Test whether the higher essential fraction in dark genes persists after excluding short genes, where insertion counts are low.
- Stratify MSA depth versus annotation by core/accessory status.

## [[concepts/shallow-alphafold-msa-depth-and-annotation-of-conserved-core-genes|Shallow AlphaFold MSA depth and annotation of conserved core genes]]

- Stratify the depth–domain correlation by core, auxiliary and singleton class, to see whether the gradient is steeper in one class.
- Compare [[entities/esmfold]] pLDDT with AlphaFold MSA depth for the same clusters, to find proteins novel in sequence space but potentially foldable without homologs.
- Map the 415K paradox clusters onto the GTDB phylogeny, to find the phyla and families with the highest densities of conserved-yet-novel proteins.
- Join the paradox list to fitness scores, to give paradox proteins experimental evidence of function. See [[concepts/structure-fitness-integration-of-mutant-fitness-data-with-predicted-protein-structures]].
- Predict AlphaFold structures for the motility-related dark genes and check their MSA depth, to test the pathway-step assignments that lack confirmation.

## [[concepts/shared-dispensability-as-a-confound-in-cofitness-enrichment|Shared dispensability as a confound in cofitness enrichment]]

- Run the mean-fitness-matched permutation (−0.05 to +0.05) on the AMR support networks. This would show whether flagellar and biosynthesis enrichment is AMR-specific.
- Split cofitness by antibiotic versus standard conditions. This would test whether AMR–flagella cofitness is elevated only under antibiotic stress.
- Summarize flagellar knockout mean fitness across FB experiments. This would check whether the dispensability premise holds.
- Apply the same matched-permutation design to phage defense and secondary metabolite genes. This would show whether the signal is general to dispensable genes.

## [[concepts/shared-metal-and-osmotic-stress-fitness-determinants|Shared metal and osmotic stress fitness determinants]]

- Test the proposed mechanisms directly. Run hypergeometric functional enrichment on shared-stress versus metal-specific genes, to replace the descriptive SEED comparison.
- Replicate the hierarchy for Mn, Cd, Se, Hg, Fe, Mo and W in organisms beyond DvH. This would give cross-organism replication.
- Re-estimate overlap across a range of NaCl thresholds, including n_sick >= 2 and mean_fit, with experiment count normalized. This would show how far 39.8% depends on the threshold.
- Run the metal_specificity replication with fit < -1 and no |t| > 4 on matched organisms, to test whether the 14.7% and 39.8% figures converge.
- Compare dose-matched metal and NaCl experiments, to see whether overlap depends on the concentration relative to tolerance.
- Run the pending partial correlation models on the soil COG-metal associations, to separate metal-specific from generic stress signals.

## [[concepts/single-metal-dominance-versus-distributed-metal-type-diversity-effects|Single-metal dominance versus distributed metal-type diversity effects]]

- Rebuild the metal-type vocabulary with more than 7 categories and repeat leave-one-out PGLS. This would separate a distributed signal from a near-threshold result.
- Run leave-one-out on the MAG KO sets and on the genus data with the same metals. This would test whether the MAG uniformity matches the genus pattern.
- Compare leave-one-out models with permutation-matched random predictor compression. This would show how much of the lost significance is pure power loss.
- Fit a phylogenetic mixed model that includes within-genus structure for other arms-race-style associations. This would address the ancestry question the phage-defense report left open.

## [[concepts/small-cohort-and-phylogenetic-confounding-in-lineage-level-comparisons|Small-cohort and phylogenetic confounding in lineage-level comparisons]]

- Add clay-isolated Bacillota_B genomes and rerun the per-genus enrichment, to see whether the anchor-count 3–5 effects hold up.
- Join the GTDB taxonomy table to run phylum-stratified analyses, replacing the genus-level proxy.
- Fit penalized or mixed-effect models for the plant-association markers, since the genus fixed-effects logit failed.
- Rerun the within-species subclade test with harmonised accessions, restricted to genomes that have tree coverage.
- Add a rock-attached Bacillota_B cohort to test the porewater-bias limit.

## [[concepts/small-sample-limits-in-community-amplicon-statistics|Small-sample limits in community amplicon statistics]]

- Repeat the lignin enrichment with n>=5 per group to test whether pairwise PERMANOVA and OTU-level tests can pass FDR. This addresses the permutation floor.
- Re-sequence the ITS libraries at higher depth. This would show whether depth or true stochasticity drives Round 2 within-group BC near 1.0.
- Record extraction and library-prep batch metadata so batch effects can be tested.
- Run a dispersion-aware analysis to separate location from dispersion effects in PERMANOVA.
- Complete the Procrustes bacterial–fungal concordance test once ITS replicate variability falls.

## [[concepts/soil-metabolite-richness-under-warming-and-substrate-depletion|Soil metabolite richness under warming and substrate depletion]]

- Add the quantitative NOM, metabolomics and proteomics layers from nmdc_arkin. This would test whether the richness drop reflects real depletion rather than detection limits.
- Resolve ChEBI labels for the top differential hits, then run KEGG module enrichment to see which pathways the heated-only and control-only metabolites belong to.
- Check whether the organic-horizon trend (p=0.209) becomes significant with more samples, and whether any per-metabolite hit survives BH-FDR.

## [[concepts/sources-and-prevalence-of-eukaryotic-contamination-in-prokaryote-targeted-metagenomes|Sources and prevalence of eukaryotic contamination in prokaryote-targeted metagenomes]]

- Test whether the algal-plastid versus root-fungal source split holds within batch-controlled aquatic and plant-associated cohorts. This would show whether the matrix differences survive study confounding.
- Extend the within-study design to aquatic and plant-associated studies, to test whether the vegetation and geography effect generalizes beyond soil.
- Re-test the depth association within single studies that record depth. This would show whether the cross-study ρ=−0.29 is real or a study artifact.

## [[concepts/spark-query-scale-limits-and-notebook-session-constraints-in-lakehouse-analyses|Spark query scale limits and notebook-session constraints in Lakehouse analyses]]

- Test autoBroadcastJoinThreshold = -1 on the UniProt joins and on the NB10 workload, to see which join shapes it helps or hurts.
- Implement the batched or full-Spark Stage 6 filter for the Bacteroidota PUL analysis and measure its real cost against the 1-2 day estimate.
- Rerun the ecotype analysis off-peak across all 456 eligible species and record query times against cluster load.
- Measure the actual idle-timeout threshold on JupyterHub to test the scheduler explanation.
- Rerun the proxy resistome analyses per genome with sort-merge joins, to check how far the species-level proxies differ.
- Time presence-matrix extraction on a copy of gene and gene_genecluster_junction partitioned by genome_id and gene_cluster_id, to test the digest's root-cause claim.

## [[concepts/spatial-matching-of-environmental-samples-to-genomes|Spatial matching of environmental samples to genomes]]

- Rerun the copper COG analysis at 5 km and 20 km and compare the 116 COGs from the 10 km run. This tests whether the associations depend on the threshold.
- Run Moran's I on the model residuals, and fit SEVM if it is significant. This needs Spark access to regenerate the Spearman ρ values and residuals.
- Compare random folds with spatially blocked folds for the soil model. This would separate train/test shift from outliers or genuine unpredictability.

## [[concepts/species-level-conservation-of-metabolic-pathways-across-pangenomes|Species-level conservation of metabolic pathways across pangenomes]]

- Rerun the five-species conservation table using the PROTECT-matched clade for every species, to check whether clade choice shifts other species as it did for N. mucosa.
- Resolve the 16/16 versus 16/18 amino acid denominators for the 15-genome N. mucosa set by tracing which pathways were counted.
- Add genomes for G. sanguinis (7 genomes) and R. dentocariosa (29) as they become available, and test whether amino acid conservation of 7/18 and 14/18 holds.
- Test with strain-level growth data whether computational GapMind conservation predicts phenotype across strains within a species.
- Compare core-only and all-gene pathway completeness for the five commensals, to measure how much of their conservation depends on accessory genes.

## [[concepts/sphingolipid-and-shared-lpt-transport-in-lipid-a-deficient-bacteria|Sphingolipid and shared Lpt transport in lipid A-deficient bacteria]]

- Replicate the outer-membrane proteome to test whether lptC2 and CCNA_01217 protein rises despite lower transcript. This would close the single-replicate gap.
- Run the proposed targeted lipidomics with intact lipid A precursor quantification in 4599 to test the flux model's pool-size prediction.
- Test whether LptB ATPase availability limits sphingolipid transport, for example by varying LptB levels in the Δlpxc background. This would probe the proposed competition mechanism.
- Check whether other lipid A-deficient bacteria keep sphingolipid biosynthesis constitutive. This would test whether the Caulobacter result generalizes.

## [[concepts/statistical-power-and-database-coverage-gap-for-archaeal-trait-analyses|Statistical power and database coverage gap for archaeal trait analyses]]

- Rerun the archaeal PGLS once ≥100 archaeal genera have AMR data, after adding environmental MAGs, especially Thaumarchaeota, to [[entities/kbase-ke-pangenome]]. This would test whether the positive direction holds with less cultured-lineage bias.
- Compare the 95-genus GTDB-tree archaeal test with the 48-genus PGLS on a shared genus set. This would show whether the differences come from the data or the model.
- Report power and effective sample size for each archaeal analysis, so that non-significant results are labelled underpowered rather than negative.
- Quantify how much of MicrobeAtlas archaeal abundance falls in lineages absent from the 48 genera, to size the cultured-lineage bias.

## [[concepts/structure-fitness-integration-of-mutant-fitness-data-with-predicted-protein-structures|Structure–fitness integration of mutant fitness data with predicted protein structures]]

- Promote UC1 to its own project seeded with the 55,454-gene cohort. Test whether the essential and strong-defect classes differ from mild genes in structural features.
- Build the per-residue pLDDT and structural-feature collection, so the fitness classes can be compared on model confidence and disorder.
- Stratify the cohort by AlphaFold MSA depth, to check whether fitness-impact genes with shallow MSAs are the poorly annotated ones.
- Run structure prediction and Foldseek on dark genes that have strong phenotypes but no annotation, such as the T1 Void set. Test whether remote structural homologs give testable function hypotheses.
- The cohort has only 131 no-defect genes. A structural comparison against a true null set will need another control, such as matched mild-defect genes.

## [[concepts/study-and-batch-confounding-of-cross-collection-metadata-correlates|Study and batch confounding of cross-collection metadata correlates]]

- Run the planned single-study-artefact check on the Atacama and USA hotspots, using distinct sample_accession prefixes per hotspot. This would show whether geographic hotspots survive study control.
- Repeat the GroupKFold-by-study versus random-CV comparison on a many-study resource, so that the generalization test is no longer under-powered.
- Refit the ENIGMA contrasts with study-aware mixed models or study-respecting permutation, and compare them with the current per-sample rank ranking.
- Repeat the leave-study-out comparison of environment and study_id for the metal-gene CWM models, to separate geographic-block failure from study failure.

## [[concepts/substrate-dependent-complex-i-requirement-and-ndh-2-compensation|Substrate-dependent Complex I requirement: NADH flux versus yield and NDH-2 compensation]]

- Search the ADP1 genome for NDH-2 genes and compare deletion phenotypes on quinate versus glucose. This closes the gap of no NDH-2 growth data.
- Redo the cross-species test with KO-based NDH-2 calls (K03885). This removes text-matching false positives and adds organisms lacking NDH-2.
- Run the pangenome co-occurrence of NDH-2 (K03885) and Complex I (K00330-K00343) KOs across the 27K species, and within Acinetobacter alongside the pca pathway. This replaces the small FB sample (only 4 organisms lack NDH-2) and covers the analysis the plan left undone.
- Reanalyze the Stuani et al. (2014) proteomics for respiratory chain proteins.
- Measure NADH/NAD⁺ ratios per carbon source, and measure Complex I fitness on aromatics in a single organism.

## [[concepts/substrate-specificity-of-the-mannose-pts-manxyz-from-genome-wide-fitness|Substrate specificity of the mannose PTS ManXYZ from genome-wide fitness]]

- Compare fitness of the ManXYZ and FruA genes on mannose, glucosamine and fructose in other bacteria with ManXYZ homologs. Only *E. coli* K-12 has ManXYZ among the 48 Fitness Browser organisms, so this would test whether the specificity generalizes.
- Test the UniProt and GO:0005354 annotations against growth data in a larger set of PTS genes. This would show how often fructose labels on mannose-class PTS components are wrong.
- Check operon structure with transcript or genomic-context data. The cofitness values (r=0.705 to 0.851) are indirect evidence.
- Explain the weaker trehalose and sodium chlorite defects, for example with extra conditions or double mutants.

## [[concepts/substudy-nesting-and-feature-leakage-in-pooled-cohort-microbiome-comparisons|Substudy nesting and feature leakage in pooled-cohort microbiome comparisons]]

- Rebuild the ecotypes on a functional (pathway or KEGG) feature matrix to break the taxonomic-feature leakage. Then test whether the E1 and E3 conclusions hold.
- Count substudy × ecotype × diagnosis cells with ≥ 10 samples each before running the within-substudy stratified analysis as the primary one.
- Repeat the leave-one-feature-out refit for every cluster-defining taxon, not only *C. scindens*, to size leakage across the full candidate list.
- Extend the within-study design to the aquatic and plant-associated NMDC studies. This would test whether the vegetation and geography effect generalizes beyond soil.
- Use sampling-campaign identifiers, where they exist, to test whether the NMDC within-study effects survive control for sub-batches.
- Test whether the E3 result, supported by only HallAB_2017, replicates once another sub-study with enough E3 CD and nonIBD samples is available.

## [[concepts/support-gene-networks-around-catabolic-pathways|Support-gene networks around catabolic pathways]]

- Grow ADP1 on benzoate, catechol and vanillate, with iron limitation and respiratory inhibitors. This would sharpen the subsystem boundaries and test the NADH-flux hypothesis directly. [src: aromatic_catabolism_network]
- Test ACIAD3137 and ACIAD2176 by protein-protein interaction or Complex I co-purification. This would separate physical accessory factors from indirect regulatory connections. [src: aromatic_catabolism_network]
- Repeat the support-gene census in other aromatic degraders, such as [[entities/pseudomonas-putida]], to check whether the support-gene counts and the Complex I share generalise beyond one organism.
- Apply a stricter correlation threshold (|r| > 0.4) to the assignments, as the AMR networks require. [src: amr_cofitness_networks]
- Recompute the support-to-pathway ratio from the gene lists to settle which of the two stated ratios applies.

## [[concepts/systematic-blind-spots-of-flux-balance-models-for-condition-specific-requirements|Systematic blind spots of flux balance models for condition-specific requirements]]

- Rerun the ADP1 FBA with trace aromatics added to the medium. Check whether the aromatic degradation enrichment among discordant genes falls. This tests the environmental-assumption explanation.
- Add PQQ, iron and respiratory-capacity constraints to the model. Re-test condition-dependent essentiality for the quinate-specific genes.
- Build an NDH-2 deletion mutant. Test whether Complex I becomes essential on glucose.
- Map reactions for the 30 unmapped quinate-specific genes. Check how many can be represented at all.
- Test a formulation that represents all-or-none loss of a multi-subunit complex, such as a threshold or capacity constraint. Check whether it predicts Complex I essentiality on aromatics.

## [[concepts/taxonomic-and-single-laboratory-coverage-limits-of-exometabolomic-data|Taxonomic and single-laboratory coverage limits of exometabolomic data]]

- Re-run the WoM analyses on the GNPS2-hosted version or the NLDM 110-organism panel. This would test whether the 6-strain failure of multivariate GBDT is a sample-size effect.
- Compare WoM profiles across media, as the report proposes, using the organisms present in more than one medium. This would separate constitutive production from medium-dependent production.
- Repeat the 940-association analysis with the unidentified Unk_ metabolites excluded. This would show how much of the signal depends on named compounds.
- Add E. coli BW25113 exometabolomics beyond ZMMG. This would let the Keio fitness data be matched to metabolite profiles.

## [[concepts/taxonomic-distribution-and-relative-prevalence-of-xoxf-and-mxaf-methanol-dehydrogenases|Taxonomic Distribution and Relative Prevalence of xoxF and mxaF Methanol Dehydrogenases]]

- Rerun the comparison with a tree-based method, such as phylogenetic generalised least squares on the GTDB tree. This would test whether the GLMM's ~143 : 1 figure holds when phylogeny is modelled explicitly, since the report's correction used only taxonomic random effects. See [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].
- Check the xoxF-only phyla for mxaF with a sequence-based search. This would show whether the zero mxaF counts reflect real absence or annotation gaps.
- Look in Acidobacteriota and Gemmatimonadota for the other parts of the lanthanide cassette, to see whether xoxF calls there indicate lanthanide use.
- Resolve Methylomirabilota (3.3 : 1) and Verrucomicrobiota (3.8 : 1) with more genomes, since their ratios are far below the global value.

## [[concepts/taxonomic-distribution-of-aromatic-compound-catabolism|Taxonomic distribution of aromatic-compound catabolism]]

- Map lignin-enriched Pseudomonas, Acinetobacter and Comamonas to the pangenome for aromatic pathway presence, to test whether enrichment tracks genome content.
- Run PICRUSt2 or Tax4Fun on the 16S data to test enrichment of beta-ketoadipate and protocatechuate pathways.
- Recompute conservation fractions over all genomes of each genus, not only called genomes, to get absolute prevalence.
- Use shotgun metagenomics to check taxonomy-to-trait inferences.
- Extend GapMind-style analysis to KEGG aromatic modules (toluene, benzoate, naphthalene) in Pseudomonas.

## [[concepts/taxonomic-resolution-and-reference-database-limits-in-amplicon-profiling|Taxonomic resolution and reference database limits in amplicon profiling]]

- Re-run the lignin 16S and ITS data with DADA2 exact variants and compare genus assignment and diversity against the 97% OTUs. This would show how much closely related species were merged.
- Obtain UNITE and reassign the ITS OTUs. Compare the result with the NCBI RefSeq assignments, especially for environmental taxa.
- Use metagenomic data, if available in ENIGMA CORAL genome/assembly tables, to match Fitness Browser organisms at species or strain level. This addresses the 14 of 26 genera detected by 16S.
- Build a species/strain-level bridge for the contamination-gradient analysis and quantify the gain over genus and species-proxy modes.
- Run shotgun metagenomics at the same spatial resolution to capture the 56% of SSO reads without genus-level classification.

## [[concepts/taxonomic-synonymy-and-strain-name-collisions-in-cross-database-matching|Taxonomic synonymy and strain-name collisions in cross-database matching]]

- Implement the GCA-accession route that bacdive_phenotype_metal_tolerance left undone. Then compare its recovered links with the 38.4% species-name baseline, to see how much of the unmatched share is naming and how much is truly absent species.
- Check whether ref_taxonomy_crosswalk can fill the NaN taxids of legacy `Bacteroides_X` rows. Then rerun the CrohnsPhage pivot to confirm that the log₂FC ≈ 28 artifacts disappear.
- Apply the genus-consistency check retroactively to other ENIGMA-to-pangenome linkages, and count how many pass beyond the 20 verified.
- Test whether the 2,417-alias synonymy layer transfers to cohorts outside ibd_phage_targeting, and record which renames it misses.

## [[concepts/taxonomy-based-functional-inference-of-biogeochemical-processes-and-the-redox-ladder|Taxonomy-based functional inference of biogeochemical processes and the redox ladder]]

- Run shotgun metagenomics at the same spatial resolution on the SSO grid to test the taxonomy-to-trait inferences and cover reads lacking genus classification.
- Compare genus-level and class-level redox patterns formally to measure how the 21% coverage gap changes the hotspot calls.
- Measure nitrate, Fe and sulfate geochemistry at M5, U3, M6 and L9 to test the plume mixing-zone explanations.
- Where metagenomes exist in ENIGMA CORAL tables, use them instead of 16S to match FB organisms at species or strain level.
- Validate genus-level conservation of prophage content against genomes.

## [[concepts/temporal-stability-of-groundwater-communities|Temporal stability of groundwater communities]]

- Resample the same wells over months to years. This would show whether the 9-day stability, from only 5 wells and two dates, holds across seasons and plume movement.
- Collect repeated sediment cores from the same wells. This would give the within-well temporal replication that is currently missing.
- Sample sediment and groundwater in the same campaign. This would separate material type from the 18-month time offset.
- Pair each sampling date with fresh geochemistry. This would test whether snapshot chemistry explains composition or whether historical colonization matters.

## [[concepts/thermodynamic-constraint-formulation-in-flux-balance-models|Thermodynamic constraint formulation in flux balance models]]

- Run full MILP TMFA on the 10 diverse organisms. This would test whether the LP relaxation hides direction-locking effects.
- Replace the default 1 µM – 10 mM bounds with organism-specific metabolomics. This would show which reactions cross the feasibility boundary.
- Re-solve the TMFA models with a commercial solver. This would check whether degenerate optima change the result.
- Rerun the carbon-source panel under TMFA with more than 12 conditions. This would resolve why TMFA is reported to block alternative carbon sources despite preserved growth.

## [[concepts/training-set-size-and-the-shift-from-genome-scale-to-gene-specific-predictive-features|Training-set size and the shift from genome-scale to gene-specific predictive features]]

- Subsample the 46K-pair corpus to several sizes, such as 7 strains, hundreds of pairs and thousands of pairs. Track the share of SHAP carried by the 63-feature genome-scale axis at each size. This would locate the shift between the two points the report compared.
- Test cross-genus generalization by training on one genus (such as Pseudomonas) and predicting another (such as Pedobacter). This closes a gap the initial analysis states it did not address.
- Report per-condition prediction quality at n=46K. This would show whether condition-specific genes improve the conditions where the n=7 model failed.
- Rerun the n=46K analysis with group-summed SHAP. This would show which condition-specific KOs remain important once credit-splitting is removed.

## [[concepts/transcript-protein-discordance-and-single-replicate-proteomics-limits|Transcript-protein discordance and single-replicate proteomics limits]]

- Replicate the outer-membrane proteome, which the data provider has already planned for summer 2026. Test the per-protein direction of LptD, LptE, lptC2, Pal and CCNA_01217 with statistics.
- Run targeted Western blots against lptC2-tagged and Pal-tagged strains as an independent check on the proteomic claims.
- Report the lptC2 change against both the intermediate strain and wild type in the replicated data. This separates recovery from net induction.
- Aim for detection of the MsbA-like protein in all strains, so that a direction relative to wild type can be computed.

## [[concepts/transposon-insertion-fitness-versus-gene-deletion-lethality|Transposon insertion fitness versus gene deletion lethality]]

- Characterize the 211 KO-essential, TnSeq-dispensable genes for partial-function tolerance, which would test the partial-function explanation.
- Map insertion position within genes (N-terminal versus C-terminal) against phenotype, which would test the truncated-protein explanation.
- Run condition-matched TnSeq alongside KO, which would separate condition effects from method effects.
- Test the 227 FBA–TnSeq discordant genes for pathway or regulatory enrichment, to guide model refinement.
- Clarify whether the 7.9% (18/229) figure refers to the 0.05 cutoff or the optimal-F1 threshold, by recomputing recall at 0.025.
- Regress insertion density on gene length and GC content in ADP1 to see how much of the 293 TnSeq-essential, KO-dispensable calls are coverage artefacts rather than fitness cost.

## [[concepts/universal-positivity-and-chemistry-specific-magnitude-of-metal-cross-resistance|Universal positivity and chemistry-specific magnitude of metal cross-resistance]]

- Rerun the pair correlations with PGLS or independent contrasts, so the Mantel and leave-one-out conservation estimates account for shared ancestry.
- Add non-metal stress experiments as negative controls in the same organisms, to test whether the positive correlations exceed those between any two stresses.
- Normalize experiments by concentration relative to each organism's tolerance threshold, then check whether the Al and Mo independence and the Fe-Zn strength persist.
- Recompute the small-n pairs (Fe-Zn, n = 6; Cu-U, n = 5; Al-Fe, n = 5) once more organisms have data on them.
- Examine why only 2/28 organisms are individually predicted by the consensus, by finding the genes behind each organism's deviations.

## [[concepts/universal-versus-variable-gene-essentiality-across-bacteria|Universal versus variable gene essentiality across bacteria]]

- Re-run the universal and variable classification with essentiality calls from several media per organism, to see how many of the 859 families stay universal. This addresses the single-condition caveat.
- Test the paralog, alternative-pathway and accessory-compensation explanations. For the 4,799 variable families, compare essential and non-essential organisms for paralog count and pathway completeness.
- Check whether the 15 all-organism families depend on the 48-organism sample, by resampling subsets of organisms and recording how the universal count changes.
- Compare the 859 families with computational minimal sets, such as Gil's, to see which genes only the experimental criterion finds.
- Look for essential families without orthologs or annotation, to find universal essential genes of unknown function that condition-based screens may miss.

## [[concepts/unknown-function-genes-in-niche-differentiated-accessory-genomes|Unknown-function genes in niche-differentiated accessory genomes]]

- Run AlphaFold structure prediction or domain analysis on the COG S genes with the largest ecotype effects, to test for cryptic defense, transport or regulatory functions.
- Repeat the ecotype COG test on the unannotated 62% of clusters, for example with structure-based or eggNOG-mapper annotations. This would check whether the housekeeping bias hides adaptive genes.
- Test whether ecotype-enriched S genes sit near mobile elements, using the dark-gene context measures. This would test the horizontal-transfer explanation for the accessory gap.
- Test the plant-enriched S OGs experimentally, since their domains are known but their plant-interaction role is unclear.

## [[concepts/unmeasured-wet-lab-metadata-as-a-limit-on-contamination-correlates|Unmeasured wet-lab metadata as a limit on contamination correlates]]

- Acquire extraction-kit, host-depletion and size-fraction metadata, either as user-supplied per-study protocols or from a collection that records them. Then test the strongest literature levers that NMDC omits. This would shrink the unmeasured residual.
- Extract kit and protocol fields from the source publications for a small subset of NMDC studies. Check whether the contamination correlates change once kit is a covariate.
- Re-run the lignin-enrichment comparison on studies with known batch structure, to see whether batch effects can be bounded.
- Obtain sample-level habitat metadata for the MicrobeAtlas aquatic split, then recompute niche breadth by sub-category.

See also [[concepts/annotation-and-environmental-metadata-table-gaps-in-the-data-lakehouse]].

## [[concepts/unstudied-protein-families-and-the-literature-defined-dark-proteome|Unstudied protein families and the literature-defined dark proteome]]

- Repeat the family count at several identity thresholds to see how stable the 5,218 dark families are, which addresses the arbitrary 50% cutoff.
- Check a sample of dark families against full-text literature or other sources, to estimate how many are missed by text mining.
- Join the VIMSS links to Fitness Browser phenotypes to list fitness-important genes without literature.
- Apply AlphaFold structure prediction and domain annotation to the 5,218 dark families.
- Test whether the REBASE and biolip dominance of dark families reflects specialization or a database bias.

## [[concepts/untapped-cross-program-synergy-use-cases-for-environmental-and-clinical-microbiology|Untapped cross-program synergy use cases for environmental and clinical microbiology]]

- **Run UC1 as a standalone project.** Start from the 55,454-gene cohort and test structural signatures of high-fitness-impact genes in AlphaFold. This closes the gap of zero realized use of the kescience ↔ refdata bridge.
- **Probe UC2–UC5 on the live cluster.** Confirm value-space overlap and correct the join recipes before any execution.
- **Do UC3 first among the four.** Compare GTDB clades with KBase species pangenomes, and check clusters that split or merge.
- **Run UC2 with a cultivation-bias control.** Compare cultured and MAG-derived taxa along the Oak Ridge gradient, and test the prophage–metal link against the groundwater range result.
- **Run UC4 and UC5 on the NMDC multi-omics layer.** Both rely on that layer, so one probe of its metabolomics, proteomics and lipidomics tables could serve both. Validate taxonomy-based inference for prophage genes before relying on it. Treat clinical–environment contrasts as correlation only.
- **Add a fitness-cost check for clinical pathogens.** This addresses the environmental-isolate skew in the Fitness Browser.

## [[concepts/validity-of-curated-metal-gene-annotation|Validity of curated metal-gene annotation]]

- Run the proposed 100-cluster BLAST sample of AMRFinderPlus metal annotations, stratified by metal type, to measure the false positive rate that is currently unquantified.
- Re-run the metal analyses with and without the "other" category and report the effect on the 6-metal result.
- Add substrate-binding transporter evidence (for example curated ZnuA and MntH family models) to the structural audit, to close the gap for transporters without metal clans.
- Map the 22% Other/Unclassified AMR class to CARD ARO terms and check how many entries are reassigned.
- Complete the Fitness Browser specificphenotype comparison to validate condition specificity.

## [[concepts/warming-response-of-soil-microbial-community-composition|Warming response of soil microbial community composition]]

- Test the mineral horizon with more samples or a genus-level test, to see whether the absence of phylum-level change reflects low power or a true lack of response.
- Test the near-threshold phyla (Verrucomicrobia, Cyanobacteria, Proteobacteria) in a larger sample set.
- Resolve Actinobacteria to sub-clade level and compare it with the published isolate pangenome results, to test the sub-clade selection hypothesis.
- Fit a treatment-within-horizon PERMANOVA, to separate the treatment effect from the large horizon effect.

## [[concepts/within-species-metabolic-ecotypes-from-pathway-variation|Within-species metabolic ecotypes from pathway variation]]

- Test whether ecotype assignments survive controlling for intra-species ANI clusters. The 60.5% phylogeny-dominance result leaves this open.
- Repeat the clustering at several dendrogram cut heights and report how ecotype counts and the openness correlation change.
- Run the unexecuted AlphaEarth niche-breadth analysis on the 28% of genomes that have embeddings.
- Re-test the marine null with BacDive or GTDB environmental labels, depth or nutrient-zone variables, and gene-content clustering alongside GapMind pathways.
- Repeat the ecotype-openness correlation with genome counts downsampled to equal depth, to separate real diversity from sampling.
- Run the proposed ecotype search on within-species *Pseudomonas* pathway variation and test whether the clusters match niche.

## [[concepts/within-species-subclade-segregation-of-plant-association-and-host-specialization|Within-species subclade segregation of plant association and host specialization]]

- Rerun the subclade scan for the 47 uncovered species once tree data are populated, to close the coverage gap.
- Define subclades by accessory-gene presence/absence and compare them with core-phylogeny subclades.
- Compare gene-content trees with species trees to find incongruences driven by horizontal gene transfer.
- Add host annotation to more species so more than 9 can be tested for subclade × host segregation.

## [[concepts/within-species-variation-of-antimicrobial-resistance-gene-content|Within-species variation of antimicrobial resistance gene content]]

- Test the deflation hypothesis by recomputing the variability index with thresholds other than 5%, or on rarefied genome counts, to see whether the openness correlation survives.
- Re-run the prevalence classes after excluding singleton clusters supported by one annotation source, to measure how much annotation artifacts inflate the rare class.
- Compare variability indices within a phylum against genome sampling depth per species, to see whether Bacillota_A's higher median reflects biology or sampling.
- Check whether the 0.0% rare share of core genes holds in species with few genomes.

## [[concepts/within-study-environmental-drivers-of-eukaryotic-dna-in-soil-metagenomes|Within-study environmental drivers of eukaryotic DNA in soil metagenomes]]

- Extend the within-study design to the aquatic and plant-associated NMDC studies. This would test whether the vegetation/geography effect generalizes beyond soil.
- Check whether the algal-plastid versus root-fungal source split holds within batch-controlled cohorts.
- Split the NEON study by sampling campaign and re-test vegetation and site effects. This would address the sub-batch confounding.
- Relate site effects to geographic distance using environmental embeddings. This would show at what spatial scale the vegetation effect decays.

