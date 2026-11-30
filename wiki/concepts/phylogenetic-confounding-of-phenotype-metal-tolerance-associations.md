---
type: "Concept"
description: "Whether classical microbiology phenotypes (Gram stain, urease, catalase, oxygen tolerance) predict metal tolerance independently of taxonomy, including Simpson's-paradox reversals within taxonomic classes; stops at the BacDive/Metal Fitness Atlas comparison."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/discoveries.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Phylogenetic confounding of phenotype–metal tolerance associations

Classical microbiology phenotypes (Gram stain, urease, catalase, oxygen tolerance) do correlate with metal tolerance scores in BacDive. Once taxonomy is in the model, they add nothing. Within classes, the catalase association reverses sign, which is a Simpson's paradox. The urease association disappears or is zero within other classes. Gram stain cannot be tested within classes. [src: bacdive_phenotype_metal_tolerance] See also [[concepts/genome-encoded-metal-resistance-repertoire-versus-phenotype-as-predictor-of-metal-tolerance]] and [[entities/bacdive]].

## Literature Context

None of the retrieved papers tests whether classical phenotypes such as Gram stain, urease or catalase predict metal tolerance after taxonomy is controlled. The candidates are genome-centred studies of individual taxa or isolates. They are indirect context only, and they neither confirm nor contradict the BacDive result.

