---
type: "Dataset"
description: "16S OTU profiles across samples, held as arkinlab_microbeatlas."
sources: ["summaries/berdl_data_atlas__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md"]
aliases: ["arkinlab_microbeatlas"]
---
# MicrobeAtlas

MicrobeAtlas holds 16S operational taxonomic unit (OTU) profiles across samples. The KBase Data Lakehouse stores it as `arkinlab_microbeatlas` (see [[entities/kbase-data-lakehouse]]). [src: berdl_data_atlas] Projects use it for prevalence, niche-breadth and co-occurrence work. Its main limits are uneven sampling and coarse habitat categories. [src: microbeatlas_metal_ecology]

## Key facts

- It contains 463,972 16S samples, 98,919 OTUs and 260,831,135 OTU-count rows. [src: berdl_data_atlas]
- The `otu_counts_long`, `otu_metadata` and `sample_metadata` tables supply the OTU profiles. [src: berdl_data_atlas]
- A further table, `enriched_metadata_gee`, was used for the ENIGMA study. [src: genotype_to_phenotype_enigma]
- A cross-project digest describes it as a 464K-sample prevalence and biogeography baseline. [src: discoveries]
- The comprehensive_metal_ecology report cites `sample_metadata` for pH, temperature and biome confounder checks. [src: comprehensive_metal_ecology]
- The microbeatlas_metal_ecology report uses `otu_metadata`, `otu_counts_long` and `sample_metadata` for niche breadth and taxonomy. [src: microbeatlas_metal_ecology]
- The comprehensive_metal_ecology report's `data/genus_trait_table.csv` holds Levins' niche breadth per genus from MicrobeAtlas, in 2,851 rows. [src: comprehensive_metal_ecology]

## Uses in projects

### Niche breadth and metal resistance

The metal-ecology reports compute niche breadth from MicrobeAtlas habitat categories. See [[entities/levins-niche-breadth]] and [[concepts/metal-resistance-repertoire-breadth-and-ecological-niche-breadth]].

- One report computed Levins' B_std from MicrobeAtlas Env_Level_1 habitat categories, not soil chemistry. This keeps the niche-breadth and metal-concentration axes independent. [src: comprehensive_metal_ecology]
- The microbeatlas_metal_ecology report joined 6,789 sequenced GTDB species from a pangenome database with 98,919 OTUs × 463,972 samples. [src: microbeatlas_metal_ecology]
- That report claims the first global-scale, phylogenetically controlled link between genus-level metal type diversity and niche breadth. [src: microbeatlas_metal_ecology]
- Its abundance filter estimates mean relative abundance as total_counts / (n_detected_samples × mean_library_size). Mean library size is 87,595 reads/sample across 463,972 samples. [src: microbeatlas_metal_ecology]
- OTUs below 0.01% mean relative abundance were excluded. This removed 66% of OTUs and left 33,676 OTUs (34%). [src: microbeatlas_metal_ecology]
- In a stricter prevalence analysis, 10,433 OTUs passed the ≥5% threshold, against 98,919 originally. [src: microbeatlas_metal_ecology]
- The OTU × sample matrix for Levins' calculation is also listed as coming via MicrobeAtlas from [[entities/kescience-mgnify]]. [src: comprehensive_metal_ecology]

### Robustness checks

The comprehensive_metal_ecology report found the primary association unchanged when it restricted genera by MicrobeAtlas sample count. This indicates that sparse detection does not drive the result. [src: comprehensive_metal_ecology] See [[concepts/robustness-and-replication-of-niche-breadth-associations]]. The rows below come from phylogenetic generalized least squares (PGLS) on the primary bacterial model.

- At ≥10 samples: n = 1,572 genera, β = −0.021, standard error (SE) 0.00368, p = 1.38×10⁻⁸. [src: comprehensive_metal_ecology]
- At ≥20 samples: n = 1,570 genera, β = −0.021, SE 0.00368, p = 1.69×10⁻⁸. [src: comprehensive_metal_ecology]
- At ≥50 samples: n = 1,559 genera, β = −0.021, SE 0.00370, p = 2.22×10⁻⁸. [src: comprehensive_metal_ecology]

