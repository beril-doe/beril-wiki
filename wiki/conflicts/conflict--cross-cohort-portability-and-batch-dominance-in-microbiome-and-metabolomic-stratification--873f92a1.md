<!-- tension-hash: 873f92a1f3e7fdc9 -->
# Sign-Concordant Metabolite Themes versus Cohort-Separated Clustering Across HMP2 and Franzosa

The disagreement concerns whether metabolomic findings carry across cohorts. Individual metabolite themes replicated in sign across HMP2 and Franzosa [src: ibd_phage_targeting], yet clustering on the pooled panel separated by cohort with a LOSO ARI of 0.000. [src: discoveries, ibd_phage_targeting] If themes replicate but clusters do not, it is unclear whether metabolomic stratification can be trusted outside the cohort that produced it. The question sits within [[concepts/cross-cohort-portability-and-batch-dominance-in-microbiome-and-metabolomic-stratification]], where nearly all the evidence comes from one project, ibd_phage_targeting.

## Evidence Sides

**Side A: individual metabolite themes replicate across cohorts**

- Individual themes replicated in sign across HMP2 and Franzosa. [src: ibd_phage_targeting]
- The concept context says some single metabolite themes did replicate between two cohorts, at sign-concordance levels the report calls moderately above chance overall. [src: ibd_phage_targeting]
- This evidence concerns sign direction of single themes. The TENSION text gives no count or threshold for it.

**Side B: pooled-panel clustering separates by cohort**

- Clustering on the pooled panel separated by cohort, with LOSO ARI 0.000. [src: discoveries, ibd_phage_targeting]
- LOSO ARI is written here as the TENSION text gives it. The text does not expand the abbreviation.
- The concept context states that taxonomic ecotypes were portable across cohorts and metabolomic clusters were not. [src: discoveries]

## Possible Reconciliations

- **Hypothesis: different levels of analysis.** Sign agreement of single themes may survive while multivariate clustering is dominated by cohort-specific batch structure. The two measurements would then not conflict. This has not been tested.
- **Hypothesis: weak concordance is not enough to anchor clusters.** Sign concordance described as moderately above chance overall may be too weak to hold a clustering together across cohorts. [src: ibd_phage_targeting]
- **Hypothesis: structural confounding in the pooled design.** The pooled-cohort design may confound cohort with other structure, so the clustering result reflects design rather than biology.

## Resolving Work

- Data: the HMP2 and Franzosa metabolomic panels. Method: rerun the clustering after explicit cohort batch correction. Question: does the LOSO ARI of 0.000 move off zero once cohort is removed?
- Data: the per-theme sign results. Method: report each theme's concordance with a stated null and threshold. Question: how far above chance are the replicated themes, and which ones drive the agreement?
- Data: the same pooled panel. Method: cluster within each cohort separately and compare the cluster memberships. Question: do within-cohort clusters recover the replicated themes?
- Data: a third metabolomic cohort, if one becomes available. Method: repeat the sign-replication and the clustering test. Question: do both results hold in an independent cohort?
