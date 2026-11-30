---
type: "Concept"
description: "How much of commensal inhibition of Pseudomonas aeruginosa is explained by overlap in substrate use versus taxon-specific direct antagonism, including model overfitting caveats; stops at formulation selection."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Metabolic competition versus direct antagonism in pathogen inhibition

This page covers commensal inhibition of [[entities/pseudomonas-aeruginosa-pa14]]: how much comes from overlap in substrate use, and how much from taxon-specific direct antagonism. The evidence comes from one cohort of 142 cystic fibrosis (CF) airway isolates in [[summaries/cf_formulation_design__REPORT]]. Metabolic overlap is a real but partial predictor. Cross-validation shows its effect size is overstated. [src: cf_formulation_design] The page stops at formulation selection.

## Literature Context

The only candidate paper is an abstract-only study of an engineered bacterium that displaces pathogens in a tissue culture infection model [PMID 27001540](https://pubmed.ncbi.nlm.nih.gov/27001540/). The bacterium expresses a commensal multivalent adhesion molecule (MAM) on its surface. The authors compared it with a fully synthetic adhesion inhibitor. This let them separate the contribution of host-cell attachment competition from that of interspecific antagonism for a range of pathogens. They report that the engineered bacterium's ability to outcompete a pathogen does not always depend only on blocking host attachment. Depending on the pathogenic species, it may also involve interspecific antagonism. They name two forms of antagonism: competition for nutrients and a loss of fitness caused by antimicrobial factors the bacterium produces [PMID 27001540](https://pubmed.ncbi.nlm.nih.gov/27001540/). Only the abstract was available. It gives no effect sizes, and the work is a cell-culture model, not an airway or *Pseudomonas aeruginosa* system.

The corpus finding on [[entities/pseudomonas-aeruginosa-pa14]] is **consistent** with this general picture. In the 142-isolate cystic fibrosis cohort, metabolic overlap with PA14 predicts planktonic inhibition (r = 0.384, p = 2.3×10⁻⁶). Genus-level taxonomy raises R² from 0.274 to 0.360, and the report reads this as direct antagonism acting independently of metabolism. Both lines of work treat nutrient competition as one real contributor among several, with antagonism through antimicrobial factors as a second. The hub's suggestions of bacteriocins, secreted enzymes or contact-dependent killing match the paper's broader idea of antimicrobial-factor production, but the paper does not test them.

The corpus **extends** this picture in two ways. It quantifies the metabolic share in a community of commensal isolates against a single pathogen. It also gives a conservative out-of-sample estimate: five-fold cross-validation gives CV R² = 0.145 ± 0.142, against a training R² of 0.274. The candidate paper has no counterpart to either. The two systems differ in important ways. The candidate studies one engineered strain in host-cell infection, where attachment competition is central. The corpus uses a planktonic assay without host cells, so attachment competition is not in its model. Where the corpus attributes the remaining 64% of variance to biofilm dynamics, pH, iron, quorum sensing and stochastic variation, it is speculating. The candidate paper offers no evidence on those factors, so this part is not supported or contradicted by it. The paper also does not bear on the dual-mechanism formulation principle for the isolates *S. salivarius*, *G. sanguinis* and *N. mucosa*. That remains a corpus hypothesis awaiting the proposed comparative genomics.

## Metabolic competition is a real but partial predictor

The report's data support a model in which effective commensal formulations suppress *P. aeruginosa* through at least three simultaneous mechanisms. Across the 142-isolate cohort, metabolic overlap with PA14, weighted by PA14's substrate preferences, significantly predicts planktonic inhibition (r = 0.384, p = 2.3×10⁻⁶). [src: cf_formulation_design] The discoveries digest gives the same result for PA14's amino acid preferences (proline, histidine, ornithine, glutamate, aspartate), with R²=27.4%. [src: discoveries] A multivariate model of metabolic overlap, total growth on PA-preferred substrates, metabolic breadth and maximum growth explains R² = 0.274. The report claims this as the first quantification of metabolic competition's predictive power, and it describes resource competition as a real but partial mechanism. [src: cf_formulation_design]

The report treats its hypothesis H1 (metabolic competition) as supported but incomplete. About 73% of variance stays unexplained by metabolism alone. It attributes about 27% of variance to depletion of PA14's preferred amino acid substrates. [src: cf_formulation_design] An earlier report's citation of Palmer et al. (2007) gives an ecological reason for this focus: CF sputum carbon sources are dominated by amino acids, especially aromatic ones. [src: pseudomonas_carbon_ecology] See also [[concepts/community-level-niche-coverage-and-resource-depletion-for-competitive-exclusion]].

Competition for shared substrates also appears in other settings. An inflammatory bowel disease report reads negative coupling of *Bacteroides nordii* with *M. gnavus* and *F. plautii* as consistent with niche competition for similar polysaccharide substrates. The same report proposes a cross-feeding interpretation for a butyrate-producing commensal, in which the commensal's butyrate does not suppress the pathobiont. [src: ibd_phage_targeting] See [[concepts/pathobiont-co-occurrence-modules-versus-cross-feeding-with-commensals]].

## Direct antagonism adds an independent signal

Adding genus-level taxonomy raises R² to 0.360. Genus explains an additional 8.6% of variance. The report reads this as intrinsic species-level mechanisms, likely direct antagonism, acting independently of metabolism. Elsewhere the report states the taxonomy contribution as an additional 9% and suggests bacteriocins, secreted enzymes or contact-dependent killing. The remaining 64% is attributed, as a suggestion, to unmeasured factors: biofilm dynamics, pH effects, iron competition, quorum sensing interference and stochastic variation in the planktonic assay. [src: cf_formulation_design]

The report treats isolates whose inhibition substantially exceeds metabolic predictions as candidate direct antagonists. The top formulation species (*S. salivarius*, *N. mucosa*, *G. sanguinis*) all show strong positive residuals in the metabolic model. [src: cf_formulation_design] The top positive residuals are:

| Isolate | Residual |
|---|---|
| *S. salivarius* ASMA-737 | +74.1% [src: cf_formulation_design] |
| *G. sanguinis* ASMA-3044 | +62.2% [src: cf_formulation_design] |
| *N. mucosa* ASMA-3643 | +57.2% [src: cf_formulation_design] |

These species dominate the report's FDA-safe formulations. The report suggests they combine metabolic competition with direct antagonism. [src: cf_formulation_design] The digest states the same range, 57-74% more inhibition than metabolic overlap predicts. [src: discoveries, cf_formulation_design] The strongest inhibitors combine both mechanisms. The report calls this dual-mechanism design a principle not previously articulated for respiratory pathogens. To test it, the report proposes comparative genomics of ASMA-737, ASMA-3044 and ASMA-3643 against low-inhibition isolates of the same species. The search would cover bacteriocin gene clusters, type VI secretion system (T6SS) loci and secreted enzymes. [src: cf_formulation_design]

Species-level notes:
- [[entities/streptococcus-salivarius]] has the highest individual inhibition (98%) and a residual of +74%, and it is the formulation's direct antagonism backbone. [src: cf_formulation_design]
- *Gemella sanguinis* has 85% inhibition and a residual of +62%. [src: cf_formulation_design]
- [[entities/rothia-dentocariosa]] has 79% inhibition and a residual of +57%. [src: cf_formulation_design] The report cites Stubbendieck et al. (2023) for a peptidoglycan endopeptidase that inhibits *Moraxella catarrhalis*. It proposes, without testing, that its isolates likely use similar mechanisms. [src: cf_formulation_design] It also cites that work for colonization resistance in the nasal tract. [src: cf_formulation_design]
- *R. dentocariosa* and [[entities/neisseria-mucosa]] are both dual-mechanism inhibitors. [src: cf_formulation_design]

## Overfitting caveat

The metabolic effect is smaller out of sample. Five-fold cross-validation (CV) gives CV R² = 0.145 ± 0.142, against a training R² of 0.274. The report says this indicates overfitting to the cohort. It estimates the true out-of-sample predictive power is closer to 15% than 27%. The metabolic predictor stays significant, but the effect size should be read conservatively. [src: cf_formulation_design]

For the 29 isolates with all three assay types, adding kinetic features improves prediction to R² = 0.311. [src: cf_formulation_design]

## Link to formulation selection

The report adds *R. dentocariosa* for lung tropism and direct antagonism depth. The k=2 formulation reaches only 18% PA niche coverage but has 84% mean per-organism inhibition. The report offers the hypothesis that direct antagonism may matter more than niche coverage for clinical efficacy. It says a mouse model could test this. [src: cf_formulation_design] See [[concepts/multi-criterion-design-of-protective-microbiome-formulations]].

## Tensions

- Training R² of 0.274 against CV R² of 0.145 ± 0.142: the report states both the headline 27% and the closer-to-15% estimate. [src: cf_formulation_design]
- The additional taxonomy variance is stated as 8.6% in one place and as an additional 9% in another. [src: cf_formulation_design]

## Open Directions

- Cross-validate the taxonomy-augmented model (R² = 0.360). This would show whether the direct-antagonism share survives out of sample.
- Run the proposed comparative genomics of the top antagonist isolates against low-inhibition conspecifics. This would identify the antagonism mechanisms.
- Add biofilm, pH and iron assays to test the unmeasured 64%.
- Test in the mouse model whether direct antagonism outweighs niche coverage.