Several papers show that metal-tolerance determinants are often carried by mobile or accessory elements. In Teesta River *Pseudomonas* and *Serratia* isolates, phylogenetic incongruency and GC-composition analysis of PIB-type metal-tolerance genes suggested that some isolates had acquired resistance by horizontal gene transfer [PMID 37227565](https://pubmed.ncbi.nlm.nih.gov/37227565/). The study was of selected isolates and gave no estimate of how much taxonomy explains. A comparative analysis of 512 plasmids from 282 strains of 51 Lactobacillaceae species found that metal ion transport and stress-tolerance genes were significantly enriched on plasmids of nomadic and free-living species, compared with vertebrate-adapted species [PMID 33166245](https://pubmed.ncbi.nlm.nih.gov/33166245/). Metal tolerance genes were also predicted in all 90 genomes of F4- and F18-positive enterotoxigenic *E. coli* from pigs, where copper showed the highest diversity [PMID 32948526](https://pubmed.ncbi.nlm.nih.gov/32948526/). Genomic work on *Blastococcus*, a stone-dwelling Actinomycete genus, reported heavy metal resistance. It also found no correlation between ecological or plant-growth-promoting traits and isolation source, and the authors say the findings still need wet-lab validation [PMID 39833680](https://pubmed.ncbi.nlm.nih.gov/39833680/). A *Klebsiella pneumoniae* study reported that resistance-conferring TetA variants reduced tolerance to cadmium and H2O2, a fitness cost [PMID 41467803](https://pubmed.ncbi.nlm.nih.gov/41467803/).

These papers fit a hypothesis that metal tolerance depends on a lineage's gene repertoire and its accessory gene flow, not on a single phenotype. That reading is compatible with the corpus finding that taxonomy alone explains 35.4% of metal-tolerance variance while phenotype alone explains 16.3%. It is also compatible with the genome-versus-phenotype framing in [[concepts/genome-encoded-metal-resistance-repertoire-versus-phenotype-as-predictor-of-metal-tolerance]]. The accessory and plasmid-borne evidence points to a possible caveat. If metal genes move between lineages, class-level taxonomy may not capture all of the genetic signal. The corpus does not test this, because it uses class stratification and not phylogenetic comparative methods.

The corpus claims are otherwise not addressed by these candidates. The Simpson's-paradox reversals for urease, which is driven by Actinomycetes (d = -0.59), and for catalase within classes, the Gram-stain confounding with the Actinomycete versus Proteobacteria contrast, and the lack of added predictive value from phenotype (delta R² = -0.009) have no direct counterpart in this set, so they stay novel relative to it. Settling them still needs the phylogenetic generalized least squares or phylogeny-blocked analyses listed under Open Directions.

## Univariate associations

Seven phenotype features pass false discovery rate (FDR) correction at q < 0.05. Gram stain is the largest effect: Gram-negative species score higher than Gram-positive (Cohen's d = -0.61, p < 1e-60, n = 3,272 species). [src: bacdive_phenotype_metal_tolerance] The tested features were:
- Gram stain (+): d = -0.610, n = 3,272, FDR q = 4.0e-60. [src: bacdive_phenotype_metal_tolerance]
- Oxidase (+): d = +0.530, n = 1,799, FDR q = 1.3e-24. [src: bacdive_phenotype_metal_tolerance]
- Motility: d = +0.345, n = 3,138, FDR q = 7.2e-23. [src: bacdive_phenotype_metal_tolerance]
- Urease (+): d = -0.175, n = 3,035, FDR q = 9.1e-06. [src: bacdive_phenotype_metal_tolerance]
- Enzyme breadth: rho = -0.058, n = 3,746, FDR q = 8.2e-04. [src: bacdive_phenotype_metal_tolerance]
- Nitrate reduction: d = +0.100, n = 3,088, FDR q = 7.4e-03. [src: bacdive_phenotype_metal_tolerance]
- Catalase (+): d = +0.104, n = 2,930, FDR q = 4.1e-02. [src: bacdive_phenotype_metal_tolerance]

The report treats the Gram-negative outer membrane as a plausible permeability barrier to metal cations. It calls the association mechanistically plausible but statistically confounded with phylogeny. [src: bacdive_phenotype_metal_tolerance]

## Taxonomy absorbs the phenotype signal

Taxonomy alone (phylum/class/order) explains 35.4% of metal-tolerance variance. Phenotype alone explains 16.3%. The combination gives R² = 34.5%, slightly worse than taxonomy alone. The model table agrees: phenotype only has R² = 0.163 with 13 features, taxonomy only 0.354 with 3 features, and both 0.345 with 16 features (n = 3,994). Adding phenotypes lowers predictive power slightly (delta R² = -0.009). The report reads phenotypes as noisier taxonomy proxies, not independent predictors. The report concludes the phenotype signal is entirely captured by phylogenetic structure. [src: bacdive_phenotype_metal_tolerance] The central discoveries digest repeats this result. [src: discoveries]

The report proposes PGLS (phylogenetic generalized least squares) or phylogenetic PCA (principal component analysis) to formally remove phylogenetic signal before testing phenotype–metal associations. It cites outside work for the same pattern. Goberna & Verdú (2016) showed by meta-analysis that bacterial trait–environment associations routinely reflect shared ancestry. Van Assche & Álvarez (2017) found phylogenetic signal up to λ = 0.98 for chemical sensitivity traits in *Acinetobacter*. [src: bacdive_phenotype_metal_tolerance]

## Within-class reversals and null effects

### Urease

Urease-positive species have lower metal tolerance (d = -0.18, p < 1e-5). This is opposite to the prediction that nickel-import machinery would confer nickel tolerance. The effect is driven by Actinomycetes (d = -0.59, p < 1e-16), where urease-positive species form a distinct low-metal-score subgroup. [src: bacdive_phenotype_metal_tolerance] The discoveries digest gives the same account. [src: discoveries] Within Gammaproteobacteria (d = +0.08, ns) and Bacilli (d = +0.06, ns) the effect disappears. The report states that it is zero within other classes, and that the pangenome-scale urease effect is near zero in Gammaproteobacteria. It says this is not a true paradox: urease positivity tracks Actinomycetes and other lineages with fewer metal resistance genes. [src: bacdive_phenotype_metal_tolerance] See [[entities/urease]].

### Catalase

Overall, catalase-positive species score slightly higher (d = +0.10), marginally supporting the hypothesis that catalase confers tolerance of Cu, Cr and Fe. [src: bacdive_phenotype_metal_tolerance] Within major classes the sign reverses, and catalase-negative species score higher. The class-level values are:
- Actinomycetes: d = -0.62, p < 1e-5. [src: bacdive_phenotype_metal_tolerance]
- Gammaproteobacteria: d = -0.49, p = 0.004. [src: bacdive_phenotype_metal_tolerance]
- Betaproteobacteria: d = -0.51, p = 0.006. [src: bacdive_phenotype_metal_tolerance]

The report calls the overall positive effect a between-class composition artifact, a Simpson's paradox pattern like urease. [src: bacdive_phenotype_metal_tolerance]

### Gram stain

Gram stain cannot be tested within classes. The signal is almost entirely between lineages, Gram-positive Actinomycetes against Gram-negative Proteobacteria. The matched data contain no Gram-positive Proteobacteria and no Gram-negative Actinomycetes. The report calls the Gram-negative advantage real but indistinguishable from "being a Proteobacterium". [src: bacdive_phenotype_metal_tolerance]

## Comparison with the BacDive/Metal Fitness Atlas validation

A separate phylum-stratified check is read as showing a signal beyond phylogeny, at least in the two most-sampled phyla. [src: bacdive_metal_validation] That check compares contamination with environmental isolates, so it tests the tolerance score, not phenotypes. The deltas are nonsignificant in both phyla:
- Bacillota: 19 versus 492 isolates, delta -0.012, p = 0.285. [src: bacdive_metal_validation]
- Bacteroidota: 5 versus 156 isolates, delta -0.008, p = 0.456. [src: bacdive_metal_validation]

Metal-utilization phenotypes were inconclusive, with only 24 matched records. [src: bacdive_metal_validation] BacDive validation at Fitness Browser (FB) organism scale (n = 26) lacks the power of the [[entities/metal-fitness-atlas]] at pangenome scale (42K strains). [src: metal_cross_resistance] The atlas itself has a related caveat: multiple *Pseudomonas fluorescens* strains inflate apparent cross-species conservation through phylogenetic non-independence. [src: metal_fitness_atlas]

## Tensions

- The phenotype report says the phenotype signal is entirely phylogenetic. [src: bacdive_phenotype_metal_tolerance] The validation report says the metal tolerance score carries adaptation signal beyond phylogeny in two phyla. [src: bacdive_metal_validation] The latter tests the score, not phenotypes, and its within-phylum deltas are nonsignificant. [src: bacdive_metal_validation]

## Related caveats elsewhere

Another report did not compute full phylogenetic independent contrasts. [src: pathway_capability_dependency] A third found that phylogenetically controlled odds ratios (OR) attenuate but a substantial ecological signal persists. [src: plant_microbiome_ecotypes] See [[concepts/phylogenetic-confounding-of-gene-co-occurrence]].

## Open Directions

- Fit phylogenetic generalized least squares (PGLS) or phylogenetic PCA to test phenotype–metal associations with phylogeny removed. This would replace class-stratified checks with a formal test.
- Profile per-metal fitness of urease-positive and urease-negative bacteria within one class, ideally Gammaproteobacteria. This would test nickel-specific tolerance.
- Expand matched metal-utilization phenotypes beyond 24 records, to allow a real validation.
- Use lineages where Gram stain varies within class, to separate Gram stain from taxonomy.
