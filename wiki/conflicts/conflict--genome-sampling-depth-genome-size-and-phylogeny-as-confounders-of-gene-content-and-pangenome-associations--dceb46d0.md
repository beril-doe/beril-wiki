<!-- tension-hash: dceb46d046fc4cf1 -->
# Sampling Depth as Artifact Versus Power in Pangenome and Gene-Content Associations

Two projects read the number of genomes per taxon in opposite ways. The CAZyme report treats genome count as a source of spurious openness [src: cazyme_pangenome_ecology], while the ecotype reanalysis treats more genomes as extra power to detect weak correlations [src: ecotype_env_reanalysis]. The question matters because genome count can be handled as a nuisance to remove or as a resource to exploit, and the choice affects which gene-content and pangenome associations with ecology are believed. The wider context is in [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

## Evidence Sides

**Sampling depth as artifact**

- The CAZyme report treats genome count as a source of spurious openness. [src: cazyme_pangenome_ecology]
- On this reading, an apparent link between openness and ecology may reflect how many genomes a taxon has, not biology. The TENSION gives no figure, threshold or denominator for this side.

**Sampling depth as power**

- The ecotype reanalysis treats more genomes as extra power to detect weak correlations. [src: ecotype_env_reanalysis]
- On this reading, a larger genome count helps detect small effects. The TENSION gives no figure, threshold or denominator for this side either.

## Possible Reconciliations

- **Hypothesis: the two readings apply to different outcomes.** Genome count may bias a pangenome openness metric while still improving detection power for a correlation. The TENSION does not test this.
- **Hypothesis: the two readings apply at different effect sizes.** Depth may inflate openness when the true signal is absent, and add power when a weak true signal exists. Nothing in the TENSION establishes this.
- **Hypothesis: the difference comes from the analysis design in each project.** The TENSION does not say how each project handled genome count, so any such difference is untested.

None of these favours either side, and neither side is preferred here.

## Resolving Work

- Data: taxa with varied genome counts. Method: subsample genomes to fixed depths and recompute the openness metric. Question: does openness change with genome count alone, as the artifact reading predicts?
- Data: the ecotype reanalysis correlations. Method: rerun them on subsampled genome sets. Question: does detection of weak correlations fall as genome count falls, as the power reading predicts?
- Data: both projects' taxa. Method: apply one shared treatment of genome count to both analyses. Question: does each project's conclusion hold under the other's treatment?
- Data: simulated pangenomes with known openness and known weak correlations. Method: vary genome count and record false and missed associations. Question: at what depth does artifact give way to power?
- Data: per-taxon genome counts alongside the metrics each project reports. Method: compare how the two projects' genome counts are distributed. Question: do the projects sample overlapping depth ranges?
