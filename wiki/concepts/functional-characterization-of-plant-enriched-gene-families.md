---
type: "Concept"
description: "What the orthologous groups enriched in plant-associated species do, whether they are dark or characterized, and which mechanistic hypotheses they suggest."
sources: ["summaries/discoveries.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Functional characterization of plant-enriched gene families

Orthologous groups (OGs) enriched in plant-associated bacterial species are mostly characterized, not dark. The main evidence is one report, plant_microbiome_ecotypes, which found 50 such OGs after phylogenetic control. Their annotated functions point to metabolic competitiveness in the rhizosphere, but the report proposes no mechanism for them, so the mechanistic readings below are hypotheses. [src: discoveries, plant_microbiome_ecotypes]

## Literature Context

The candidate papers show that bacterial and fungal genes linked to plant association are often individually characterized in function but not in their plant-specific role. A transcriptome-guided study of a rhizosphere Pseudomonas found genes upregulated during root colonization and more abundant in rhizosphere communities than in bulk soils. Many had not previously been linked to plant–bacteria interactions, and some were more prevalent in plant-associated Pseudomonas genomes than in genomes from other environments [PMID 41345977](https://pubmed.ncbi.nlm.nih.gov/41345977/). A knockout of one of them, a yafL homolog encoding an NlpC/P60 family cysteine peptidase, affected root architecture and plant growth, which is functional validation for a gene of known biochemical class [PMID 41345977](https://pubmed.ncbi.nlm.nih.gov/41345977/). In the Arabidopsis root mycobiome, comparative genomics of 41 fungal isolates against 79 other plant-associated fungi identified 84 gene families associated with endophytism, including plant cell wall-degrading enzyme families (GH10, AA9) [PMID 34893598](https://pubmed.ncbi.nlm.nih.gov/34893598/). Metagenomic work on Brazilian campos rupestres plant microbiomes reported enrichment of genes for organic compound intake and for phosphorus and nitrogen turnover [PMID 36536072](https://pubmed.ncbi.nlm.nih.gov/36536072/). Other genomic studies emphasize colonization and competition traits: motility and biofilm genes in Allorhizobium vitis [PMID 41825396](https://pubmed.ncbi.nlm.nih.gov/41825396/), and biofilm regulators (wspC, rpoE, fliD) in Pseudomonas argentinensis SA190, whose mutants were differentially compromised in colonization [PMID 41310433](https://pubmed.ncbi.nlm.nih.gov/41310433/).

The corpus's central finding is that the 50 phylogenetically controlled ortholog groups are well characterized, not dark, with 50/50 eggNOG and InterProScan coverage. This is consistent with the Pseudomonas and fungal studies, where plant-associated enrichment fell on genes with recognizable biochemical classes such as peptidases, glycoside hydrolases and metabolic enzymes. It sits in partial tension with the framing of uncharacterized genes in [PMID 41345977](https://pubmed.ncbi.nlm.nih.gov/41345977/). The corpus does cite that line of work, but its own set is mostly annotated, although 19/50 OGs fall in COG category S (unknown function). The tension is partial because the Pseudomonas study used expression during colonization, while the corpus used phylum-level logistic regression across species.

The corpus's interpretation is metabolic competitiveness in the rhizosphere, with high-affinity oxidases, Fe-S biogenesis and ion transport. This is a hypothesis, and it is broadly compatible with nutrient-turnover enrichment in [PMID 36536072](https://pubmed.ncbi.nlm.nih.gov/36536072/) and with siderophore and iron-sequestration traits in [PMID 41825396](https://pubmed.ncbi.nlm.nih.gov/41825396/). None of the candidates directly tests the cbb3-oxidase or microaerobic-adaptation proposal, so that part is novel and untested here. The corpus extends the literature by providing a cross-species, phylogeny-aware enrichment list. Unlike the knockout validation in [PMID 41345977](https://pubmed.ncbi.nlm.nih.gov/41345977/), it offers no mutant evidence, and its mechanisms remain unproposed pending structural prediction or experimental work.

## The enriched set

After phylogenetic control, 50 novel eggNOG ortholog groups distinguish plant-associated from non-plant species. [src: discoveries] The report did this with phylum-level logistic regression, and all 50 stayed significant (all p<0.05, OR>1). [src: plant_microbiome_ecotypes] OR means odds ratio. The report calls these candidate gene families for plant–microbe interaction that shared ancestry does not confound. [src: discoveries, plant_microbiome_ecotypes] It later reframed its "novel OGs" wording as "enriched gene families", because "novel" overstated the case. [src: plant_microbiome_ecotypes]

Top hits in NB03 (the report's third notebook) were COG3569 (OR=8.92), COG1764 (OR=9.29), COG5343 (OR=7.74), COG0654 (OR=12.66) and COG1845 (OR=14.47). Controlling for 28 phyla attenuated the odds ratios, for example COG3569 from 8.92 to 6.01. [src: plant_microbiome_ecotypes] The discoveries digest gives COG3569 as the top hit at OR=6.01 phylo-controlled. [src: discoveries] See [[entities/cog3569]].

Two further checks supported the set. In NB14, all 50 OGs kept positive plant-association coefficients when genome size was a covariate. A per-species phylum plus genome-size regression kept 48/50 at q<0.05. [src: plant_microbiome_ecotypes] For the wider issue, see [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

## Dark or characterized?

The enriched OGs are not dark. NB09 annotated all 50 with eggNOG descriptions, InterProScan domain hits, GO terms and MetaCyc pathways. Coverage was 50/50 for eggNOG descriptions and 50/50 for InterProScan domains. GO terms covered 48/50 (699 unique), and MetaCyc pathways covered 39/50. None were hypothetical proteins. [src: plant_microbiome_ecotypes]

The 1,206,652 gene clusters carrying these OGs span 14,329–16,166 species per OG. [src: plant_microbiome_ecotypes]

COG categories split as follows:

- S, unknown function: 19/50 (38%). [src: plant_microbiome_ecotypes]
- C, energy production: 7/50 (14%). [src: plant_microbiome_ecotypes]
- P, inorganic ion transport: 6/50 (12%). [src: plant_microbiome_ecotypes]
- G, carbohydrate metabolism: 4/50 (8%). [src: plant_microbiome_ecotypes]
- Q, secondary metabolite biosynthesis: 3/50 (6%). [src: plant_microbiome_ecotypes]

The 19 category-S OGs have characterized domains but no clear plant-interaction mechanism. The report names them as candidates for experimental characterization. [src: plant_microbiome_ecotypes] See [[entities/clusters-of-orthologous-groups-functional-categories]].

## Mechanistic hypotheses

The report reads the dominant themes (electron transport, iron-sulfur biosynthesis, ion transport) as support for rhizosphere metabolic competitiveness rather than plant-specific signaling. [src: plant_microbiome_ecotypes]

- **Electron transport.** Seven OGs fall here, including cytochrome c oxidase subunits, NADH dehydrogenase COG0649 and ubiquinol-cytochrome c reductase COG0723. [src: plant_microbiome_ecotypes] COG1845/ctaE has OR=14.5 and occurs in 93.2% of plant versus 48.7% of non-plant species. COG0843/ctaD has OR=13.7. [src: plant_microbiome_ecotypes] The report describes cbb3-type terminal oxidases as enabling respiration in microaerobic root nodules and xylem. [src: plant_microbiome_ecotypes] It sees this as consistent with Preisig et al. (1996). [src: plant_microbiome_ecotypes] It suggests that microaerobic adaptation is a key niche axis. [src: plant_microbiome_ecotypes] To test this, it proposes measuring oxygen tolerance ranges in plant-associated versus non-plant strains. [src: plant_microbiome_ecotypes]
- **Iron-sulfur clusters.** COG0316/iscA occurs in 94.3% of plant species. [src: plant_microbiome_ecotypes] The report says these clusters are cofactors for nitrogenase, respiratory complexes and oxidative stress defense. [src: plant_microbiome_ecotypes] It cites Fuangthong et al. (2015) for a link between IscR-mediated Fe-S regulation and both pathogenicity and oxidative stress resistance in plant-associated bacteria. [src: plant_microbiome_ecotypes] See [[entities/iron-sulfur-cluster-biogenesis]].
- **Ion transport.** Six OGs (12%) are consistent with the nutrient-acquisition demands of rhizosphere colonization. [src: plant_microbiome_ecotypes]
- **External context.** The report treats the 50 OGs as candidates for previously unrecognized plant-interaction functions, even though the OGs themselves are annotated. [src: plant_microbiome_ecotypes] It cites Saati-Santamaria et al. (2025), who found numerous uncharacterized genes upregulated during root colonization. [src: plant_microbiome_ecotypes] It also cites Zhou et al. (2025), who reported that >99% of phyllosphere antimicrobial peptides were previously uncharacterized. [src: plant_microbiome_ecotypes]
- **Cross-reference.** Eight KEGG modules from the novel OGs are present in MGnify rhizosphere species. [src: plant_microbiome_ecotypes]
- **Proposed structural work.** For COG3569, COG1845, COG0843 and COG0316, the report proposes AlphaFold structure prediction or pathway-database cross-referencing to generate testable plant-interaction mechanisms. [src: plant_microbiome_ecotypes]

## Related host-association signals

Other reports show the same lab-to-niche pattern in dark genes. *P. syringae* dark genes with in-planta or stress phenotypes are enriched in plant-associated genomes, consistent with their lab phenotypes. *P. putida* dark genes with stress or nitrogen phenotypes are enriched in clinical isolates, which suggests host-associated niche adaptation. [src: functional_dark_matter] See [[entities/pseudomonas-syringae-b728a]].

## Caveats

- The OGs have annotated function but lack mechanism-level proposals. [src: plant_microbiome_ecotypes]
- Biome enrichments in another report show statistical association, not causal mechanisms. [src: gene_function_ecological_agora]
- Gene-name-only detection of plant growth promoting (PGP) genes misses genes annotated only by product description or variant names. This particularly affects less-characterized PGP genes. [src: pgp_pangenome_ecology]

## Open Directions

- Predict structures with AlphaFold, or cross-reference pathway databases, for COG3569, COG1845, COG0843 and COG0316, as the report proposes. [src: plant_microbiome_ecotypes]
- Measure oxygen tolerance ranges in plant-associated versus non-plant strains to test the microaerobic-adaptation hypothesis. [src: plant_microbiome_ecotypes]
- Prioritize the 19 category-S OGs for experimental characterization, for example by mutant fitness assays in plant-associated strains. [src: plant_microbiome_ecotypes]
- Re-run the enrichment with product-description-aware gene detection. This would test whether annotation gaps hide further plant-enriched families. [src: pgp_pangenome_ecology]
