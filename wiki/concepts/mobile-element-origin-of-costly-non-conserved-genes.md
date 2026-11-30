---
type: "Concept"
description: "Whether genes that are burdensome in the lab and absent from the species core are mostly horizontally acquired mobile-element debris, covering their annotation, ortholog breadth, length and organism distribution; stops short of genomic-context tests."
sources: ["summaries/cog_analysis__REPORT.md", "summaries/conservation_fitness_synthesis__REPORT.md", "summaries/core_gene_tradeoffs__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Mobile-element origin of costly, non-conserved genes

Genes that are burdensome in the lab and absent from the species core appear to be mostly horizontally acquired mobile-element debris. [src: costly_dispensable_genes] The evidence comes mainly from one analysis, [[summaries/costly_dispensable_genes__REPORT]], which finds consistent signals in annotation, ortholog breadth and gene length. Related reports support the picture indirectly. The identity of these genes was an open question in an earlier synthesis, and genomic-context tests have not yet been run. [src: conservation_fitness_synthesis, costly_dispensable_genes] See also [[concepts/horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes]].

## Literature Context

The candidate evidence for this page is thin: one paper, and it is indirectly related. [PMID 26849314](https://pubmed.ncbi.nlm.nih.gov/26849314/) is a mathematical model of integron evolution. Integrons are genetic elements that are common in bacteria and are hotspots for genome evolution. They help bacteria acquire and reassemble gene cassettes, including cassettes for drug resistance. The paper is an abstract-level source, and it reports model results, not measurements from organisms or genomes. It does not examine annotation, ortholog breadth, gene length or organism distribution, and it does not use Fitness Browser data.

The model asks how a costly mobile-element function can persist. In bacterial populations facing fluctuating antibiotic exposure, a functional integrase that reshuffles cassette genes can be stably maintained across a wide range of parameters, despite substantial fitness costs. The proposed reason is that cassette shuffling generates genetic diversity, so the population can respond quickly when selection changes. The same model finds that horizontal gene transfer promotes stable maintenance of the integrase and can also lead to de novo assembly of integrons. It predicts that functional integrases are lost in stable environments. It also predicts selection for intermediate gene-shuffling rates in changing environments. The authors say experimental studies of integron population biology are needed [PMID 26849314](https://pubmed.ncbi.nlm.nih.gov/26849314/).

The corpus finding on this page is that costly, dispensable genes are overwhelmingly associated with mobile genetic elements, based on keyword, SEED category, ortholog breadth and length evidence. This is **consistent in general direction** with the model. The model treats mobile elements as costly yet able to persist, and as supplied by horizontal transfer. That fits the idea that HGT-mediated genome expansion feeds the pool of burdensome non-conserved genes. The fit is conceptual only. The model concerns one element class, integrons, and does not predict the corpus's specific numbers. These include the odds ratio of 7.45 for mobile-element keywords and the median lengths of 615 bp versus 765 bp.

The model also bears on the report's "not inert" observation, that 14.1% of costly+dispensable genes show condition-specific phenotypes, and on its suggestion that such effects may slow loss. The model supplies a mechanism by which a costly element is retained when conditions fluctuate. This **suggests the hypothesis** that some of these genes are kept by episodic benefit, not just by slow decay. That hypothesis is untested here. The corpus's own debris interpretation, in which the genes are on the way out, is not contradicted by the model, since the model predicts loss in stable environments. Neither source tests genomic context, so the question the hub leaves open stays open.

Overall, the literature available here neither confirms nor challenges the corpus's main claim. It offers only a theoretical backdrop for persistence of costly mobile elements.

## The central finding

The costly_dispensable_genes report concludes that its 5,526 costly+dispensable genes are overwhelmingly associated with mobile genetic elements. It reads them as the genomic debris of horizontal gene transfer (HGT): insertion sequences, prophage remnants, transposases and defense systems that cost the host metabolically and are not conserved across the species pangenome. It concludes they are almost exclusively mobile-element debris rather than degrading metabolic pathways, and suggests HGT-mediated genome expansion is the primary source of costly non-conserved genes. The report also says these genes have the hallmarks of recently acquired DNA. It proposes genomic context analysis, meaning clustering in genomic islands, near tRNA genes or at scaffold edges, as the test of the HGT hallmarks; that test is not yet done. [src: costly_dispensable_genes]

The conservation_fitness_synthesis report had earlier flagged these genes as candidates for ongoing gene loss. That report left open what they are, including whether they are mobile elements or recently acquired genes on their way out. [src: conservation_fitness_synthesis] Burden in the costly_dispensable_genes report means max_fit > 1 in any experiment, so one experiment can classify a gene as burdensome and the classification is sensitive to noise in the fitness data. [src: costly_dispensable_genes]

## Annotation evidence

Keyword and category tests point to mobile elements. Costly+dispensable genes are 7.45x more likely than costly+conserved genes to contain mobile-element keywords in their descriptions (transposase, integrase, phage, IS element, recombinase, prophage; OR=7.45, p=4.6e-71). In the SEED subsystems, the category "Phages, Prophages, Transposable elements, Plasmids" is 11.7x enriched (FDR=1.3e-17). Virulence is 26.7x enriched (FDR=5.6e-14), but that rests on small counts, 21 vs 4 genes. Fourteen top-level SEED categories are significantly depleted (FDR < 0.05), including Protein Metabolism, Respiration, Carbohydrates, Amino Acids, Cofactors/Vitamins, Motility, Stress Response and RNA Metabolism. [src: costly_dispensable_genes]

These genes are also poorly annotated. SEED annotation covers 50.8% of costly+dispensable genes versus 74.9% of costly+conserved genes. KEGG covers 20.0% versus 42.7%. The report caveats that SEED/KEGG annotations cover only 56-79% of genes, and the unannotated fraction may have different functional profiles. [src: costly_dispensable_genes]

## Ortholog breadth and taxonomic distribution

Costly+dispensable genes are narrowly distributed. The median ortholog group is shared by 15 organisms, versus 31 for costly+conserved genes (Mann-Whitney p=4.0e-99, rank-biserial r=0.233). Orphan genes with no ortholog group make up 44.5% of costly+dispensable genes versus 13.1% of costly+conserved genes. The report treats this as confirming its narrow-distribution hypothesis. [src: costly_dispensable_genes]

Singletons found in only 1 genome are 24.2% of costly+dispensable genes, and no costly+conserved genes are singletons. This contrast is partly structural, since core genes cannot be singletons by definition. Within dispensable genes, costly genes are only slightly more likely than neutral genes to be singletons (OR=1.09, p=0.02). [src: costly_dispensable_genes]

Two method caveats limit the breadth results. The 90% identity DIAMOND threshold used to link Fitness Browser genes to the pangenome may miss recently acquired genes with low sequence similarity. Ortholog groups use bidirectional best hits (BBH) across 48 organisms, so genes with orthologs outside that set would be misclassified as orphans. [src: costly_dispensable_genes]

## Gene length

Costly+dispensable genes are shorter, with a median of 615 bp versus 765 bp for costly+conserved genes (p=4.2e-75, rank-biserial r=0.170). The report calls this consistent with IS elements and gene fragments. It summarises them as 20% shorter and 24pp less likely to have SEED annotations, and counts its short, poorly annotated gene hypothesis as confirmed. [src: costly_dispensable_genes]

Length is a confounded signal in related work on a different organism and question. In the field_vs_lab_fitness report on DvH, gene length is confounded with fitness measurement quality, because short genes get fewer transposon insertions, and with core status, because core genes tend to be longer. Gene length also predicts DvH core status much better than fitness effects from field or lab conditions. [src: field_vs_lab_fitness] These DvH results do not test mobile-element origin. They do show that length tracks core status and measurement quality, so length should be read with that in mind.

## Not inert, and a contrast with core genes

Costly+dispensable genes are not inert. Condition-specific phenotypes occur in 14.1% of them versus 16.7% of costly+conserved genes. Neutral+dispensable genes show 2.7%, and the report suggests the retained fitness effects may slow loss of the costly genes. [src: costly_dispensable_genes]

Core genes have heavier tails than auxiliary genes in both the negative (important) and positive (burdensome) fitness directions. [src: fitness_effects_conservation] The core_gene_tradeoffs report explains the lab burden of core genes differently. It attributes it to energetically expensive functions (motility, ribosomal components, RNA metabolism) that are essential in natural environments. [src: core_gene_tradeoffs] This **limits** the mobile-element story to the non-conserved subset: burden alone does not imply mobile-element origin. See [[concepts/costly-but-conserved-genes-laboratory-burden-versus-conservation]].

## Related evidence from novel and dark genes

Other reports **support** the HGT reading without testing the costly+dispensable genes. The cog_analysis report interprets novel genes as recent acquisitions for ecological adaptation, including mobile elements, defense and niche-specific functions. It links mobile-element (COG L) dominance among novel genes to Koonin & Wolf (2008) and Treangen & Rocha (2011), which it describes as showing HGT as the primary source of prokaryotic gene novelty. [src: cog_analysis]

In truly_dark_genes, the median ortholog breadth is 1 organism for truly dark genes versus 4 for annotation-lag genes (d = −1.072, p < 1e-100). Of 4,394 truly dark genes in independent component analysis (ICA) organisms, 12.0% are within 2 genes of a mobile element. The report reads this together with shorter sequences, accessory enrichment, GC deviation and narrow breadth as convergent evidence for recently acquired, rapidly evolving genes. It says the GC and mobile-element signatures agree with Daubin et al. (2003). The report cautions that gene length may partly explain the other differences, because short genes are harder to annotate and harder to measure fitness for. [src: truly_dark_genes] Those are dark genes, a different set from the costly+dispensable genes.

## Open Directions

- Run the proposed genomic context analysis: test whether costly+dispensable genes cluster in genomic islands, near tRNA genes or at scaffold edges. This would move the claim beyond keyword and annotation evidence.
- Repeat the burden classification with a stricter rule than a single experiment with max_fit > 1, to see whether the mobile-element enrichment survives fitness-data noise.
- Re-link genes below the 90% identity threshold and widen the ortholog set beyond 48 organisms, to check how many orphans and singletons are artifacts.
- Compare mobile-element enrichment among costly+dispensable genes with length-matched costly+conserved genes, to separate the length confound from origin.
- Annotate the unannotated half with sequence- or structure-based tools, to learn whether it is also mobile-element debris.
