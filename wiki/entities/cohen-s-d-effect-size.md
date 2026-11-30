---
type: "Method"
description: "A standardized mean difference with pooled SD, used to compare isolation environment groups to baseline."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md"]
aliases: ["Cohen's d"]
---
# Cohen's d effect size

Cohen's d is a standardized mean difference: the gap between a group mean and a baseline mean, divided by a pooled standard deviation. In this corpus it compares [[entities/bacdive]] isolation-environment groups with an environmental baseline, and it also reports effect sizes in two other projects. In the BacDive metal validation, the heavy-metal result rests on only n=10 isolates and barely exceeds the detection threshold. [src: bacdive_metal_validation]

## Key facts

The bacdive_metal_validation report computes d as (mean_group - mean_baseline) / pooled_SD. It defines pooled_SD as sqrt((SD_group² + SD_baseline²) / 2). [src: bacdive_metal_validation]

## Use on BacDive isolation environments

Metal tolerance scores rise with contamination intensity. The report calls this effect dose-dependent: heavy metal (+1.00) > waste/sludge (+0.57) > all contamination (+0.43) > industrial (+0.20). [src: bacdive_metal_validation] See [[concepts/isolation-environment-validation-of-genome-predicted-metal-tolerance]] and [[summaries/bacdive_metal_validation__REPORT]].

- Heavy metal contamination: n=10, median 0.240, mean 0.236, median delta +0.053, d +1.00, p 0.006. [src: bacdive_metal_validation]
- Waste/sludge: n=305, median 0.219, mean 0.218, median delta +0.032, d +0.57, p <0.0001. [src: bacdive_metal_validation]
- All contamination: n=176, median 0.215, mean 0.211, median delta +0.028, d +0.43, p <0.0001. [src: bacdive_metal_validation]
- Industrial: n=796, median 0.199, mean 0.202, median delta +0.012, d +0.20, p <0.0001. [src: bacdive_metal_validation]
- Host-associated: n=12,086, median 0.194, mean 0.201, median delta +0.007, d +0.14, p <0.0001. [src: bacdive_metal_validation]

Heavy-metal isolates score a full standard deviation above the environmental baseline (d = +1.00, Mann-Whitney p=0.006, n=10). [src: bacdive_metal_validation] The [[entities/mann-whitney-u-test]] supplies the p-values.

The heavy-metal result is near the limit of what the design can detect. With n=10 heavy-metal isolates against about 5,000 baseline isolates, the minimum detectable effect at 80% power is approximately d=0.93. The observed d=1.00 barely exceeds this threshold, so power was just enough. [src: bacdive_metal_validation]

## Use in other projects

The clay_confined_subsurface report tested self-sufficiency with a two-sided Mann–Whitney U test and used Cohen's d for effect size. [src: clay_confined_subsurface] See [[summaries/clay_confined_subsurface__REPORT]].

The gene_function_ecological_agora report cites Cohen 1988 conventions: d=0.2 small, d=0.5 medium, d=0.8 large. [src: gene_function_ecological_agora] See [[summaries/gene_function_ecological_agora__REPORT]].

- It calls its NB11 effect sizes (d=0.14-0.21) statistically significant but biologically small, within the d=0.0-0.3 range that Cohen 1988 calls "small". [src: gene_function_ecological_agora]
- It defends its M18 threshold of d=0.3 as the boundary between small and medium effect. [src: gene_function_ecological_agora]
- It reports Phase 2 KO (KEGG ortholog) results from d=0.665 (medium-large) to d=3.56 (very large), which it regards as conventionally significant. [src: gene_function_ecological_agora]
- It rejects a reviewer's use of d=0.8 as a minimum for biological meaning. In the report's words, d=0.8 is the threshold for "large" effect, not the threshold below which findings are biologically meaningless. [src: gene_function_ecological_agora]

## Open Directions

- Add more heavy-metal isolates to BacDive validation, so the d≈1.00 estimate no longer sits at the power limit.
- Report confidence intervals for d in each environment group, to show how uncertain the small-n estimates are.
