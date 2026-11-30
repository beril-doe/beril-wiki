---
type: "Concept"
description: "Where flux balance models miss condition-specific gene requirements (aromatic catabolism medium assumptions, cofactor supply, iron, respiratory capacity, threshold effects) and which genes lack reaction mappings; stops at growth-defect quantification among dispensable genes."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/discoveries.md", "summaries/respiratory_chain_wiring__REPORT.md", "summaries/thermodynamic_impact__REPORT.md"]
---
# Systematic blind spots of flux balance models for condition-specific requirements

Flux balance analysis (FBA) models of Acinetobacter baylyi ADP1 miss condition-specific gene requirements in a few recurring ways. [src: adp1_triple_essentiality, aromatic_catabolism_network, respiratory_chain_wiring] The evidence comes from one organism, ADP1, across several project reports. It is strongest for aromatic catabolism, where an enrichment test (Fisher's exact test with BH-FDR correction) found aromatic degradation strongly enriched among discordant genes. [src: adp1_triple_essentiality] For respiratory capacity and cofactor supply, the reports give mechanistic explanations and count genes without reaction mappings. [src: aromatic_catabolism_network, respiratory_chain_wiring] See [[entities/flux-balance-analysis]] and [[entities/acinetobacter-baylyi-adp1]].

## Literature Context

The four candidate papers are genome-scale metabolic model studies in other organisms. Each of them tests or discusses gene essentiality predictions. They do not address Acinetobacter baylyi ADP1, and none of them studies aromatic catabolism, Complex I or NDH-2. They give context for the general limits of model-based essentiality prediction. They cannot confirm the ADP1-specific blind spots directly.

The Yeast 6 consensus network reports improved sensitivity, specificity and predictive values for gene essentiality under glucose-limited aerobic conditions when it is analyzed with FBA, compared with Yeast 5. It also reports improved prediction of auxotrophy. The same update expanded biochemical coverage and corrected earlier inaccuracies [PMID 23935056](https://pubmed.ncbi.nlm.nih.gov/23935056/). The abstract does not attribute the gain to any single change. It is consistent with the hub's view that missing reaction content limits prediction, but it does not isolate that cause. In P. putida KT2440, auxotrophy was correctly predicted in 75% of cases. That study concluded that network structure is the main determinant of prediction accuracy and that biomass composition has negligible influence [PMID 18974823](https://pubmed.ncbi.nlm.nih.gov/18974823/). It also used the reconstruction to identify knowledge gaps. This agrees with the hub's claim that the ADP1 gaps lie in the network, such as the 30 of 51 quinate-specific genes without reaction mappings. The ADP1 aromatic-degradation gap is attributed instead to medium assumptions, so the P. putida result is only partly parallel.

Two other papers show that environment-specific context is a recognized difficulty. For Mycobacterium tuberculosis, limited knowledge of the in-host environment complicates modeling. A condition-specific biomass reaction derived from transcript data predicted nutrient uptake accurately. The authors say that gene essentiality "can also be predicted but accurate predictions remain difficult to obtain" [PMID 30123778](https://pubmed.ncbi.nlm.nih.gov/30123778/). For Clostridium difficile, the authors note that a standard model cannot account for metabolic changes across environments. They integrated transcriptomic and codon-usage data and reported 92.3% accuracy against experimental essentiality data for R20291 homologs [PMID 28209199](https://pubmed.ncbi.nlm.nih.gov/28209199/). These results support the general point that fixed model assumptions limit condition-specific prediction. The hub's suggestion to update ADP1 media assumptions from measured composition follows the same logic, though that ADP1 test has not been done.

The corpus's more specific claims go beyond these papers. These are the under-prediction of aromatic degradation genes (9 of 11 discordant, OR=9.7, q=0.012), the missing Complex I threshold effect, and the NDH-2 routing under growth-rate optimization. None of the candidates reports such results, so they are novel relative to this set. They also rest on one organism and, for the respiratory points, mostly on explanatory reasoning. The candidate papers neither contradict nor test them.

## Aromatic catabolism and medium assumptions

Aromatic degradation genes are the largest identified source of FBA discordance in ADP1. The report found enrichment among the 157 discordant genes with Fisher's exact test and BH-FDR (Benjamini-Hochberg false discovery rate) correction, using RAST annotations. Aromatic degradation was strongly enriched (OR = 9.70, q = 0.012), and 9 of 11 aromatic degradation genes were discordant. Directional analysis gave OR = 12.0, q = 0.004 for FBA under-prediction. Almost all discordant genes were blocked in FBA, with zero flux, yet their deletion impaired growth. The discordant set includes the beta-ketoadipate pathway enzymes 4-carboxymuconolactone decarboxylase and beta-ketoadipate enol-lactone hydrolase. See [[entities/ketoadipate-pathway]]. The refined study confirmed the under-prediction. [src: adp1_triple_essentiality]

The report attributes the gap to environmental assumptions, not network topology. The model assumes minimal media without aromatic compounds, so flux is blocked. The report suggests two explanations for the observed defects. Experimental media may contain trace aromatics from yeast extract or agar impurities, or the genes may have moonlighting functions. [src: adp1_triple_essentiality] The report presents these as possible explanations.

Lipid metabolism contrasts with aromatic catabolism. It was depleted among discordant genes (OR = 0.34, q = 0.042), with only 7 of 46 lipid genes discordant. The report suggests the model handles lipid pathways better than aromatic catabolism. [src: adp1_triple_essentiality]

A separate report on ADP1 states that the discordant 26% of genes with both FBA and experimental essentiality data are candidates for model refinement. It adds that they may reflect regulatory effects FBA does not capture. [src: acinetobacter_adp1_explorer]

## Cofactor supply, iron and genes without reaction mappings

Many condition-specific genes are invisible to the model because they have no reaction mappings. Of ADP1's 51 quinate-specific genes, 30 (59%) have none. [src: aromatic_catabolism_network, discoveries] These include PQQ (pyrroloquinoline quinone) biosynthesis, iron acquisition, transcriptional regulators and respiratory-chain components. [src: discoveries] PQQ biosynthesis, iron acquisition, transcriptional regulation and newly identified Complex I accessory factors lie outside the model's scope. The report treats this as a specific class of model incompleteness: cofactor supply chains, iron homeostasis and respiratory-chain capacity constraints. [src: aromatic_catabolism_network] See [[concepts/support-gene-networks-around-catabolic-pathways]]. ACIAD3137 and ACIAD2176 also lack reaction mappings and assigned metabolic functions. [src: discoveries] See [[entities/aciad3137-and-aciad2176]].

## Respiratory capacity and threshold effects

The model sees the increased demand on Complex I but not the bottleneck. On aromatic substrates it predicts 1.76× higher Complex I flux (0.55 vs 0.31) but 0% essentiality. [src: aromatic_catabolism_network, discoveries] The Complex I support requirement was not predicted by the model. [src: aromatic_catabolism_network] See [[entities/respiratory-complex-i-nadh-ubiquinone-oxidoreductase]].

The report gives two reasons. First, FBA optimizes growth rate and can redistribute flux through alternative pathways. [src: aromatic_catabolism_network] Second, losing any one subunit eliminates the whole complex. FBA's linear programming does not capture this threshold effect. [src: aromatic_catabolism_network, discoveries] The biochemical rationale is that full TCA (tricarboxylic acid) cycle oxidation of beta-ketoadipate-derived succinyl-CoA and acetyl-CoA makes NADH (reduced nicotinamide adenine dinucleotide) at many steps, which needs Complex I under high flux. [src: aromatic_catabolism_network]

NDH-2 shows the same pattern. FBA predicts zero flux through NDH-2 on all standard carbon sources and routes all NADH through Complex I. The report explains that growth-rate optimization favors Complex I for its higher ATP (adenosine triphosphate) yield per NADH, and the same prediction holds for ACIAD3522. The report concludes that FBA fails on condition-specific respiratory requirements because it assumes the optimal pathway is always used and misses capacity constraints. On lactate, Complex I is only mildly important (0.77), which the report suggests means NDH-2 partially compensates. [src: respiratory_chain_wiring] See [[concepts/substrate-dependent-complex-i-requirement-and-ndh-2-compensation]] and [[entities/alternative-nadh-dehydrogenase-ndh-2]].

## Other limits

These limits apply to the claims above.
- NDH-2 is TnSeq-dispensable but absent from the deletion collection, so it has no growth data. The central prediction that NDH-2 compensates on glucose cannot be tested directly with this dataset. [src: respiratory_chain_wiring]
- In a separate report, FBA gene-knockout validation was inconclusive. The models need gapfilled reactions to grow on carbon source minimal media, which makes single-gene knockout analysis circular. [src: annotation_gap_discovery]
- A thermodynamic analysis found six essential reactions whose standard-condition dG opposes the required in-vivo flux direction. An example is phosphotransacetylase, with dG° = +5.9 kJ/mol. [src: thermodynamic_impact] The report interprets dG differences as changing which alternate optimal solution is selected, not which reactions can carry flux. [src: thermodynamic_impact] See [[concepts/thermodynamic-constraint-formulation-in-flux-balance-models]].

## Remedies the reports propose

The ADP1 report recommends adding trace aromatic compounds to the minimal-media definition. It proposes testing whether aromatic degradation discordance, including the beta-ketoadipate pathway, then resolves. It also proposes updating the assumptions from measured media composition. [src: adp1_triple_essentiality] A second report proposes adding PQQ biosynthesis, iron homeostasis and respiratory-chain capacity constraints to the ADP1 model. It suggests this could improve prediction of condition-dependent essentiality. [src: aromatic_catabolism_network] The same report calls an NDH-2 knockout the definitive test of whether NDH-2 deletion makes Complex I essential on glucose. [src: respiratory_chain_wiring]

## Open Directions

- Rerun the ADP1 FBA with trace aromatics added to the medium. Check whether the aromatic degradation enrichment among discordant genes falls. This tests the environmental-assumption explanation.
- Add PQQ, iron and respiratory-capacity constraints to the model. Re-test condition-dependent essentiality for the quinate-specific genes.
- Build an NDH-2 deletion mutant. Test whether Complex I becomes essential on glucose.
- Map reactions for the 30 unmapped quinate-specific genes. Check how many can be represented at all.
- Test a formulation that represents all-or-none loss of a multi-subunit complex, such as a threshold or capacity constraint. Check whether it predicts Complex I essentiality on aromatics.