In the microbeatlas_metal_ecology report, each of 13 environment categories was excluded in turn. Prevalences were row-normalised over the remaining 12 environments, B_std was recomputed with J=12, and PGLS was rerun. [src: microbeatlas_metal_ecology]

- Excluding aquatic gave the weakest model. Aquatic is the most heterogeneous and over-represented category, with 40,353 OTUs and 40.8% of the dataset. β fell from +0.021 to +0.0085 (−59%) but stayed significant (p = 0.031). [src: microbeatlas_metal_ecology]
- Excluding any of the 3 least-sampled environments gave β = +0.012, +0.013 and +0.010, all p < 0.008. Those environments are flower (898 OTUs, 0.9%), leaf (1,298 OTUs, 1.3%) and plant (2,647 OTUs, 2.7%). [src: microbeatlas_metal_ecology]

### Co-occurrence

The comprehensive_metal_ecology report built exploratory co-occurrence networks in MicrobeAtlas. The networks held 3,149–3,389 genera and used hypergeometric tests (Veech 2013, false discovery rate (FDR) < 5%) with phi coefficients. The strata were all samples (n = 462,716), environmental samples (n = 382,483) and soil samples (n = 162,022). [src: comprehensive_metal_ecology] See [[concepts/co-occurrence-network-structure-and-metal-tolerance-guilds]].

### Groundwater validation

The microbeatlas_metal_ecology report validated its core finding on 1,624 groundwater samples (Env_Level_2 = "groundwater"). It queried OTU × sample counts through the REST API (representational state transfer, application programming interface). The query joined `otu_counts_long` and `sample_metadata`. [src: microbeatlas_metal_ecology] See [[concepts/field-validation-of-metal-diversity-genera-in-contaminated-groundwater]].

### ENIGMA genera

The genotype_to_phenotype_enigma report describes the dataset as 464K samples and 260M OTU counts. All 14 ENIGMA genera were detected in 4,086–288,686 of 464,000 samples. Caulobacter was the most widespread (289K samples), followed by Rhodanobacter (228K) and Pseudomonas (206K). [src: genotype_to_phenotype_enigma] See [[entities/rhodanobacter]] and [[entities/pseudomonas]].

Across 464K global 16S samples, Cluster B environments averaged pH 5.4. That is 1.35 units more acidic than Cluster A's 6.8. Cluster B environments were also 6.9 degrees C warmer. [src: genotype_to_phenotype_enigma]

## Limitations

- Genera detected in fewer samples may have less reliable niche-breadth estimates. [src: comprehensive_metal_ecology]
- Levins' B_std from 16S OTUs may carry noise from coarse OTU–genus matching and MicrobeAtlas annotations. [src: comprehensive_metal_ecology]
- Detection across 13 environment categories confounds habitat use with sampling intensity, V3–V4 or V4 primer bias, and uneven SRA/ENA contributions. [src: microbeatlas_metal_ecology]
- Dense sampling of soil, marine and plant environments can inflate apparent niche breadth relative to deep subsurface, brine and ice taxa. [src: microbeatlas_metal_ecology]
- The 13 broad categories lump heterogeneous habitats. "Aquatic" combines marine, freshwater, estuarine, hydrothermal vent and pond environments. [src: microbeatlas_metal_ecology]
- MicrobeAtlas offers no finer classification, so within-category heterogeneity cannot be tested. Testing it would need niche breadth recomputed with a revised taxonomy. [src: microbeatlas_metal_ecology]

## Sources

See [[summaries/berdl_data_atlas__REPORT]], [[summaries/comprehensive_metal_ecology__REPORT]], [[summaries/microbeatlas_metal_ecology__REPORT]], [[summaries/genotype_to_phenotype_enigma__REPORT]] and [[summaries/discoveries]].
