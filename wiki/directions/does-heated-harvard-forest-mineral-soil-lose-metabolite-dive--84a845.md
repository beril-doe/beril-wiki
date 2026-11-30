---
type: "Research direction"
description: "Do the metabolite, proteome and organic-matter layers confirm the fewer metabolites and the unexpected methanotrophy and glyoxylate RNA signals seen in warmed soil?"
hypothesis: "Warming shifts carbon use toward methane oxidation and the glyoxylate cycle. This will show as fewer detectable metabolites and higher pmoA/pmoB and isocitrate lyase/malate synthase proteins or transcripts in heated plots, beyond the CAZyme response."
approach: "lakehouse analysis"
readiness: "needs compute"
readiness_basis: "The catalog shows metabolomics and omics file tables, but did not show which Harvard Forest samples have them; RNA signals were nominal only."
databases: ["kbase.nmdc_arkin", "nmdc.metadata"]
tables: ["kbase.nmdc_arkin.metabolomics_gold", "kbase.nmdc_arkin.omics_files_table", "nmdc.metadata.biosample_set", "nmdc.metadata.data_generation_set"]
findings: ["harvard_forest_warming--228419b2", "harvard_forest_warming--5e3df52e", "harvard_forest_warming--9da0d877"]
conflicts: []
papers: ["34512564", "27590813", "38561130", "26884466"]
builds_on: ["findings/harvard_forest_warming--228419b2", "findings/harvard_forest_warming--5e3df52e", "findings/harvard_forest_warming--9da0d877"]
projects: ["harvard_forest_warming"]
topics: ["data-infrastructure-provenance-and-research-practice"]
---
# Does heated Harvard Forest mineral soil lose metabolite diversity while methanotrophy and glyoxylate genes rise?

Do the metabolite, proteome and organic-matter layers confirm the fewer metabolites and the unexpected methanotrophy and glyoxylate RNA signals seen in warmed soil?

## Hypothesis

Warming shifts carbon use toward methane oxidation and the glyoxylate cycle. This will show as fewer detectable metabolites and higher pmoA/pmoB and isocitrate lyase/malate synthase proteins or transcripts in heated plots, beyond the CAZyme response.

## Why it matters

It would change which warming mechanisms are expected to drive soil carbon loss, moving attention from carbohydrate degradation to one-carbon and acetate-fed pathways.

## How to test it

Join Harvard Forest samples to the NMDC metabolomics, organic-matter and proteomics layers. Compare heated versus control within horizon for metabolite counts and pmo and icl/ms protein abundance. Restrict to samples having those layers and test whether the RNA signals recur.

## What would support or refute it

Support: protein or metabolite layers show the same direction in heated samples. Refute: no difference, or carbohydrate-degradation markers dominate.

## Data

Approach: lakehouse analysis. Readiness: needs compute. The catalog shows metabolomics and omics file tables, but did not show which Harvard Forest samples have them; RNA signals were nominal only.

## Builds on

- Finding: [[findings/harvard_forest_warming--228419b2|Heated mineral soil has fewer detectable metabolites]] (Candidate novel)
- Finding: [[findings/harvard_forest_warming--5e3df52e|Methanotrophy and glyoxylate genes, not CAZymes, lead RNA warming signals]] (Candidate novel)
- Finding: [[findings/harvard_forest_warming--9da0d877|RNA does not shift more than DNA under warming]] (Candidate novel)

## Closest published work

- [PMID 34512564](https://pubmed.ncbi.nlm.nih.gov/34512564/) The Transcriptional Response of Soil Bacteria to Long-Term Warming and Short-Term Seasonal Fluctuations in a Terrestrial Forest.
- [PMID 27590813](https://pubmed.ncbi.nlm.nih.gov/27590813/) Long-Term Warming Alters Carbohydrate Degradation Potential in Temperate Forest Soils.
- [PMID 38561130](https://pubmed.ncbi.nlm.nih.gov/38561130/) Soil warming-induced reduction in water content enhanced methane uptake at different soil depths in a subtropical forest.
- [PMID 26884466](https://pubmed.ncbi.nlm.nih.gov/26884466/) The genome of the Antarctic polyextremophile Nesterenkonia sp. AN1 reveals adaptive strategies for survival under multiple stress conditions.

34512564 reports CAZyme enrichment under warming at Harvard Forest; this direction tests methanotrophy and glyoxylate signals with other omics layers.
