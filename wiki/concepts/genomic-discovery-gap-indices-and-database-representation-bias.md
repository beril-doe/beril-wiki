---
type: "Concept"
description: "Covers how to quantify which biomes and environments are under-represented in public genome databases using indices such as GDI, including the index's construction caveats and sampling-bias checks; stops at specific biome ranking."
sources: ["summaries/cazyme_pangenome_ecology__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/ecotype_env_reanalysis__REPORT.md", "summaries/env_embedding_explorer__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/metal_resistance_global_biogeography__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/soil_frontier_genomics__REPORT.md"]
---
# Genomic discovery gap indices and database representation bias

This page covers how to quantify which biomes and environments are under-represented in public genome databases, using indices such as the Genomic Discovery Index (GDI). The main evidence is one report, soil_frontier_genomics, which defines GDI and also lists serious limits on it. Other reports supply sampling-bias checks. The GDI is a single-project index with no published precedent, so its values are best read as exploratory. [src: soil_frontier_genomics]

## Literature Context

The single candidate paper does not address genomic discovery gap indices directly. It is relevant to one assumption underneath them. Any index built from environmental sequencing, including the Genomic Discovery Index (GDI) in [[summaries/soil_frontier_genomics__REPORT]], assumes that the sequenced DNA represents the community in the sample. That assumption deserves scrutiny.

