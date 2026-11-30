---
type: "Organism"
description: "Reference strain of Pseudomonas aeruginosa used as the target in inhibition and carbon-utilization assays."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/pitfalls.md"]
aliases: ["PA14"]
---
# Pseudomonas aeruginosa PA14

This page covers Pseudomonas aeruginosa PA14 (PA14), the reference strain used as the target in inhibition and carbon-utilization assays. PA14 outgrows most commensals on its preferred amino acid substrates, and no individual commensal outgrows it on any tested substrate. PA14 is ExoU+ and Pel-only and represents <5% of cystic fibrosis (CF) P. aeruginosa isolates, so its inhibition results have not been validated against the dominant ExoS+/PAO1-type strains. [src: cf_formulation_design] See [[summaries/cf_formulation_design__REPORT]].

## Key facts

- PA14 and PAO1 differ in T3SS (type III secretion system) effectors (ExoU vs ExoS), in biofilm polysaccharides (Pel-only vs Pel+Psl), and in regulatory state (a ladS mutation). [src: cf_formulation_design]
- PA14 is ExoU+, Pel-only and a ladS mutant. The pitfalls digest says it represents <5% of CF isolates by virulence genotype. [src: pitfalls]
- The carbon source utilization assay tested PA14 and 430 commensal isolates on 20 amino acids plus glucose and lactate. [src: cf_formulation_design]

## Carbon utilization

PA14 shows a clear amino acid preference hierarchy. The report says this mirrors the composition of synthetic CF sputum medium (SCFM) and validates the assay system. [src: cf_formulation_design] See [[entities/cystic-fibrosis-sputum]].

| Substrate | PA14 growth (OD, optical density) |
|---|---|
| Proline | 0.60 [src: cf_formulation_design] |
| Histidine | 0.56 [src: cf_formulation_design] |
| Ornithine | 0.46 [src: cf_formulation_design] |
| Glutamate | 0.40 [src: cf_formulation_design] |
| Aspartate | 0.36 [src: cf_formulation_design] |
| Isoleucine | 0.36 [src: cf_formulation_design] |
| Arginine | 0.35 [src: cf_formulation_design] |

Glucose supports only moderate growth (0.22). Threonine, methionine, cysteine, serine and glycine support essentially no growth (<0.07). [src: cf_formulation_design]

## Competition with commensals

PA14 outgrows most commensals on its preferred amino acid substrates. Only 13.8% of pairwise comparisons show a commensal rate advantage. No individual commensal outgrows PA14 on any tested substrate. Commensals do have a lag advantage: they start growing before PA14 in 43.1% of comparisons. The report attributes PA14's advantage to catabolic enzyme efficiency, not ribosomal translation rate. [src: cf_formulation_design]

PA14 is so versatile on amino acids that the report found no selective amino acid prebiotics. [src: cf_formulation_design] See [[concepts/selective-prebiotics-for-commensal-consortia]].

The report attributes approximately 27% of PA14 inhibition variance to metabolic competition, which it says is validated by the metabolic overlap–inhibition correlation. Separately, it reports R² = 0.274 as the first quantification of metabolic competition's predictive power for PA14 inhibition, and calls resource competition a real but partial mechanism. [src: cf_formulation_design] See [[concepts/metabolic-competition-versus-direct-antagonism-in-pathogen-inhibition]].

## Representativeness of PA14

The report concludes that PA14 is a poor model for chronic CF infection. [src: cf_formulation_design] See [[concepts/pseudomonas-aeruginosa-strain-diversity-and-representativeness-of-reference-strains]].

- T3SS typing of 6,760 P. aeruginosa genomes finds CF isolates are 94% ExoS+, while PA14 is ExoU+. [src: cf_formulation_design]
- CF P. aeruginosa is 94% ExoS+ and 92% Pel+Psl+ (PAO1-like). [src: pitfalls]
- Only 3.5% of analyzed genomes are Pel-only (PA14-like). The share is 8% in CF and 3% in environmental genomes. [src: cf_formulation_design]
- Among classifiable PROTECT isolates, 86% are PAO1-like. [src: cf_formulation_design] See [[entities/protect-genome-depot]].
- The report calls PA14's psl deletion a rare variant that does not represent the species. [src: cf_formulation_design]
- It calls PA14's ladS frameshift an extreme outlier. The frameshift locks the strain into an acute-virulence regulatory state that does not represent natural infection dynamics. [src: cf_formulation_design]

## Caveats

- All inhibition assays used PA14, which is ExoU+ and Pel-only and represents <5% of CF isolates. The assays therefore tested the formulation against a minority variant. [src: cf_formulation_design, pitfalls]
- The inhibition measurements have not been validated against ExoS+/PAO1-type strains. The pangenome analysis does confirm that amino acid catabolism is identical across ExoU+ and ExoS+ strains. [src: cf_formulation_design]
- The report recommends validating PA14-based results against ExoS+ strains before generalizing to CF. [src: pitfalls]
- The assays measure planktonic competition. PA14 in CF lungs grows mainly in biofilms, where metabolic dynamics, diffusion gradients and spatial structure differ substantially. [src: cf_formulation_design] See [[concepts/generalizability-limits-of-planktonic-single-strain-inhibition-assays]].
