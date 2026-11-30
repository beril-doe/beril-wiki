---
type: "Research direction"
description: "Sediment communities at the Oak Ridge SSO site separate by hydrogeological zone and not along the hillslope. Is that zone effect driven by contamination chemistry carried by a northeast-to-southwest plume, or by vertical stratification that would exist without contamination?"
hypothesis: "If a plume governs community structure, measured contaminant and nitrate concentrations per core segment will absorb most of the zone effect and line up with the east-west axis. If zone reflects stratification alone, zone will keep most of its explanatory power after chemistry is added."
approach: "analysis then experiment"
readiness: "needs new measurements"
readiness_basis: "The SSO geochemistry has not been loaded into the KBase Data Lakehouse according to the source, so it must be loaded first; the catalog did not show where the community tables sit."
databases: ["enigma.coral"]
tables: ["enigma.coral.sdt_community"]
findings: ["enigma_sso_asv_ecology--5b3b97d0", "enigma_sso_asv_ecology--9b46b768", "enigma_sso_asv_ecology--a33b6bed", "enigma_sso_asv_ecology--5064785a"]
conflicts: []
papers: ["20305024", "22140175", "16407148", "26583008"]
builds_on: ["findings/enigma_sso_asv_ecology--5b3b97d0", "findings/enigma_sso_asv_ecology--9b46b768", "findings/enigma_sso_asv_ecology--a33b6bed", "findings/enigma_sso_asv_ecology--5064785a"]
projects: ["enigma_sso_asv_ecology"]
topics: ["subsurface-and-soil-community-ecology"]
---
# Does a contamination plume or vertical hydrogeology structure Oak Ridge SSO sediment communities?

Sediment communities at the Oak Ridge SSO site separate by hydrogeological zone and not along the hillslope. Is that zone effect driven by contamination chemistry carried by a northeast-to-southwest plume, or by vertical stratification that would exist without contamination?

## Hypothesis

If a plume governs community structure, measured contaminant and nitrate concentrations per core segment will absorb most of the zone effect and line up with the east-west axis. If zone reflects stratification alone, zone will keep most of its explanatory power after chemistry is added.

## Why it matters

It would show whether subsurface community maps at contaminated sites can be predicted from flow path and chemistry or only from depth layering. That decides where to sample next and whether the plume model is worth building.

## How to test it

Load the SSO geochemistry, which the catalog did not show in the KBase Data Lakehouse though it is registered in CORAL, and match it to the 37 sediment core segments. Fit PERMANOVA with zone alone, chemistry alone and both. Re-test the east-west alignment of community turnover with chemistry partialled out. Compare VZ and VSZ with SZ1 and SZ2 in pairwise zone contrasts.

## What would support or refute it

Support: zone's share of community variance drops sharply once chemistry is included and east-west turnover tracks the chemistry gradient. Refute: zone keeps most of its explained variance and chemistry adds little. Cores were sampled once per well, so temporal stability stays untested.

## Data

Approach: analysis then experiment. Readiness: needs new measurements. The SSO geochemistry has not been loaded into the KBase Data Lakehouse according to the source, so it must be loaded first; the catalog did not show where the community tables sit.

## Builds on

- Finding: [[findings/enigma_sso_asv_ecology--5b3b97d0|SSO community turnover is not aligned with the hillslope]] (Candidate novel)
- Finding: [[findings/enigma_sso_asv_ecology--9b46b768|Hydrogeological zone, not well identity, structures SSO sediment communities]] (Candidate novel)
- Finding: [[findings/enigma_sso_asv_ecology--a33b6bed|A northeast-to-southwest contamination plume is proposed to structure SSO communities]] (Candidate novel)
- Finding: [[findings/enigma_sso_asv_ecology--5064785a|SSO groundwater community patterns were stable across nine days]] (Insufficient literature evidence)

## Closest published work

- [PMID 20305024](https://pubmed.ncbi.nlm.nih.gov/20305024/) Denitrifying bacteria isolated from terrestrial subsurface sediments exposed to mixed-waste contamination.
- [PMID 22140175](https://pubmed.ncbi.nlm.nih.gov/22140175/) Rhodanobacter denitrificans sp. nov., isolated from nitrate-rich zones of a contaminated aquifer.
- [PMID 16407148](https://pubmed.ncbi.nlm.nih.gov/16407148/) The diversity and biogeography of soil bacterial communities.
- [PMID 26583008](https://pubmed.ncbi.nlm.nih.gov/26583008/) Comparative metagenomics reveals impact of contaminants on groundwater microbiomes.

The Oak Ridge denitrifier papers (20305024, 22140175) and the soil biogeography paper (16407148) cover related sites and drivers, but none partitions community variance between zone and plume chemistry.
