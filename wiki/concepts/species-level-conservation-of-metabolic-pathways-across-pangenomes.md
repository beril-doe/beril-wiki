---
type: "Concept"
description: "Whether GapMind pathway predictions on isolates generalize across genomes of a species, with clade-definition caveats; stops at pathogen genomes."
sources: ["summaries/cf_formulation_design__REPORT.md", "summaries/essential_metabolome__REPORT.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Species-level conservation of metabolic pathways across pangenomes

This page covers whether GapMind pathway predictions on isolates generalize across genomes of a species. The main evidence is one report on five cystic fibrosis commensal species, which finds high conservation across 499 pangenome genomes. The result varies by species and, for Neisseria mucosa, by how the clade is defined. [src: cf_formulation_design] Other reports add limits: accessory genes, species-level averaging and coarse pathway definitions. [src: metabolic_capability_dependency, pathway_capability_dependency, pseudomonas_carbon_ecology]

## Literature Context

Two candidate papers bear on whether metabolic and genomic traits generalize across genomes of a species. Neither tests GapMind predictions, and neither covers the commensal species in the hub. The other two candidates, on EF-P modification in Bacillus subtilis [PMID 29615499](https://pubmed.ncbi.nlm.nih.gov/29615499/) and a diatom endosymbiont bicarbonate transporter [PMID 40905388](https://pubmed.ncbi.nlm.nih.gov/40905388/), do not address pangenome conservation and are not used here.

The comparative analysis of four sequenced Paenibacillus polymyxa genomes reported a significantly conserved core genome. Complex metabolic pathways and regulatory networks were highly conserved, and genes for plant-host interaction and ecological fitness were well conserved despite variation in the accessory genome [PMID 25280501](https://pubmed.ncbi.nlm.nih.gov/25280501/). That study had only four genomes and was a genomic comparison with no growth or fitness measurements. The mutans streptococci study sequenced 6 clinical S. mutans isolates plus one S. sobrinus and one S. ratti isolate. It found significant differences in 42 pathways in genome-scale metabolic networks, and it inferred an "open" pan-genome from 67 S. mutans genomes. It also found that oxidative stress resistance genes were well conserved while pathogenicity-related genes varied strongly [PMID 23805886](https://pubmed.ncbi.nlm.nih.gov/23805886/). Pathway differences in that paper were mostly described across species within the group, not within one species.

The hub's finding that the PROTECT isolate carbon-utilization profiles largely generalize in four of five core commensal species is consistent with the Paenibacillus result of a conserved metabolic core, but it rests on far more genomes. Examples are 295 for Micrococcus luteus and 153 for Streptococcus salivarius. The hub's caveat that Gemella sanguinis (7 genomes) showed only 7/18 amino acid pathways conserved fits the mutans picture, in which an open pangenome and pathway differences mean strain choice can matter. That is a loose parallel, not a direct test, because the mutans paper did not measure conservation as the hub does.

The hub's reports of about 14% of species-level completeness coming from accessory genes in the top 5 accessory-dependent pathways, and of clade-definition effects for Neisseria mucosa, have no counterpart in these papers. Both papers report accessory or strain-specific variation, but neither quantifies how much of any pathway's completeness depends on it. The accessory-gene and clade-definition results are therefore novel relative to this evidence. The literature offers no tension with the hub's claim, and it supplies no direct support for GapMind-based generalization to other strains.

## Conservation in five core commensal species

The report tested whether PROTECT isolate carbon-use profiles generalize between strains. It used [[entities/gapmind]] pathway conservation across 499 pangenome genomes of its 5 core species. It concludes that hypothesis H5 (conservation) is strongly supported and that the measured capabilities are species-level traits conserved across hundreds of genomes. [src: cf_formulation_design]

Conserved at >95% of genomes, the species break down as follows: M. luteus 18/18 amino acid (AA) and 39/39 carbon pathways in 295 genomes; S. salivarius 18/18 AA and 32/35 carbon in 153 genomes; R. dentocariosa 14/18 AA and 39/41 carbon in 29 genomes; N. mucosa 16/16 AA and 27/27 carbon in 15 genomes; G. sanguinis 7/18 AA (39%) and 37/39 carbon in 7 genomes. [src: cf_formulation_design]

Conservation is therefore not uniform. G. sanguinis (7/18 AA) and R. dentocariosa (14/18 AA) show lower amino acid conservation than M. luteus and S. salivarius, which are both 18/18. The report concludes that for M. luteus, S. salivarius, R. dentocariosa and N. mucosa any well-characterized strain should give equivalent metabolic competition. It contrasts its >95% conservation with the strain-level divergence described for Bifidobacterium. It presents the result as support for species-level formulation design. [src: cf_formulation_design]

## Small pangenomes limit the claim

G. sanguinis has the most pathway variability and the smallest pangenome, 7 genomes. The report says strain selection matters most for this species. The report's species profiles also give pangenome sizes and lung-genome counts: 153 genomes and 5 (4%) lung genomes for S. salivarius, 295 genomes and 0 for M. luteus, and 29 genomes and 10 (38%) for R. dentocariosa. [src: cf_formulation_design] See [[concepts/engraftability-and-lung-adaptation-of-candidate-commensals]] for the other profile measures.

## Clade definition in Neisseria mucosa

The pangenome holds two N. mucosa clades. The analysis (NB07) used s__Neisseria_mucosa_A with 15 genomes. The PROTECT reference genome GCA_003028315.1 maps to s__Neisseria_mucosa, with 8 genomes. The profile table lists 16/18 amino acid pathways for the 15-genome set and 18/18 for the PROTECT clade. The conservation table instead reads 16/16 for the 15 genomes. [src: cf_formulation_design] The report gives both denominators, and this page does not reconcile them.

A sensitivity check on the 8-genome clade showed stronger conservation: 18/18 amino acid pathways at >95% versus 16/18, and 37/62 carbon pathways versus 27/62. That clade has 1 respiratory genome. The report concludes that the primary analysis understates conservation for this formulation anchor species. [src: cf_formulation_design] See [[entities/neisseria-mucosa]].

## Other reports: limits on species-level generalization

Accessory genes contribute directly to pathway completeness. For the top five accessory-dependent pathways (leucine, valine, arginine, lysine, threonine), about 14% of species-level completeness comes from accessory genes. Amino acid biosynthesis pathways show the largest core-versus-all gaps, so their completeness depends on genes not universal within a species. [src: pathway_capability_dependency] This **limits** reading species-level conservation as strain-independent. See [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis]]. Core and accessory labels also depend on species-level pangenome calling with motupan, so one gene can have different status in different species. [src: prophage_amr_comobilization]

In the metabolic_capability_dependency report, conservation_rate captures whether a pathway is complete in each genome of a species clade. Mean conservation was 0.907 for intermediate pathways (n = 508), 0.869 for latent capabilities (n = 248) and 0.829 for active dependencies (n = 755), each with median 1.000. Pathway-level conservation did not distinguish latent from active pathways. The report cautions that fitness experiments cover only 48 organisms, so untested organisms in the same clade may inflate apparent conservation. [src: metabolic_capability_dependency] See [[concepts/metabolic-capability-versus-fitness-dependency]].

The essential_metabolome report found 17/18 pathways conserved at 100% within its sample and read this as a minimal metabolic repertoire for independent growth. It judged the universal core pathway hypothesis only partially supported with significant caveats, and it notes that GapMind predictions are computational, not experimental. [src: essential_metabolome] See [[concepts/reliability-and-coverage-limits-of-gapmind-pathway-predictions]].

### Pseudomonas

Across Pseudomonas species with >= 5 genomes, pathway richness (pathways complete in >50% of genomes) ranged from 27 to 61, mean 54.6. Free-living and plant-associated species had median 57, versus 55 for host-associated species. GapMind's 62 carbon pathways may be too coarse to capture strain-level niche differences within environmental species. For P. aeruginosa, the report suggests that much of the apparent metabolic loss in infection reflects ancestral lineage streamlining, because the pathways were already absent at species level across thousands of isolates. [src: pseudomonas_carbon_ecology] This is a suggestion, not a tested result. See [[concepts/host-adaptation-pathway-loss-in-pseudomonas-carbon-catabolism]].

## Open Directions

- Rerun the five-species conservation table using the PROTECT-matched clade for every species, to check whether clade choice shifts other species as it did for N. mucosa.
- Resolve the 16/16 versus 16/18 amino acid denominators for the 15-genome N. mucosa set by tracing which pathways were counted.
- Add genomes for G. sanguinis (7 genomes) and R. dentocariosa (29) as they become available, and test whether amino acid conservation of 7/18 and 14/18 holds.
- Test with strain-level growth data whether computational GapMind conservation predicts phenotype across strains within a species.
- Compare core-only and all-gene pathway completeness for the five commensals, to measure how much of their conservation depends on accessory genes.
