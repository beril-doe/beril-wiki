---
type: "Concept"
description: "Missing extraction, host-depletion, filtration and library-prep metadata in public collections and what that prevents testing."
sources: ["summaries/euk_in_prok_correlates__REPORT.md", "summaries/lignin_community_enrichment__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/nmdc_context_audit__REPORT.md"]
---
# Unmeasured wet-lab metadata as a limit on contamination correlates

The NMDC (National Microbiome Data Collaborative) collection omits wet-lab metadata such as extraction kit, host-depletion method and size fraction. That omission prevents tests of the strongest literature levers on contamination. [src: euk_in_prok_correlates] Several reports in this corpus hit related metadata gaps. The evidence is a set of stated caveats from five projects, with the strongest account in one report on eukaryotic reads in prokaryotic metagenomes.

## What is missing and what it blocks

NMDC does not populate DNA-extraction kit, size fractionation/filtration, host-depletion method or library-prep fields, so wet-lab factors could not be tested. The processing booleans in `biosample_to_workflow_run` are near-constant, and `has_filtration` is false throughout. The report therefore leaves host depletion and extraction kit, the strongest literature levers, in the unmeasured residual. [src: euk_in_prok_correlates] See [[entities/nmdc-integrated-collections]] and [[summaries/euk_in_prok_correlates__REPORT]].

The literature the report cites shows why this matters. Sobolev et al. (2025, IJMS, PMID 41373768) show that sample matrix together with extraction kit drives eukaryotic admixture. Ortiz-Chura et al. (2024, Anim Microbiome, PMID 39456104) quantify metadata limits in public collections, with more than 40% of basic fields missing. That finding concerns basic fields in general, not wet-lab fields specifically. [src: euk_in_prok_correlates]

## Related gaps in other projects

Other projects report metadata gaps of different kinds:

- The lignin-enrichment study has no technical metadata on extraction or library-prep batches, so batch effects cannot be formally assessed. [src: lignin_community_enrichment] This relates to [[concepts/study-and-batch-confounding-of-cross-collection-metadata-correlates]].
- In the NMDC metabolic-ecology analysis, abiotic features were all NaN (not a number) in the 174-sample matrix. That blocked partial correlations controlling for environmental gradients, which could confound both H1 and H2. [src: nmdc_community_metabolic_ecology]
- In the MicrobeAtlas metal-ecology work, splitting "aquatic" into marine, freshwater and saline needs sample-metadata re-analysis. That metadata is not available in the current KBase Data Lakehouse extraction. [src: microbeatlas_metal_ecology]
- Access restrictions on `kbase.nmdc_*` database descriptions raised `ForbiddenException`. Some metadata, possibly steward-authored notes, could not be captured. [src: nmdc_context_audit]

## Open Directions

- Acquire extraction-kit, host-depletion and size-fraction metadata, either as user-supplied per-study protocols or from a collection that records them. Then test the strongest literature levers that NMDC omits. This would shrink the unmeasured residual.
- Extract kit and protocol fields from the source publications for a small subset of NMDC studies. Check whether the contamination correlates change once kit is a covariate.
- Re-run the lignin-enrichment comparison on studies with known batch structure, to see whether batch effects can be bounded.
- Obtain sample-level habitat metadata for the MicrobeAtlas aquatic split, then recompute niche breadth by sub-category.

See also [[concepts/annotation-and-environmental-metadata-table-gaps-in-the-data-lakehouse]].