[PMID 21183646](https://pubmed.ncbi.nlm.nih.gov/21183646/) is an abstract-only report on soil metagenome access. It notes that soil microbial communities contain the highest level of prokaryotic diversity of any environment. It also states that extraction methods do not provide a uniform and unbiased subsample of metagenomic DNA, so accurate species distributions cannot be determined. According to the authors, any such bias propagates errors into estimates of overall microbial diversity and may exclude some microbial classes from study. They fractionated metagenomic DNA by vertical soil sampling, density gradients (cell separation), cell lysis stringency and DNA fragment size. Each fraction had a unique genetic diversity, with different predominant and rare species, judged by ribosomal intergenic spacer analysis (RISA) fingerprinting and phylochips. Combining fractions gave access to a more genetically diverse proportion of the metagenome, a gain of more than 80% over the best single extraction method. The authors stress that extracted DNA pools differ from the currently inaccessible complete soil metagenome. This is a methods study of soil DNA recovery. It says nothing about public genome databases or spatial bins.

The corpus's caveats sit consistently with this paper. The report concedes that GDI may be dominated by its OTU richness term and that its pH pattern may reflect sampling effort. The extraction-bias finding adds a third possible source of distortion that the report does not list: richness and completeness estimates depend on how DNA was recovered. Uneven recovery could distort both terms of the index. This extends the report's list of checks, but only as a hypothesis. The paper does not show that extraction bias affects GDI, and the abstract gives no data on the soils behind the report's 1° bins.

The literature here neither supports nor contradicts the report's central claims. These include the +0.8 pH unit gap, the near-tie between Forest GDI (902.36) and Cropland GDI (890.82), and the novelty of the index. The report's call for rarefaction and bootstrap confidence intervals remains untested against this evidence. Its self-described novelty, with no published precedent, is not contradicted by the candidate paper. Testing GDI's robustness to extraction method would be a sensible further open direction.

## How the GDI is built

The report defines GDI as OTU richness divided by (mean genome completeness + 1), computed at 1° spatial bins. Here OTU means operational taxonomic unit. The report calls this a novel index without published precedent. [src: soil_frontier_genomics] See also [[summaries/soil_frontier_genomics__REPORT]].

## Soil values from the report

Forest soils (GDI 902.36) and cropland soils (890.82) are among the highest-GDI genomic-frontier biomes. The report recommends describing them as jointly the highest-GDI biomes, with no ranked ordering. Grassland (503.42) and wetland (525.13) have lower GDI and are described as relatively well-mapped. The report concludes that forest and cropland soils are diverse but poorly represented at the genomic level. It says this matters for any functional inference drawn from genome reference databases in those biomes. [src: soil_frontier_genomics]

Frontier areas (GDI > 1000) have mean pH 6.74, against 5.94 in mapped areas. The report reads this +0.8 pH unit gap as systematic under-sampling of alkaline soil microbiomes in public genomic databases. [src: soil_frontier_genomics]

## Construction caveats

- With zero genomes, completeness is 0 and the denominator is 1, so the formula still gives a GDI of 902. [src: soil_frontier_genomics]
- GDI mixes sampling gap with OTU richness. The richness term alone could dominate it. [src: soil_frontier_genomics]
- The report suggests that reporting richness and completeness separately, as a 2D scatter, would be more interpretable than a scalar index. [src: soil_frontier_genomics]
- Forest (902.36) and cropland (890.82) differ by 1.3%. Without bootstrap CIs (confidence intervals), the report considers them not meaningfully distinguishable. [src: soil_frontier_genomics]
- The pH result needs a reverse-causality check. Alkaline soils may have fewer database genomes because fewer samples from those pH ranges were ever sequenced. That would be a sampling-effort effect, not harder assembly or less-studied microbes. [src: soil_frontier_genomics]

Four checks remain pending in the report: rarefaction-corrected GDI with uniform 16S sequencing depth before the richness calculation, bootstrap 95% CIs on biome-level GDI rankings (which need a raw-data rerun), control of the pH discovery bias for the number of 16S samples per pH bin, and reporting Forest versus Cropland GDI with uncertainty before claiming a ranked ordering. Controlling for 16S sample number in each pH bin before computing GDI would distinguish true assembly or annotation gaps from sampling gaps. [src: soil_frontier_genomics]

## Sampling-bias checks used elsewhere

Clinical and pathogen skew is a known database bias. One report cites Saha et al., 2023 for public genome databases being heavily skewed toward pathogens and clinical isolates. The same report says the clinical bias had not been quantified for satellite-derived environmental embeddings. It attributes the bias to NCBI's pathogen-sequencing focus and to the good geographic metadata of clinical isolates. [src: env_embedding_explorer] A reanalysis found that this bias, while real and significant for embedding-based analyses, does not confound the ecotype environment–gene content relationship. [src: ecotype_env_reanalysis] See [[concepts/clinical-sampling-bias-in-environment-embedding-analyses]] and [[concepts/clinical-and-human-associated-sampling-bias-in-genome-collections]].

Biome composition is also uneven within datasets. Soil (34%) and marine (23%) genomes dominate the bacterial CAZyme (carbohydrate-active enzyme) dataset. [src: cazyme_pangenome_ecology] Another dataset has 57K clinical genomes against 384 plant_microbiome genomes. [src: gc_ecotype_ecology] Within biomes, isolate and MAG (metagenome assembled genomes) types show no significant difference in total CAZyme counts (all Cohen's d < 0.21). The report treats this as showing that MAG incompleteness does not drive its biome patterns. [src: cazyme_pangenome_ecology] See [[concepts/genome-type-and-sampling-bias-in-metagenome-assembled-genome-surveys]].

Genome count is a further confounder. Species with more sequenced genomes are more likely to show pathway variation and more ecotypes. Partial correlations controlling for genome count mitigate this but do not fully eliminate it. [src: pathway_capability_dependency]

Environmental over-representation can bias associations. In one report, aquatic environments make up 40.8% of OTUs and are a potential source of downward bias when included. Excluding aquatic weakens β (+0.0085 vs +0.021). The report reads this as aquatic OTUs contributing disproportionately to the association. [src: microbeatlas_metal_ecology] Independent niche metrics from EMP (Earth Microbiome Project) and MicrobeAtlas co-vary significantly. The report takes this to mean MicrobeAtlas captures genuine ecological breadth, not idiosyncratic database bias. [src: comprehensive_metal_ecology]

Taxonomic and culture bias also shape representation. The report proposes GTDB culture-mining bias as the most parsimonious explanation for a reversed NEON soil novelty pattern. It points to the mature representation of groups such as Acidobacteriota and Verrucomicrobia, which have had decades of cultivation effort. [src: neon_mag_functional_discovery] In subsurface genomics, about 40% Patescibacteria in MAGs against near-zero in cultured collections is called the single largest taxonomic bias in cultivation-based work. [src: oak_ridge_cultivation_gap] See [[concepts/lineage-novelty-and-reference-database-culture-bias-across-environmental-gradients]].

One question stays open. A report on metal resistance biogeography says which biomes are most underrepresented is a key open question. [src: metal_resistance_global_biogeography]

## Open Directions

- Compute bootstrap 95% CIs on biome-level GDI. This needs a raw-data rerun, and it would show whether Forest and Cropland can be ranked.
- Recompute GDI with rarefaction to a uniform 16S sequencing depth before the richness step. This would test whether richness alone drives the index.
- Control for the number of 16S samples per pH bin, then recompute GDI and the pH gap. This would separate assembly or annotation gaps from sampling-effort gaps.
- Report richness and completeness as a 2D scatter by biome and compare it with the scalar ranking. This would show which biomes the zero-genome behaviour of GDI misplaces.
- Apply a completeness-aware index to other biomes (marine, aquatic, subsurface). This could answer which biomes are most underrepresented.
