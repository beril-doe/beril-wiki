---
type: "Concept"
description: "Proposed mutational and selective explanations (gBGC, oxidative damage, drift-barrier selection, codon usage) for small within-species GC shifts; hypotheses not directly tested."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/harvard_forest_warming__REPORT.md"]
---
# Mechanisms of ecology-linked GC shifts

Small within-species GC shifts tied to ecology have several proposed mutational and selective explanations: biased gene conversion (gBGC), oxidative damage, drift-barrier selection and codon-usage selection. The evidence is a single report's argument, and the report states that these mechanisms were not directly tested. [src: gc_ecotype_ecology] This page sets out each candidate and the numbers that make it plausible. For the observed signal itself, see [[concepts/genome-gc-content-as-an-ecological-signal]] and [[summaries/gc_ecotype_ecology__REPORT]].

## Literature Context

The candidate papers address the same question the hub raises: what forces set bacterial GC content, and whether mutation, gene conversion or selection dominates. A study of synonymous polymorphism in 149 bacterial species found a large excess of segregating GC→AT over AT→GC mutations in all but the most AT-rich bacteria [PMID 20838593](https://pubmed.ncbi.nlm.nih.gov/20838593/). The authors argued that this excess is inconsistent with mutation bias alone, and that it is probably not due to translational selection or biased gene conversion. Their reasons were that optimal codons tend to be AT-rich and that the excess also appears in datasets with no evidence of recombination. They concluded that selection acts to increase synonymous and genomic GC content in many bacteria [PMID 20838593](https://pubmed.ncbi.nlm.nih.gov/20838593/).

Other work supports an AT-biased mutational input. Clonal pathogens evolving under severely relaxed selection (five pathogens from four clades) showed mutation biased toward AT, even in clades with high genomic GC content, mainly through C/G to T/A transitions [PMID 20838599](https://pubmed.ncbi.nlm.nih.gov/20838599/). The authors inferred that selection, or a selection-like process such as biased gene conversion, must shape nucleotide content. A comparison of recombinant alleles across microbial species with many sequenced strains found that recombination-introduced polymorphisms are also biased toward A and T, to a degree similar to mutation. The authors concluded that recombination alone, without selection, is unlikely to counteract the AT-enrichment of bacterial genomes [PMID 28957503](https://pubmed.ncbi.nlm.nih.gov/28957503/). A review of stop-codon usage adds that GC-biased gene conversion is clear in mammals and birds, but that TGA enrichment in other GC-rich genomes is less clear. It also describes a "TAG paradox", in which TAG usage in bacteria and archaea mostly does not respond to GC pressure. For that pattern, no mutational, selective or gBGC model currently has good support [PMID 35867377](https://pubmed.ncbi.nlm.nih.gov/35867377/).

The hub's framing is partly consistent with this literature. Its proposal that selection can act on very small GC effects fits the view that bacterial GC content is not set by mutation alone [PMID 20838593](https://pubmed.ncbi.nlm.nih.gov/20838593/) [PMID 20838599](https://pubmed.ncbi.nlm.nih.gov/20838599/). Its oxidative-damage hypothesis, which invokes G→T transversions, is a mutational explanation. It is compatible with the AT-biased mutation seen in those studies, but none of the candidate papers tests it.

The hub's gBGC hypothesis is in tension with parts of this evidence. The hub proposes that differing recombination rates between gut and free-living lineages could drive GC offsets. The recombination study found that recombinant alleles are AT-biased, so recombination alone is unlikely to raise GC [PMID 28957503](https://pubmed.ncbi.nlm.nih.gov/28957503/). The 149-species study also judged gBGC an improbable explanation for the specific excess of segregating GC→AT polymorphisms [PMID 20838593](https://pubmed.ncbi.nlm.nih.gov/20838593/). This does not rule out gBGC as a source of small within-species shifts. Those studies address genome-wide GC maintenance, not niche-linked offsets of 0.1–0.9%. The hub's codon-usage hypothesis is not directly addressed by the candidates. The stop-codon review shows that codon-level GC effects can be unexplained [PMID 35867377](https://pubmed.ncbi.nlm.nih.gov/35867377/). The corpus's within-species, ecology-linked framing extends this literature and remains untested. It does not resolve the mechanism.

## What needs explaining

Within-species ecological GC signals are small, typically 0.1–0.9% GC shifts. The report reads them as consistent with fine-grained selective or mutational pressure, not ancestral inheritance. For a typical 3 Mbp genome, a 0.3% shift equals about 9,000 net biased substitutions spread across the genome. The report calls these shifts an ongoing, niche-tunable mutation-and-selection balance on top of a phylogeny-dominated GC level, and says they are not noise. [src: gc_ecotype_ecology]

The species with the largest effects are Burkholderia vietnamiensis, Vibrio parahaemolyticus, Klebsiella quasipneumoniae and Lactiplantibacillus plantarum. They span niches that differ in recombination rate and likely oxidative environment. The report finds the offset size consistent with a few hundred to a few thousand generations of differential pressure since recent divergence. [src: gc_ecotype_ecology]

## Candidate mechanisms

### Biased gene conversion

The report says gBGC is well established in bacteria and should vary in intensity with recombination rate. It proposes that gut and free-living lifestyles may differ in recombination. It states that host-associated bacteria typically recombine less than environmental ones, because of population structure, transmission bottlenecks and host restriction systems. A 2× difference in bNe between gut and free-living lineages of one species could produce a fraction-of-a-percent GC offset over about 10⁶ generations. [src: gc_ecotype_ecology]

### Oxidative damage and mutational asymmetry

Oxidative damage produces G→T transversions. Differences in oxidative environment, such as aerobic soil versus anaerobic gut, could induce 0.1–1% GC shifts over recent within-species divergence. The report also proposes that oxidative stress or replication-fork dynamics differing between hosts and free-living environments create mutational asymmetries. [src: gc_ecotype_ecology]

### Drift-barrier selection

The report cites bacterial point-mutation rates of 10⁻⁹ to 10⁻¹⁰ per nucleotide per generation. It cites effective population sizes of 10⁸–10¹⁰ for free-living bacteria. It argues that μNe is then about 10⁻¹ to 10¹. On that argument, even very weakly selected GC-changing substitutions (|s| ≈ 10⁻⁷ to 10⁻⁹) clear the drift barrier and can be fixed by selection. [src: gc_ecotype_ecology]

### Codon-usage selection

The report proposes codon-usage selection responding to nutrient availability, particularly nitrogen. It cites Gralka et al. 2023 for a cross-species link between GC and sugar-versus-acid metabolism. The within-species version would be a smaller, niche-specific shift in codon-encoded amino-acid bias. [src: gc_ecotype_ecology]

A related report cites Choudoir et al. (2025, mSphere), who found Harvard Forest heated-plot isolate genomes enriched in central carbohydrate and N metabolism, with reduced codon usage bias. [src: harvard_forest_warming]

## Limits on codon-usage tests

Cross-species codon usage bias comparisons are confounded by GC content, which ranges from 31% in Gemella sanguinis to 73% in Micrococcus luteus. Extreme GC organisms get inflated scores regardless of growth optimization. The report concludes that such comparisons cannot reliably distinguish growth rate potential. [src: cf_formulation_design]

## Open Directions

- Estimate recombination rates per lineage in the species with the largest GC effects, and test whether GC offset tracks recombination (gBGC).
- Compare the substitution spectrum, especially G→T, between niche-defined lineages to test the oxidative-damage candidate.
- Estimate Ne and mutation rate for focal species to check whether the drift-barrier argument holds for them.
- Run within-species codon usage analyses controlled for GC to test nutrient-responsive selection.
- Use divergence times to test whether offsets scale with generations since lineage split.
