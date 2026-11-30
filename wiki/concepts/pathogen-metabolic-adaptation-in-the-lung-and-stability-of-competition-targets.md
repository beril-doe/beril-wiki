---
type: "Concept"
description: "Whether Pseudomonas aeruginosa amino acid catabolism is conserved across lung, CF and virulence variants, and how in vivo expression changes; stops at assay design."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/pitfalls.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Pathogen metabolic adaptation in the lung and stability of competition targets

This page covers whether *Pseudomonas aeruginosa* amino acid catabolism is conserved across lung, cystic fibrosis (CF) and virulence variants, and how in vivo expression changes. Amino acid pathways are 97.4% conserved across 1,796 lung genomes, with no amino acid differences between CF and non-CF isolates. [src: cf_formulation_design] The evidence is genome annotation (GapMind pathway scores), patient metatranscriptomics and a PA14 assay. The inhibition measurements have not been validated against ExoS+/PAO1-type strains, and the report says direct validation is needed. [src: cf_formulation_design, pitfalls] See [[entities/pseudomonas-aeruginosa]] and [[entities/cystic-fibrosis-sputum]].

## Literature Context

The candidate papers describe a CF-lung metabolism that is more variable than a pangenome view would suggest. A metabolic footprinting study of 179 strains from 18 patients, collected over 4 to 24 years, found clear adaptation: acetate production fell with length of infection, and amino acid uptake tended to become more efficient in line with each amino acid's biosynthetic cost. Utilisation of the non-mammalian metabolite trehalose declined [PMID 22882524](https://pubmed.ncbi.nlm.nih.gov/22882524/). The same study found that the patient was a greater source of variance than length of infection for all metabolites observed. That points to lineage-specific, not uniform, adaptation [PMID 22882524](https://pubmed.ncbi.nlm.nih.gov/22882524/). Proteomic work points the same way. A CF-adapted strain C showed down-regulated proteins in amino acid, fatty acid and energy metabolism relative to the burn-wound isolate PAO [PMID 16097035](https://pubmed.ncbi.nlm.nih.gov/16097035/). CF isolates shared a signature of 703 proteins absent from PAO1, with a narrower range of transporters and broader biosynthetic pathways. The authors warn that extrapolating from genome comparisons to model strains such as PAO1 "may be fraught with peril" [PMID 26431321](https://pubmed.ncbi.nlm.nih.gov/26431321/). A review of Pseudomonas sugar regulation adds that these bacteria have robust amino acid and organic acid metabolism but metabolize very few sugars [PMID 29607620](https://pubmed.ncbi.nlm.nih.gov/29607620/).

