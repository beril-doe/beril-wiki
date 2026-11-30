<!-- tension-hash: d422686322d742f1 -->
# Environment Signal and Genome Size in Prophage Composition: A Tension

This page records a disagreement about how much environment matters once genome size is considered. One report calls genome size the dominant predictor of prophage composition, yet also finds that the environment signal survives stratification. A second report, on polyhydroxybutyrate (PHB) niche breadth, finds that genome size explains the association. It matters because the concept [[concepts/environmental-structuring-of-prophage-gene-modules-beyond-host-phylogeny]] asks whether prophage functional modules vary with environment after host phylogeny and genome size are accounted for. Genome size is a confounder for environmental claims about other traits too.

## Evidence Sides

**Side 1: genome size dominates, but an environment signal remains (prophage_ecology)**

- Genome size is the dominant predictor of prophage composition. [src: prophage_ecology]
- The environment signal survives stratification. [src: prophage_ecology]
- The concept context describes the main finding as environment effects beyond phylogeny and genome size for a subset of modules. [src: prophage_ecology]
- The two statements about prophage composition are compatible as reported: genome size is the overall predictor, and an environment signal persists within strata. The TENSION text gives no figures for either.

**Side 2: genome size explains the association (phb_granule_ecology)**

- For PHB niche breadth, genome size explains the association. [src: phb_granule_ecology]
- This is a different trait, polyhydroxybutyrate (PHB), a storage polymer. It is not prophage composition. The concept context lists storage polymers among the other traits that ask the same confounder question. The TENSION text gives no figures for it.

## Possible Reconciliations

- **Hypothesis: trait-specific confounding.** Genome size may account for the whole PHB niche-breadth association. It may account for only part of prophage composition, which would leave a residual environment signal in some modules. This is untested here.
- **Hypothesis: stratification differs between the reports.** How each report stratifies by genome size could determine whether an environment signal survives. This would need the methods compared directly.
- **Hypothesis: module subset.** The environment effect may be confined to a subset of prophage modules, as the concept context says. The prophage report may therefore not contradict a genome-size-dominated pattern overall.

## Resolving Work

- Data: the prophage module table with genome size and environment labels. Method: model composition with genome size as the first term, then test environment as an added term. Question: how much does environment add, per module, beyond genome size?
- Data: the PHB niche-breadth table. Method: repeat the stratified test used for prophages. Question: does any environment signal survive stratification for PHB, or is the association fully explained by genome size?
- Data: both reports' stratification schemes. Method: apply one common genome-size stratification to both traits. Question: do the opposing conclusions persist under identical stratification?
- Data: per-module results for prophages. Method: compare modules with and without an environment signal after stratification. Question: which modules carry the surviving signal, and do they differ in genome-size dependence?
- Data: the other confounder-focused reports on resistance and metal genes. Method: run the same genome-size control. Question: is the PHB result typical of non-prophage traits, or is the prophage pattern?
