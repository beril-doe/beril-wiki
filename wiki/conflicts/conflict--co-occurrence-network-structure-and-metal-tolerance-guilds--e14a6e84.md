<!-- tension-hash: e14a6e844ff8417f -->
# Metal adaptation beyond phylogeny versus signal captured by phylogeny in BacDive reports

Two BacDive-based reports reach different readings about phylogeny. The validation report read its metal-tolerance score as capturing metal adaptation beyond phylogeny within the two most-sampled phyla [src: bacdive_metal_validation]. The phenotype report concluded that its phenotype signal was entirely captured by phylogenetic structure [src: bacdive_phenotype_metal_tolerance]. The TENSION text does not establish that these are the same measured quantity: one claim concerns the metal-tolerance score, the other concerns a phenotype signal. This matters for [[concepts/co-occurrence-network-structure-and-metal-tolerance-guilds]], which asks how much of a metal-gene signal is independent of other factors.

## Evidence Sides

**Validation report: score reflects adaptation beyond phylogeny**

- The report read its metal-tolerance score as capturing metal adaptation beyond phylogeny within the two most-sampled phyla [src: bacdive_metal_validation].
- The TENSION text gives no figures for this side. It does not state a threshold or a denominator beyond "the two most-sampled phyla".

**Phenotype report: signal captured by phylogeny**

- The report concluded that its phenotype signal was entirely captured by phylogenetic structure [src: bacdive_phenotype_metal_tolerance].
- The TENSION text gives no figures for this side. No test within a stratum is described there.

## Possible Reconciliations

- **Hypothesis: different quantities.** The validation report's metal-tolerance score and the phenotype report's phenotype signal may be different outcomes. Each could then be correct about its own outcome.
- **Hypothesis: different taxonomic scope.** The validation claim is limited to the two most-sampled phyla. The phenotype conclusion may reflect a broader scope or a different way of handling phylogeny.
- **Hypothesis: different controls for phylogeny.** The two reports may account for phylogenetic structure differently, so "beyond phylogeny" and "captured by phylogeny" may not be comparable.

## Resolving Work

- Compare the definitions of the score and the phenotype signal in the two reports. Method: side-by-side inspection of inputs and outputs. Question: do they measure the same quantity?
- Apply the same phylogenetic control to both outcomes. Data: the BacDive records used by both reports. Method: one shared phylogeny-aware model. Question: does either outcome keep an association once phylogeny is accounted for?
- Repeat the phenotype analysis restricted to the two most-sampled phyla. Method: within-phylum testing. Question: does the phenotype signal persist there?
- Test the metal-tolerance score within narrower taxonomic groups. Method: stratified analysis. Question: does the validation claim hold below the phylum level?