Other papers bear on amino acid targets directly. Emergence of auxotrophy in CF-adapted P. aeruginosa is frequently tied to a few specific amino acids. The authors attribute this to host symbiosis and coevolution, not nutrient availability [PMID 24766052](https://pubmed.ncbi.nlm.nih.gov/24766052/). D-amino acid dehydrogenase (dadA) is highly expressed in the CF lung and is needed for optimal virulence factor production [PMID 24011342](https://pubmed.ncbi.nlm.nih.gov/24011342/). Cysteamine blocks glycine utilisation [PMID 34631600](https://pubmed.ncbi.nlm.nih.gov/34631600/). In a mouse pneumonia model, itaconate reshapes TCA-cycle metabolism, and clinical isolates acquire compensatory mucA mutations [PMID 40253414](https://pubmed.ncbi.nlm.nih.gov/40253414/). In S. aureus experimentally evolved with PAO1, mutations in the aspartate/glutamate transporter gltT arose under competition, which shows that competitors can select for altered amino acid uptake [PMID 37546966](https://pubmed.ncbi.nlm.nih.gov/37546966/).

The corpus's genome-level finding is that amino acid pathways are 97.4% conserved across 1,796 lung genomes, with no CF versus non-CF amino acid differences. This is consistent with the literature on retained amino acid use and lost carbohydrate catabolism [PMID 29607620](https://pubmed.ncbi.nlm.nih.gov/29607620/). It is also compatible with improved amino acid uptake in the footprinting data [PMID 22882524](https://pubmed.ncbi.nlm.nih.gov/22882524/). However, the corpus's inference that competition targets are evolutionarily stable is in partial tension with the literature. Pathway presence does not predict expression or phenotype. The proteomic comparison reports differences that cannot be detected at the genome level alone [PMID 26431321](https://pubmed.ncbi.nlm.nih.gov/26431321/), and strain C showed down-regulated amino acid metabolism proteins [PMID 16097035](https://pubmed.ncbi.nlm.nih.gov/16097035/). The large between-patient variance [PMID 22882524](https://pubmed.ncbi.nlm.nih.gov/22882524/) and the amino acid auxotrophies [PMID 24766052](https://pubmed.ncbi.nlm.nih.gov/24766052/) also weaken any claim of uniform dependence. The corpus's own caveat that inhibition is unvalidated against ExoS+/PAO1-type strains fits these cautions. Its metatranscriptomic finding of downregulation during exacerbation is a different data type from the candidate papers, so I treat it as novel here. The competitor-driven selection on amino acid transporters [PMID 37546966](https://pubmed.ncbi.nlm.nih.gov/37546966/) supports the hypothesis that competitive exclusion targets may not stay stable. That hypothesis is untested for P. aeruginosa itself.

## Genome-level conservation of amino acid catabolism

Amino acid catabolism is retained across lung isolates, while the sorbitol, mannitol and gluconate utilization pathways are lost. [src: cf_formulation_design]

- The pangenome analysis included 6,760 *P. aeruginosa* genomes, 5,199 with metadata, of which 1,796 were from lung/respiratory or CF sources. [src: cf_formulation_design]
- Across the 1,796 lung genomes, amino acid catabolic pathways were 97.4% conserved (mean completeness). [src: cf_formulation_design]
- Proline, PA14's top substrate, was complete in 97% of lung isolates. [src: cf_formulation_design]
- Seven GapMind pathways differed significantly (false discovery rate, FDR, < 0.05) between lung and non-lung isolates. All were carbon source pathways that lung isolates lose: sorbitol (−0.165), mannitol (−0.204) and gluconate (−0.185). [src: cf_formulation_design]
- The main variation among lung genomes (principal component 1, PC1 = 79%) lay in sorbitol, mannitol and gluconate pathways, which the formulation does not target. [src: cf_formulation_design]
- The report reads this as metabolic streamlining under relaxed selection in amino acid-rich sputum, and calls amino acid dependence an evolutionary adaptation. [src: cf_formulation_design]
- It therefore treats competitive exclusion targets as evolutionarily stable. [src: cf_formulation_design]

The [[summaries/pseudomonas_carbon_ecology__REPORT|pseudomonas_carbon_ecology]] report **supports** this. Amino acid catabolism (arginine, histidine, serine, glutamate) stays near-universal (>99%) in both Pseudomonas subgenera. The pseudomonas_carbon_ecology report gives >99.5% completeness for these pathways in *P. aeruginosa*. [src: pseudomonas_carbon_ecology]

That report suggests that much of the apparent loss is ancestral lineage streamlining, not acquired during infection. The pathways were already absent at species level across thousands of isolates. [src: pseudomonas_carbon_ecology] This **refines** the lung-versus-non-lung comparison, because the loss may predate lung colonisation. See [[concepts/host-adaptation-pathway-loss-in-pseudomonas-carbon-catabolism]].

The report cites La Rosa et al. (2018) for convergent loss of carbon catabolism with retained amino acid use in CF lungs. It also cites Palmer et al. (2007) and Flynn et al. (2016) for the amino acid basis of CF nutrition. [src: pseudomonas_carbon_ecology]

## Variants: CF, subpopulations and virulence genotype

Amino acid pathways did not differ between CF and non-CF isolates, or between ExoU+ and ExoS+ isolates. [src: cf_formulation_design]

- CF-derived isolates showed 6 FDR-significant differences from non-CF lung isolates, all in sugar-related pathways, with zero amino acid differences. [src: cf_formulation_design]
- The report predicts that formulations designed for general lung *P. aeruginosa* should work equivalently for CF isolates. [src: cf_formulation_design]
- Amino acid catabolic pathways were identical between ExoU+ and ExoS+ isolates, with GapMind score differences <0.03 on a 1–5 scale and zero FDR-significant pathways. [src: cf_formulation_design]
- The report interprets this as showing the mechanism is independent of virulence genotype. [src: cf_formulation_design]
- All 15 PROTECT strain groups retained the same core pathways with 97%+ conservation. [src: cf_formulation_design] See [[entities/protect-genome-depot]].
- A major lung metabolic cluster held 1,743 genomes (97%) with full metabolic capacity. [src: cf_formulation_design] A minor cluster held 53 genomes (3%) lacking tricarboxylic acid (TCA) cycle intermediates. [src: cf_formulation_design]
- The minor cluster was CF-enriched (25% CF vs 16%). [src: cf_formulation_design] The report suggests it may be chronically adapted and more dependent on external metabolites, so potentially more vulnerable to competitive exclusion. [src: cf_formulation_design]

The report proposes that one formulation should work across variants. The proposal is limited: the pangenome analysis confirms identical catabolism in ExoU+ and ExoS+ strains, but the inhibition measurements have not been validated against ExoS+/PAO1-type strains. [src: cf_formulation_design] The pitfalls digest likewise says the mechanism should transfer but direct validation is needed. [src: pitfalls] See also [[concepts/pseudomonas-aeruginosa-strain-diversity-and-representativeness-of-reference-strains]].

## In vivo expression during acute exacerbation

Patient metatranscriptomics shows a different picture from the stable genome content. During acute exacerbation, *P. aeruginosa* downregulated 170 of 207 measured pathways. Cysteine and methionine biosynthesis was 10× lower. OprD, described as imipenem resistance, was 13× lower. Only phosphate transport was upregulated, by 64×. [src: cf_formulation_design]

The report suggests that this quiescent state, with dependence on scavenged host amino acids, may leave the pathogen more vulnerable to competitive exclusion. That is a suggestion, not a tested result. [src: cf_formulation_design]

## PA14 assay and other pathogens

PA14 growth in the synthetic CF sputum carbon source assay follows an amino acid hierarchy. [src: cf_formulation_design] Optical density (OD) values were:

| Substrate | OD |
|---|---|
| proline | 0.60 [src: cf_formulation_design] |
| histidine | 0.56 [src: cf_formulation_design] |
| ornithine | 0.46 [src: cf_formulation_design] |
| glutamate | 0.40 [src: cf_formulation_design] |
| aspartate | 0.36 [src: cf_formulation_design] |
| isoleucine | 0.36 [src: cf_formulation_design] |
| arginine | 0.35 [src: cf_formulation_design] |

Glucose supported only moderate growth (0.22). Threonine, methionine, cysteine, serine and glycine supported essentially no growth (<0.07). The report takes this as consistent with amino acid-rich sputum and as validating its assay conditions. [src: cf_formulation_design] See [[entities/pseudomonas-aeruginosa-pa14]].

This specialisation does not generalise. *Acinetobacter baumannii* and *Klebsiella pneumoniae* show distinct profiles, so formulations may need to be pathogen-specific. [src: cf_formulation_design]

## Context

The report describes established airway *P. aeruginosa* as switching to amino acid catabolism, forming biofilms and becoming increasingly antibiotic-resistant. Its working theory is that commensals can exclude the pathogen by consuming proline, histidine, ornithine, glutamate, aspartate and arginine. It cites Palmer et al. for amino acids as the primary carbon sources in CF sputum. [src: cf_formulation_design] The reduced pathways are plant-derived carbon sources predicted to be irrelevant in amino acid-dominated host environments. [src: pseudomonas_carbon_ecology]

## Open Directions

- Test the inhibition assay against ExoS+/PAO1-type strains. This would close the gap between identical predicted catabolism and unvalidated measured inhibition.
- Compare GapMind predictions with measured growth on the seven PA14 substrates in several lung isolates. This would check whether pathway completeness predicts utilisation.
- Characterise the 53-genome TCA-deficient minor cluster by growth and by competition with commensals. This would test the suggestion that it is more vulnerable.
- Re-run the metatranscriptome comparison for amino acid catabolism genes specifically, in stable versus exacerbation samples. This would show whether the target pathways stay expressed while others are downregulated.
- Measure carbon profiles of *A. baumannii* and *K. pneumoniae* against the same commensal set. This would show how pathogen-specific a formulation must be.
