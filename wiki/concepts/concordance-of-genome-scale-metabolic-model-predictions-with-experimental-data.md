---
type: "Concept"
description: "How well flux balance analysis and draft automated model predictions agree with experimental gene essentiality (TnSeq or knockout lethality) and carbon-source growth, and how gapfilling and media assumptions limit that agreement; stops at growth-rate prediction within dispensable genes."
sources: ["summaries/acinetobacter_adp1_explorer__REPORT.md", "summaries/adp1_triple_essentiality__REPORT.md", "summaries/annotation_gap_discovery__REPORT.md", "summaries/aromatic_catabolism_network__REPORT.md", "summaries/essential_genome__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/respiratory_chain_wiring__REPORT.md", "summaries/thermodynamic_impact__REPORT.md"]
---
# Concordance of genome-scale metabolic model predictions with experimental data

This page covers how well flux balance analysis (FBA) and draft automated models agree with experimental gene essentiality (TnSeq or knockout lethality) and carbon-source growth. It also covers how gapfilling and media assumptions limit that agreement. FBA agrees moderately with knockout essentiality in Acinetobacter baylyi ADP1 (κ≈0.49). [src: adp1_triple_essentiality] Draft-model growth predictions are permissive and depend heavily on gapfilling. [src: annotation_gap_discovery, acinetobacter_adp1_explorer] Further reports show that FBA misses a Complex I bottleneck, which the report ties to a multi-subunit threshold effect, and that genes with no reaction mapping are invisible to the model. [src: aromatic_catabolism_network] The evidence is mostly from one organism, plus one multi-organism carbon-source test. See also [[entities/flux-balance-analysis]].

## Literature Context

