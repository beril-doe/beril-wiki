---
type: "Research direction"
description: "Is lipid A loss tolerated only when Fur repression is lifted and SspB-buffered micro-aerobic respiratory genes (cbb3, cyd, fix) stay expressed?"
hypothesis: "\u0394lpxc is not viable in a \u0394fur background with sspB intact, nor in a \u0394sspB background with fur intact. Both releases are required."
approach: "analysis then experiment"
readiness: "needs new measurements"
readiness_basis: "The Caulobacter fitness tables are in the catalog, but the strain constructions and iron-axis experiments are new work."
databases: ["kescience.fitnessbrowser"]
tables: ["kescience.fitnessbrowser.experiment", "kescience.fitnessbrowser.fitbyexp_caulo", "kescience.fitnessbrowser.gene"]
findings: ["caulobacter_fur_lipida_loss--088e2303", "caulobacter_fur_lipida_loss--9b596bb7"]
conflicts: []
papers: ["35649364", "19520766", "30210482"]
builds_on: ["findings/caulobacter_fur_lipida_loss--088e2303", "findings/caulobacter_fur_lipida_loss--9b596bb7"]
projects: ["caulobacter_fur_lipida_loss"]
topics: ["lanthanide-dependent-methylotrophy"]
---
# Do both Fur release and SspB buffering of respiratory genes jointly permit Caulobacter to lose lipid A?

Is lipid A loss tolerated only when Fur repression is lifted and SspB-buffered micro-aerobic respiratory genes (cbb3, cyd, fix) stay expressed?

## Hypothesis

Δlpxc is not viable in a Δfur background with sspB intact, nor in a ΔsspB background with fur intact. Both releases are required.

## Why it matters

Fitness data did not mark the buffered gene set as important for envelope stress, so a genetic test would show whether its role is real but condition-specific. It would also separate respiratory from envelope contributions to rescue.

## How to test it

Attempt Δlpxc deletion in Δfur only and ΔsspB only strains, in the existing Ryan-lab backgrounds. Then delete the buffered cbb3/fix operon (CCNA_01466-01476) in the rescued strain and test viability. Use Caulobacter RB-TnSeq data in the Fitness Browser to check the same genes under the available envelope conditions; the compendium has no iron-limitation experiments, so add bipyridyl, ferric salt and hemin experiments.

## What would support or refute it

Support: neither single background tolerates Δlpxc and operon deletion blocks rescue. Refute: Δlpxc is viable in either single background, or operon deletion leaves rescue intact, matching the finding that buffered genes are not enriched for envelope-stress phenotypes.

## Data

Approach: analysis then experiment. Readiness: needs new measurements. The Caulobacter fitness tables are in the catalog, but the strain constructions and iron-axis experiments are new work.

## Builds on

- Finding: [[findings/caulobacter_fur_lipida_loss--088e2303|Many Fur-dependent transcripts are buffered, led by the cbb3/fix respiratory operon]] (Insufficient literature evidence)
- Finding: [[findings/caulobacter_fur_lipida_loss--9b596bb7|SspB-buffered Path B genes are not enriched for envelope-stress fitness phenotypes]] (Insufficient literature evidence)

## Closest published work

- [PMID 35649364](https://pubmed.ncbi.nlm.nih.gov/35649364/) Caulobacter lipid A is conditionally dispensable in the absence of fur and in the presence of anionic sphingolipids.
- [PMID 19520766](https://pubmed.ncbi.nlm.nih.gov/19520766/) Fur controls iron homeostasis and oxidative stress defense in the oligotrophic alpha-proteobacterium Caulobacter crescentus.
- [PMID 30210482](https://pubmed.ncbi.nlm.nih.gov/30210482/) Iron Deficiency Generates Oxidative Stress and Activation of the SOS Response in Caulobacter crescentus.

19520766 and 30210482 cover Fur control of iron and oxidative stress; 35649364 covers lipid A dispensability. None tests whether SspB-buffered respiratory genes are needed for the rescue.
