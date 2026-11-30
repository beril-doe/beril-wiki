---
type: "Concept"
description: "Phylogenetic distribution of lanmodulin-carrying genomes and their co-occurrence with xoxF; stops at marker calibration."
sources: ["summaries/caulobacter_fur_lipida_loss__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md"]
---
# Lanmodulin clade restriction and xoxF co-occurrence

In the lanthanide methylotrophy atlas, every genome carrying [[entities/lanmodulin]] falls in three α-Proteobacterial families. Co-occurrence with xoxF is 79.0 %, just under a pre-registered 80 % threshold. The evidence comes from one report with a 62-genome set. [src: lanthanide_methylotrophy_atlas] See [[summaries/lanthanide_methylotrophy_atlas__REPORT]].

## Literature Context

The one candidate paper, available to this session as an abstract only, is [PMID 33035309](https://pubmed.ncbi.nlm.nih.gov/33035309/). It addresses lanthanide availability and microbial C1 metabolism. It says that research over the last decade has shown lanthanides to play an important role in microbial carbon metabolism, particularly methylotrophy. It also says that environmental omics studies have revealed lanthoenzymes to be dominant in some environments. Separately, it says that laboratory studies have shown lanthoenzymes to be favored over their calcium-containing counterparts even when calcium is far more abundant. The preference claim comes from laboratory studies, not from environmental omics. [PMID 33035309](https://pubmed.ncbi.nlm.nih.gov/33035309/)

The abstract also says lanthanides are common in rocks but occur at exceedingly low levels in most natural waters, in the picomolar to nanomolar range. Volcanic hot springs are the exception and can reach micromolar concentrations. Bacteria that use lanthanides for growth on simple carbon compounds such as methanol and ethanol grow optimally at micromolar concentrations. The authors say it is highly likely that environmental bacteria have evolved specialized lanthanide sequestration and high-affinity uptake systems. That statement is an inference, not a measured result. They report identifying genes encoding the lanthanide-binding protein lanmodulin in soil metagenomes. They suggest, without testing it in the abstract, that lanmodulin may help cells distinguish calcium from lanthanides. They conclude that more research is needed on microbial adaptations to lanthanide scarcity. [PMID 33035309](https://pubmed.ncbi.nlm.nih.gov/33035309/)

The corpus findings in lanmodulin clade restriction and xoxF co occurrence are partly consistent with this paper and partly extend it. The paper expects lanmodulin to matter in lanthanide-scarce settings, and the abstract reports lanmodulin genes in soil metagenomes. The corpus finds Bakta-validated lanmodulin in 62 genomes representing 10 species, all within Beijerinckiaceae, Acetobacteraceae or Hyphomicrobiaceae. That is a genome-level, taxonomically resolved picture, which the abstract does not give. The corpus therefore adds a clade restriction that the abstract does not address. It also leads the report to conclude that lanmodulin is not a phylogenetically widespread REE handler, but only at the 62-genome resolution. The abstract's soil metagenome finding does not say which taxa carry the genes, so the two are not in direct conflict. They could be compared only by assigning the metagenomic lanmodulin genes to lineages.

The corpus's xoxF co-occurrence result is novel relative to this candidate. Lanmodulin and xoxF co-occur in 49 / 62 = 79.0 % of lanmodulin-positive genomes, just under the pre-registered 80 % threshold, so H3b is not formally supported. The abstract says nothing quantitative about co-occurrence. Its emphasis on lanthanide-dependent methylotrophy fits the report's reading that lanmodulin-without-xoxF genomes may reflect annotation incompleteness or alternative lanthanide handling. That reading is an interpretation, not a tested result.

## Clade restriction

Bakta-validated lanmodulin is detected in 62 genomes representing 10 species. All 62 (62 / 62 = 100 %) fall within Beijerinckiaceae, Acetobacteraceae or Hyphomicrobiaceae, the three families pre-specified in H3. A one-sided binomial test against the 80 % threshold gave p = 9.8 × 10⁻⁷, so H3a is strongly supported. [src: lanthanide_methylotrophy_atlas]

The report says this restriction is unusual for a protein supposedly central to bacterial rare earth element (REE) biology. It concludes that lanmodulin is not a phylogenetically widespread REE handler at the 62-genome resolution. That conclusion is limited to this resolution. The report says its restriction at KBase Data Lakehouse scale tightens the restriction substantially compared with Cotruvo's small-scale survey. [src: lanthanide_methylotrophy_atlas]

### Carriers by taxon

| Taxon | Lanmodulin-carrying genomes |
|---|---|
| [[entities/methylobacterium-extorquens]] | 22 [src: lanthanide_methylotrophy_atlas] |
| uncharacterised Acetobacteraceae genus g__BOG-930 | 12 [src: lanthanide_methylotrophy_atlas] |
| Methylobacterium thiocyanatum | 6 [src: lanthanide_methylotrophy_atlas] |
| Methylobacterium rhodesianum | 6 [src: lanthanide_methylotrophy_atlas] |
| Methylobacterium aminovorans | 4 [src: lanthanide_methylotrophy_atlas] |
| Hyphomicrobium_B | 2 [src: lanthanide_methylotrophy_atlas] |
| Methylocella | 2 [src: lanthanide_methylotrophy_atlas] |

M. extorquens is the dominant carrier. Each of its genomes has one lanmodulin copy, so there is no paralog story. The report proposes a multiple-sequence alignment of representative cluster proteins to test whether the protein has diversified within one operon-defined locus or is invariant across the species. The report also finds 46/209 Methylobacterium genomes with lanmodulin, which it calls consistent with the lanthanide-switch model. [src: lanthanide_methylotrophy_atlas]

## Co-occurrence with xoxF

Co-occurrence from any source is 49 / 62 = 79.0 %, just under the 80 % threshold (one-sided binomial p = 0.65). The report therefore says H3b is not formally supported. [src: lanthanide_methylotrophy_atlas]

The report reads the mismatches in both directions as suggestive. Lanmodulin may have binding or transport roles decoupled from methanol-oxidation operons. Some XoxF-bearing genomes may handle REEs without lanmodulin's small-protein chelation pathway. The 13/62 lanmodulin-without-xoxF genomes may reflect annotation incompleteness or real alternative lanthanide-handling pathways. Lanmodulin can bind REEs without sitting in a lanthanide-MDH operon. [src: lanthanide_methylotrophy_atlas]

## Marker calibration

In the gene_function_ecological_agora report, median order-rank K = 1 for both positive HGT (horizontal gene transfer) UniRefs and negative housekeeping UniRefs. UniRefs are clade-restricted regardless of class. That report recommends calibrating atlas-level criteria against empirical negative-control or housekeeping baselines, not absolute zero. [src: gene_function_ecological_agora] See [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]]. The caulobacter_fur_lipida_loss report likewise recommends calibrating pre-registered fitness-phenotype thresholds against the genome-wide background rate, not a fixed percentage. [src: caulobacter_fur_lipida_loss] See [[concepts/calibration-of-fitness-phenotype-thresholds-against-genome-background]].

## Open Directions

- Compute the clade-restriction rate for housekeeping and other marker families at the same 62-genome resolution. This would show whether 100 % restriction for lanmodulin is unusual against an empirical baseline.
- Repeat the lanmodulin survey on a larger genome set. This would test whether the restriction holds beyond the 62-genome resolution.
- Inspect the 13 lanmodulin-without-xoxF genomes for missed xoxF annotations and other lanthanide-handling genes. This would separate annotation incompleteness from alternative pathways.
- Align representative lanmodulin proteins from the 22 M. extorquens genomes, as the report proposes.
- Recompute the 79.0 % co-occurrence with a baseline-calibrated threshold in place of the fixed 80 %. This would show whether the H3b null result depends on the threshold.