The candidate papers speak to the modeling framework behind this page more than to the ADP1 concordance figures. They are abstracts only, and none of them tests essentiality or carbon-source growth in Acinetobacter. One paper reports that the biomass objective function (BOF) strongly shapes growth phenotype predictions from genome-scale metabolic models. It presents BOFdat, which builds a BOF from experimental data, and applies it to the E. coli model iML1515. The BOFdat BOF gave the most concordant biomass composition, growth rate and gene essentiality prediction accuracy compared with other methods [PMID 31009451](https://pubmed.ncbi.nlm.nih.gov/31009451/). This suggests that part of any model-versus-experiment disagreement comes from objective-function and media assumptions as well as from missing reactions. The hub does not test that possibility.

A second line of work shows that constraint-based predictions can match measured phenotypes in a well-studied organism. A phenotypic phase plane for the Saccharomyces cerevisiae network gave growth and secretion predictions that were concordant with in vivo data for three growth conditions: aerobic glucose-limited, oxidative-fermentative and microaerobic [PMID 15355549](https://pubmed.ncbi.nlm.nih.gov/15355549/). That is concordance for growth and secretion rates under defined conditions. It does not address essentiality calls.

Two further papers address what plain FBA lacks. IGM is a mixed-integer linear programming framework that integrates gene expression across multiple conditions. Its abstract describes conventional FBA as often giving ambiguous results because condition-specific data are not used consistently. In E. coli models, IGM improved correlation with experimentally measured fluxes and reduced flux ambiguity [PMID 41662246](https://pubmed.ncbi.nlm.nih.gov/41662246/). A Sirtuin1 regulatory-metabolic extension of Recon3D reports that genome-scale models typically lack explicit transcriptional regulation. In Caco-2 cells, predicted and measured intracellular metabolite trends were concordant for 10 of 12 metabolites (83%) [PMID 42570864](https://pubmed.ncbi.nlm.nih.gov/42570864/). This is an in vitro, human-cell result and not a microbial one.

The corpus findings sit mostly alongside this literature and do not conflict with it. The ADP1 reports find moderate FBA agreement with knockout lethality (kappa about 0.49, F1 about 0.62-0.67). They also find 73.8% concordance with TnSeq. These are different metrics on different gene sets. These results are broadly consistent with the view that models need better constraints than growth-optimal FBA provides. The hub raises regulation only as one possible reason for the discordant 26% of genes, along with model refinement, and the candidates do not settle which applies. The Complex I result is a separate, better-supported point. The reports say FBA's linear programming framework misses the threshold effect of losing a Complex I subunit, and that growth optimization redistributes flux. The candidates do not test that mechanism, so it is not supported or contradicted by them.

The corpus extends the literature in two ways. It quantifies how heavily draft-model growth predictions depend on gapfilling, with 87% needing at least one gapfilled reaction. It also reports that FBA does not predict growth defects among TnSeq-dispensable genes (p=0.63). The candidates have no counterpart to either result. The work on biomass objectives and expression integration suggests two untested routes for ADP1: refining the BOF, and adding expression constraints.

## Gene essentiality in ADP1

FBA shows moderate concordance with experimental knockout essentiality in ADP1 (κ≈0.49, F1≈0.62-0.67). The refined study reached this result. The report says FBA separates lethal from non-lethal knockouts with ~65% accuracy. The concordance applies at the essential/dispensable boundary. The report describes FBA as a threshold classifier. It predicts whether a knockout reduces growth to zero, not how much growth falls. [src: adp1_triple_essentiality]

Rich media (N = 724 genes): recall was 60.8%, described as catching 61% of truly essential genes. Precision was 64.0%. F1 was 0.624. Kappa was 0.486, moderate agreement. Minimal media (N = 833 genes): recall was 65.6%, precision 69.2%, F1 0.673 and better than rich media, and kappa 0.493, moderate agreement. [src: adp1_triple_essentiality] The confusion counts are below.

| Medium | Genes | TP | FP | FN | TN | Recall | Precision | Specificity | F1 | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| Rich | 724 | 164 | 92 | 106 | 362 | 60.8% | 64.0% | 79.7% | 0.624 | 0.486 [src: adp1_triple_essentiality] |
| Minimal | 833 | 229 | 102 | 120 | 382 | 65.6% | 69.2% | 78.9% | 0.673 | 0.493 [src: adp1_triple_essentiality] |

FBA performs better in minimal media (F1=0.67) than in rich media (F1=0.62). The report attributes this tentatively to tighter metabolic constraints and FBA assumptions that better match reality. [src: adp1_triple_essentiality]

A separate analysis of the ADP1 database covers 866 genes that have both FBA flux predictions and TnSeq (transposon sequencing) essentiality calls. Of these, 639 (73.8%) are concordant. [src: acinetobacter_adp1_explorer] The ADP1 triple-essentiality report cites Durot et al. (2008) for an original report of ~75% FBA-TnSeq concordance. [src: adp1_triple_essentiality]

The discordant 26% are candidates for model refinement, or they may reflect regulatory effects that FBA does not capture. In this analysis, 227 genes have discordant FBA and TnSeq calls. The report also found that 20% of genes (177/866) change FBA flux class between rich and minimal media. [src: acinetobacter_adp1_explorer]

Among TnSeq-dispensable genes, FBA does not predict growth defects (p=0.63). [src: adp1_triple_essentiality] That question is covered in [[concepts/metabolic-model-prediction-of-growth-defects-among-dispensable-genes]].

## Blind spots on aromatic substrates and respiration

FBA sees increased demand but not the resulting bottleneck. The ADP1 model predicts 1.76× higher Complex I flux on aromatic substrates (0.55 vs 0.31). It still predicts 0% Complex I essentiality. The report attributes this to growth-rate optimization, which can redistribute flux through alternative pathways. It adds that Complex I is a single multi-subunit complex, so loss of any subunit eliminates function entirely. This threshold effect is not captured by FBA's linear programming framework. [src: aromatic_catabolism_network]

Mapping gaps add a second limit. In ADP1, 30/51 quinate-specific genes have no FBA reaction mappings. Cofactor supply chains (PQQ, iron) and regulatory genes are therefore invisible to the model. [src: aromatic_catabolism_network]

The same optimization logic shapes respiration. The model predicts zero flux through both NDH-2 and ACIAD3522 on all standard media. Growth-rate optimization favors Complex I, which generates more ATP per NADH. The report calls this the fundamental reason FBA fails to predict condition-specific respiratory requirements. FBA assumes the optimal pathway is always used and misses capacity constraints that force suboptimal pathways at high flux. [src: respiratory_chain_wiring] See also [[concepts/systematic-blind-spots-of-flux-balance-models-for-condition-specific-requirements]].

## Coverage and method caveats

FBA flux data are the sparsest modality in the ADP1 database. They cover 15% of genes and limit the concordance analysis to 866 genes. The database supplies FBA predictions with gapfilling metadata for concordance analysis. [src: acinetobacter_adp1_explorer] The report says FBA predictions need experimental validation. It recommends FBA as a first-pass screen, with an expected ~60-70% accuracy (κ≈0.49). [src: adp1_triple_essentiality]

The experimental side has limits too. RB-TnSeq (random barcode transposon sequencing) essentiality is defined under library construction conditions, typically rich media. Genes essential only under stress would be missed. [src: essential_genome]

The report states that no single method is ground truth and that integrating complementary methods gives the most complete picture. It calls knockout experiments the best proxy for lethality, while fitness, expression and growth rates reveal additional biology. It describes proteomics (AUC=0.74) as comparable to fitness (AUC=0.70-0.73) and better than FBA. AUC is area under curve. It also treats proteomics (essentiality AUC=0.74) and FBA (metabolic requirement F1=0.67) as complementary. [src: adp1_triple_essentiality]

## Carbon-source growth and draft models

Draft models are permissive. Baseline FBA across 574 organism-carbon source combinations had 42.5% overall accuracy. Recall was 86.5% (244 of 282 growth-positive conditions correctly predicted). Precision was only 42.5% (244 of 574 growth predictions correct), with 330 false positives attributed to overly permissive draft models. The report says drafts built from automated RAST annotations contain systematic errors, and that false positives dominate the 42.5% accuracy. [src: annotation_gap_discovery]

A separate check of a different kind found perfect agreement between GapMind predictions and experimental measurements for FW300-N2E3. The report reads this as validating GapMind's accuracy for that organism. [src: fw300_metabolic_consistency]

Conditional gapfilling on 38 false-negative cases (observed growth, predicted no growth) added 219 reactions (201 enzymatic, 14 transport, 12 exchange), averaging 5.8 reactions per case. Validation inserted 23 gene-protein-reaction rules into SBML models for high/medium-confidence NB03 candidates. [src: annotation_gap_discovery] See [[concepts/multi-evidence-triangulation-of-metabolic-annotation-gaps]].

The report names gapseq as its closest methodological comparator. gapseq uses curated pathway databases and informed gap-filling to build metabolic models. It focuses on model reconstruction rather than post-hoc resolution of annotation gaps, and it does not integrate transposon fitness data. The report proposes that gapseq instead of RAST/ModelSEED could reduce false-positive FBA predictions and give a more targeted set of gapfill cases. It calls its triangulation pipeline complementary: gapseq could improve the initial model, and triangulation would resolve the remaining gaps. [src: annotation_gap_discovery] This is a proposal, not a tested result.

## Gapfilling dependence

Prediction accuracy depends heavily on gapfilling. Of 121,519 growth phenotype predictions across 14 Acinetobacter genomes, 105,376 (87%) require at least one gapfilled reaction. The report states this couples prediction accuracy tightly to gapfilling quality. False negatives have higher mean gap counts than correct predictions. Gapfilling accounts for 7.7% of reactions on average, and 243 missing functions are cataloged. The report says these represent genuine gaps in genomic evidence that affect prediction reliability. It proposes assessing gapfill confidence with pangenome conservation data to improve reliability. [src: acinetobacter_adp1_explorer]

Gapfilling has further limits:
- Multiple valid gapfill solutions may exist per false-negative case. The default ModelSEED gapfilling minimizes added reactions but does not guarantee biological optimality. [src: annotation_gap_discovery]
- The report manually mapped 109 Fitness Browser carbon sources to compound IDs (identifiers). Mapping errors would produce spurious false negatives. [src: annotation_gap_discovery]
- Gene knockout simulation showed zero wildtype growth on minimal carbon-source media. The report calls this an expected limitation, because the models need the gapfilled reactions themselves to grow on those carbon sources. [src: annotation_gap_discovery]
- The annotation-gap report calls its FBA knockout validation inconclusive. The gapfilled reactions are required to enable growth, which makes single-gene knockout analysis circular here. [src: annotation_gap_discovery]
- All models were gapfilled on complete media. This may mask thermodynamic infeasibilities that would emerge under minimal media. [src: thermodynamic_impact]
- In the thermodynamic report's phenotype predictions (NB08), TMFA (thermodynamics-based metabolic flux analysis) blocks growth on all alternative carbon sources. [src: thermodynamic_impact] See [[concepts/thermodynamic-constraint-formulation-in-flux-balance-models]].

## Open Directions

- Test whether the 227 FBA-TnSeq discordant ADP1 genes are enriched for specific pathways or regulatory functions, to guide model refinement.
- Assess gapfill confidence using pangenome conservation data, and test whether it improves prediction reliability. The 87% gapfilling dependence is the gap this addresses.
- Rebuild initial models with gapseq instead of RAST/ModelSEED and test whether false-positive growth predictions fall. Then apply triangulation to the remaining gaps.
- Re-run the carbon-source concordance with a validated condition-to-compound mapping, to bound spurious false negatives.
- Add complex-level threshold constraints for multi-subunit enzymes such as Complex I, and map the 30 unmapped quinate-specific ADP1 genes. Then test whether essentiality predictions on aromatic substrates improve.
- Gapfill on minimal rather than complete media and re-run TMFA, to test whether the blocked alternative-carbon growth reflects real thermodynamic limits or a gapfilling artifact.
