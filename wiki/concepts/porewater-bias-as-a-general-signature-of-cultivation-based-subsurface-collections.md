---
type: "Concept"
description: "Whether cultured collections systematically favour motile, aerobic, high-energy-acceptor organisms from mobile porewater, and whether this holds across subsurface lithologies; stops at the specific KO-level results."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/discoveries.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md"]
---
# Porewater bias as a general signature of cultivation-based subsurface collections

Cultured subsurface genome collections appear to favour motile, aerobic organisms from mobile, oxygenated porewater. Two projects report the marker enrichment in two lithologies (clay, then mixed groundwater/aquifer). [src: oak_ridge_cultivation_gap] The evidence is two cohorts, so generality across other lithologies is still a hypothesis. See also [[concepts/cultivation-bias-toward-porewater-versus-rock-attached-subsurface-communities]] for the clay-specific case.

## Clay: the original diagnostic

All 8 Opalinus genomes in the KBase Data Lakehouse trace to BRC-3 or BIC-A1 borehole isolation sources. The clay report reads this as a direct, quantitative diagnostic that cultivation captures the porewater fraction, not the rock-attached fraction. It says the in-situ porewater versus rock-attached dichotomy of Bagnoud and Mitzscherling is preserved at genome-content level among cultured isolates, and that the cohort sits unambiguously on the porewater side. [src: clay_confined_subsurface] The central discoveries digest repeats this interpretation, and it is the same result, not a second report. [src: discoveries]

A limit applies to the iron-reduction (IR) side. A later report says its Phase 1 IR correction is robust for multi-heme cytochromes. It does not settle whether the original clay narrative is fully recovered or partly undercut. The sulfate-reduction (SR) side is robust and the IR-side narrative loses force. [src: bacillota_b_subsurface_accessory]

## Oak Ridge: a second lithology

The Oak Ridge report compared ENIGMA cultured isolates with subsurface metagenome assembled genomes (MAGs) using KEGG ortholog (KO) markers. It found cultured enrichment of aerobic respiration, motility/chemotaxis and denitrification. [src: oak_ridge_cultivation_gap]

| Marker group | KOs | Mean log2 ratio | Significant KOs | Note |
|---|---|---|---|---|
| Aerobic respiration (coxABC) | 3 | +7.29 | 3/3 | 91% prevalence in cultured genomes [src: oak_ridge_cultivation_gap] |
| Motility/chemotaxis (fliC, cheA, cheW) | 3 | +7.23 | 3/3 | 80% cultured prevalence [src: oak_ridge_cultivation_gap] |
| Denitrification | 6 | +2.05 | 6/6 | described as variable as predicted [src: oak_ridge_cultivation_gap] |

All 6 denitrification marker KOs were enriched (log2 +1.5 to +3.0), and narGH gave the strongest signal. The report finds the enrichment consistent across clay and mixed groundwater/aquifer lithologies. It says the result recapitulates the clay signature. [src: oak_ridge_cultivation_gap]

## Interpretation and its limits

The Oak Ridge report reads these functions as systematic selection of organisms from mobile, oxygenated porewater during standard cultivation. It describes those organisms as adapted to flow, oxygen gradients and high-energy electron acceptors. It suggests porewater bias appears to be a general property of cultivation-based genome collections, not specific to one lithology. [src: oak_ridge_cultivation_gap] This is an interpretation from two cohorts, not a tested universal. The reports propose further tests: the clay report proposes granite-hosted Olkiluoto, basalt-hosted Oak Ridge and salt-cavern cohorts [src: clay_confined_subsurface], and the Oak Ridge report proposes other sites with cultured and MAG collections. [src: oak_ridge_cultivation_gap]

Other reports show that culture bias is not uniform. In one atlas analysis, Bacteroidota were 33.2% anaerobe against 22.0% atlas-wide, despite a type-strain culture bias toward aerobes. [src: gene_function_ecological_agora] Related caveats come from BacDive. It holds culturable, described strains, and metal-tolerant extremophiles may be under-represented. Rare Bacillota and Bacteroidota contamination isolates and a bias toward Pseudomonadota limit statistical power. [src: bacdive_metal_validation] The Bacillota report reads its result as consistent with streamlining being CPR-specific, with cultivable subsurface Firmicutes showing the opposite pattern. [src: bacillota_b_subsurface_accessory]

## Open Directions

- Apply the SR/IR marker framework to granite-hosted Olkiluoto, basalt-hosted Oak Ridge and salt-cavern cohorts, to test lithology generality.
- Run [[entities/cultivation-bias-diagnostic]] at other sites that have both cultured and MAG collections, to test whether the signature is universal.
- Resolve the IR-side clay narrative by testing whether iron-reduction markers beyond multi-heme cytochromes separate porewater from rock-attached fractions.
- Check whether the Oak Ridge enrichments hold within single phyla, to separate cultivation bias from Pseudomonadota-heavy collection composition.
