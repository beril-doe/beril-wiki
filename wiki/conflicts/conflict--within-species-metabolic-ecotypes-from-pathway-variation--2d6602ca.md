<!-- tension-hash: 2d6602cadfdfb67d -->
# Phylogeny Versus Environment in Within-Species Metabolic Ecotypes

The disagreement is over what structures variation within a species. Metabolic ecotypes, which are clusters of genomes of one species by pathway completeness, may reflect ecological selection. They may also reflect intra-species phylogeny. The ecotype_analysis project found that phylogeny dominates gene content in 60.5% of species. [src: pathway_capability_dependency] The nucleotide-composition evidence gives a partly different picture, with 40 of 108 species (37%) showing an isolation-source signal after phylogenetic control. [src: gc_ecotype_ecology] The answer decides whether ecotype labels can be read as ecological adaptation. See [[concepts/within-species-metabolic-ecotypes-from-pathway-variation]], [[concepts/genome-gc-content-as-an-ecological-signal]] and [[concepts/phylogenetic-structure-versus-ecological-adaptation-in-gene-content-patterns]].

## Evidence Sides

**Phylogeny may account for ecotypes**

- The ecotype_analysis project found that phylogeny dominates gene content in 60.5% of species. Metabolic ecotypes may therefore partly reflect intra-species phylogeny. [src: pathway_capability_dependency]
- The *Salmonella* and *Phenylobacterium* environment links suggest ecological selection, but the report says phylogenetic confounding is possible without explicit correction. [src: metabolic_capability_dependency]
- The essential_metabolome report lists as an open question whether pathway gaps cluster by phylogeny or ecology. [src: essential_metabolome]

**Environment may account for variation**

- In 40 of 108 species (37%), GC content varied with isolation source after controlling for intra-species ANI (average nucleotide identity) clusters at FDR (false discovery rate) < 0.05. [src: gc_ecotype_ecology]
- Two independent definitions of environment converged on similar species sets, with 59% overlap. [src: gc_ecotype_ecology]

The two sides measure different things. One concerns gene content and pathway completeness. The other concerns nucleotide composition (GC content). Neither side is preferred here, and the figures are not averaged.

## Possible Reconciliations

- **Hypothesis: the traits differ.** Gene content may be dominated by phylogeny while GC content tracks environment, so the two results can both hold.
- **Hypothesis: partial overlap.** Some pathway ecotypes may be ecological and others phylogenetic, differing by species, as the *Salmonella* and *Phenylobacterium* cases suggest.
- **Hypothesis: uncorrected confounding.** The environment links in the pathway work may weaken once phylogeny is explicitly corrected for, since the report says confounding is possible without correction. [src: metabolic_capability_dependency]

## Resolving Work

- Data: pathway completeness for species with isolation-source labels. Method: repeat the ANI-cluster-controlled test used for GC content. Question: does isolation source still associate with pathway ecotypes after phylogenetic control?
- Data: the species in the 60.5% phylogeny-dominated set from ecotype_analysis and the 40 GC-associated species. Method: overlap analysis. Question: do the same species show both signals?
- Data: the *Salmonella* and *Phenylobacterium* ecotypes. Method: explicit phylogenetic correction. Question: does the environment link persist?
- Data: the essential_metabolome pathway gaps. Method: test clustering of gaps against phylogeny and against ecology. Question: which explains the clustering?
