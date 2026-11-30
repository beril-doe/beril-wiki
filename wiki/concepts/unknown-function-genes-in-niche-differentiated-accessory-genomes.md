---
type: "Concept"
description: "The large share of ecotype differentiation attributable to COG S (unknown function) genes and annotation gaps in niche-specific genes."
sources: ["summaries/alphafold_msa_annotation__REPORT.md", "summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Unknown-function genes in niche-differentiated accessory genomes

Unknown-function genes (clusters of orthologous groups, COG, category S) make up a large share of ecotype differentiation across 12 species. The effects are statistically significant but small. [src: ecotype_functional_differentiation] Other reports tie the unannotated fraction to accessory genes. [src: alphafold_msa_annotation]

## Literature Context

Several candidate papers place ecological differentiation within bacterial species in gene content. In *Streptomyces albidoflavus*, a genome-wide association study (GWAS) found variants associated with free-living or insect-associated habitats in both the accessory and core genomes. The authors describe these variants as having annotated or confirmed functions, and they conclude that ecological adaptation promotes genetic differentiation [PMID 30658977](https://pubmed.ncbi.nlm.nih.gov/30658977/). In *Micrococcus luteus* (66 genomes), GWAS found that mammal-associated strains from different lineages shared genes relevant to a host-associated lifestyle [PMID 33602135](https://pubmed.ncbi.nlm.nih.gov/33602135/). In *Prochlorococcus* HLII (31 strains), subclades with different core and accessory genes occupied different temperature and depth ranges [PMID 35285694](https://pubmed.ncbi.nlm.nih.gov/35285694/). In the Roseobacter lineage (32 genomes), the environment of origin explained the distribution of some individual genes and pathways but gave weak prediction of overall genome content. Trophic strategy was the strongest predictor, and no single framework was robust [PMID 20072162](https://pubmed.ncbi.nlm.nih.gov/20072162/). These abstracts do not say how much of the differentiating gene content is unannotated.

Two papers qualify the picture. Acetobacteraceae from *Drosophila* and from the external environment were not enriched for different gene sets or categories of predicted function, so that comparison found no differentiation by gene category [PMID 28667798](https://pubmed.ncbi.nlm.nih.gov/28667798/). In *S. aureus*, GWAS and random forest models used presence of specific genes such as sak and scn to discriminate host origin, but the abstract does not discuss annotation [PMID 35862809](https://pubmed.ncbi.nlm.nih.gov/35862809/).

On unknown function, the only candidate that addresses it is a review of promoter-trap methods (IVET and differential fluorescence induction). It notes that these studies identified a large proportion of niche-induced genes with unknown function, and it concludes that little is known about the lives of bacteria in their niches [PMID 15944455](https://pubmed.ncbi.nlm.nih.gov/15944455/). That concerns genes induced in a niche. It is not a measure of the unannotated share of accessory gene content.

The corpus's main claim is that COG S (unknown function) genes carry a large part of ecotype differentiation. The mean effect was 0.039, significant in 11/12 species, and the report treats this as an annotation gap in niche-specific genes. This is consistent with the promoter-trap review, which reports that many niche-relevant genes have unknown function [PMID 15944455](https://pubmed.ncbi.nlm.nih.gov/15944455/). The support is indirect, because the two studies use different methods and measure different things. The 12-species COG S quantification across ecotypes is not reported in any candidate abstract, so it is novel relative to this set, and the corpus's own caveats still apply. These caveats are that only ~38% of gene clusters have COG annotations, and that the effect is modest at about 3-4 percentage points. The Acetobacteraceae null result [PMID 28667798](https://pubmed.ncbi.nlm.nih.gov/28667798/) shows that gene-category differentiation is not universal. The candidates contain nothing that tests the Bacillota_B count of 462 unannotated orthologous groups, so that observation is neither supported nor contradicted here. See [[concepts/functional-differentiation-of-gene-content-ecotypes-across-cog-categories]].

## Ecotype differentiation in COG S

COG S had the largest mean effect among the categories tested across ecotypes, and it was significant in 11/12 species. The report gives S as "Unknown function", group Other, with 11/12 significant species, rate 0.917 and mean effect 0.0392. [src: ecotype_functional_differentiation]

The report reads this as substantial ecotype differentiation involving genes of currently unknown function. It describes this as a recurring theme that highlights annotation gaps in niche-specific genes. It cites Moulana et al. (2020), who found that COG categories P and S varied most between *Sulfurovum* ecotypes at hydrothermal vents. The 12-species result extends that single-species finding. [src: ecotype_functional_differentiation]

The largest-effect category is functionally uncharacterized. The report proposes that AlphaFold protein structure prediction or domain analysis could show whether these genes encode cryptic defense, transport or regulatory functions. [src: ecotype_functional_differentiation]

### Limits

The largest mean effects (S: 0.039, L: 0.034) are about 3-4 percentage point differences in COG category proportions. They are significant because the samples are large, and the biological magnitude is modest. [src: ecotype_functional_differentiation]

Only about 38% of gene clusters have COG annotations. The other 62% may hold ecotype-specific adaptive genes in poorly characterized categories. This may bias results toward well-annotated housekeeping functions. [src: ecotype_functional_differentiation] See [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]].

## Unknown function in other niche-specific sets

Among enriched deep-clay Bacillota_B ortholog groups (OGs), 462 were classified as other / unannotated. They included hypothetical proteins, DUFs and generic regulators. [src: bacillota_b_subsurface_accessory]

In plant-enriched OGs, category S accounts for 19/50 (38%). These OGs have characterized domains but no clear plant-interaction mechanism, so they are candidates for experimental characterization. [src: plant_microbiome_ecotypes]

## Why the gap sits in accessory genes

Accessory and singleton genes carry more hypothetical proteins, independent of multiple sequence alignment (MSA) depth. The report tentatively attributes this to horizontal transfer, rapid evolution and narrow taxonomic distribution. At pangenome scale (293K species, 132M gene clusters), the annotation gap is concentrated in accessory genes. It is also concentrated in a specific subset of highly conserved core genes. [src: alphafold_msa_annotation]

For truly dark gene clusters, eggNOG-mapper gives partial signal for 43.5%, but 55.4% of its COG assignments are category S. The report reads several lines of evidence together as showing recently acquired, rapidly evolving novel biology rather than annotation lag. These lines are shorter sequences, accessory genome enrichment, higher GC deviation, mobile-element proximity and narrow taxonomic breadth. [src: truly_dark_genes] This is the report's interpretation, not a direct test for ecotype genes. Related pages: [[concepts/horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes]] and [[concepts/shallow-alphafold-msa-depth-and-annotation-of-conserved-core-genes]].

## Open Directions

- Run AlphaFold structure prediction or domain analysis on the COG S genes with the largest ecotype effects, to test for cryptic defense, transport or regulatory functions.
- Repeat the ecotype COG test on the unannotated 62% of clusters, for example with structure-based or eggNOG-mapper annotations. This would check whether the housekeeping bias hides adaptive genes.
- Test whether ecotype-enriched S genes sit near mobile elements, using the dark-gene context measures. This would test the horizontal-transfer explanation for the accessory gap.
- Test the plant-enriched S OGs experimentally, since their domains are known but their plant-interaction role is unclear.
