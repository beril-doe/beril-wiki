---
type: "Concept"
description: "Whether metabolites an organism releases (exometabolomics) are also ones it or its species can catabolize, including overflow and cross-feeding interpretations; stops at community-level modelling."
sources: ["summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/webofmicrobes_explorer__REPORT.md"]
---
# Metabolite production versus utilization discordance

Metabolites an organism releases are not always ones it or its species can use as food. The main evidence is one organism, [[entities/pseudomonas-fluorescens-fw300-n2e3]] (Pseudomonas FW300-N2E3), whose exometabolome in Web of Microbes (WoM) was compared with species-level BacDive growth data. Tryptophan is the one robust discordance. The cross-feeding reading is an interpretation, not a tested result. [src: fw300_metabolic_consistency]

## Literature Context

The candidate literature for this page is thin. It contains one paper, and it is not about exometabolomics or Pseudomonas. [PMID 42801896](https://pubmed.ncbi.nlm.nih.gov/42801896/) studies a two-species Escherichia coli and Staphylococcus aureus model exposed to sublethal silver nanoparticles (AgNPs). Repeated exposure to 0.5 mg/L AgNPs for 9 days increased the S. aureus/E. coli ratio threefold. Untreated co-cultures were dominated by E. coli. During competition with S. aureus, E. coli activated ethanolamine utilization in Eut bacterial microcompartments. This led to extracellular accumulation of acetate and ammonium. Physiological assays identified nitrogen, rather than carbon, as the principal growth-promoting currency of this cross-feeding interaction. Deleting eutBC in AgNP-exposed co-cultures abolished the coexistence phenotype. Mass-matched Ag⁺ exposure did not induce ethanolamine utilization or more balanced coexistence. The authors frame these results as specific to this two-species model, and the abstract does not report a larger community.

This paper bears on the hub's central interpretive step, which is that a released metabolite can act as a cross-feeding currency. It does not test the hub's question of whether an organism's released metabolites are ones its own species can catabolize. It does give a worked example in which a metabolic byproduct of one organism supports a neighbour. It also shows that the useful currency can differ from the obvious one. Here nitrogen mattered more than carbon.

The hub's claims sit as follows. The tryptophan overflow reading for Pseudomonas FW300-N2E3 is consistent in kind with this paper, because both treat released metabolites as ecologically meaningful rather than as waste. The hub's data are different in nature. They are one organism, a single high-confidence discordance (tryptophan, 0 of 50 P. fluorescens strains positive in BacDive), and no tested transfer to a partner. The AgNP study did test transfer, using a deletion and growth assays. The hub's cross-feeding reading therefore remains an untested hypothesis. The AgNP paper does not strengthen the tryptophan inference, because it concerns different metabolites, different organisms and an induced stress condition.

The paper makes two modest points for the hub's proposed community model. First, a test of tryptophan cross-feeding could compare which element, carbon or nitrogen, is the transferred currency, since tryptophan carries both. Second, the paper's eutBC deletion in the releasing E. coli suggests a genetic control that removes the release pathway and checks whether the interaction outcome disappears. The hub's trehalose reading, an osmoprotectant released constitutively, has no counterpart in this paper. The paper also does not address production versus utilization at the species level, so that question is novel to the corpus relative to these candidates.

Overall, the corpus extends no established result here. The AgNP study offers only an analogy and a design suggestion.

## Production and utilization test different capabilities

The FW300-N2E3 report treats exometabolomic production and BacDive growth-assay utilization as fundamentally different capabilities. A bacterium can release a metabolite through overflow metabolism, biosynthetic byproduct release, or active secretion for ecological purposes without being able to catabolize it for energy. Four metabolites showed WoM production but BacDive non-utilization, and their reliability varied dramatically. Only tryptophan reaches high confidence for a genuine discordance. [src: fw300_metabolic_consistency]

## Tryptophan: the robust case

FW300-N2E3 increases tryptophan in its exometabolome (WoM action = I). It has 231 genes with significant fitness when grown on tryptophan in the Fitness Browser (FB). GapMind predicts a complete tryptophan biosynthesis pathway. Yet 0 of 50 *P. fluorescens* strains in BacDive use tryptophan as a carbon source (high confidence, per-strain consensus). The report calls this the most robust discordance in the dataset: the organism produces tryptophan and grows on it as a sole carbon source, but the species as a whole cannot catabolize it. The comparison table lists tryptophan as Increased, 0+/50-, High confidence (n=50), a robust overflow/cross-feeding signal. [src: fw300_metabolic_consistency]

The report reads this as overflow metabolism serving a cross-feeding or signaling function, not a catabolic one. It proposes a tryptophan overflow hypothesis resting on four databases: production (WoM), genetic importance (FB), biosynthetic completeness (GapMind) and species-level non-utilizability (BacDive). It suggests the 231 fitness genes reflect regulatory and transport machinery rather than simple catabolism. [src: fw300_metabolic_consistency] This is a hypothesis from one organism. See [[entities/tryptophan]] and [[concepts/reliability-of-species-level-bacdive-consensus-phenotypes]].

### Cross-feeding context

The report calls tryptophan secretion by a prototroph that cannot re-assimilate it a hallmark of cross-feeding potential for auxotrophic community members. [src: fw300_metabolic_consistency] It cites literature to support this:
- Fritts et al. (2021) reviewed extracellular metabolism as a driver of cross-feeding. [src: fw300_metabolic_consistency]
- Sibanyoni et al. (2025) documented amino acid cross-feeding between Priestia megaterium and *P. fluorescens* in the rhizosphere. [src: fw300_metabolic_consistency]
- Ramoneda et al. (2023) found tryptophan auxotrophy particularly common, creating niches for tryptophan-producing prototrophs. [src: fw300_metabolic_consistency]
- Yousif et al. (2025) found obligate cross-feeding common in soil communities, with amino acids as key currency. [src: fw300_metabolic_consistency]

See also [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis]].

## Trehalose: a weaker, differently explained case

Trehalose was Increased in WoM but had BacDive counts 1+/5-, only Moderate confidence (n=6). The report calls it strain-variable and likely an osmoprotectant, not catabolic. It links low catabolism (1/6 strains positive) to trehalose's documented osmoprotectant role in Pseudomonads. It cites Wang et al. (2020), who showed upregulated trehalose synthesis under osmotic stress in Pseudomonas protegens, and Harty et al. (2019), who showed ethanol-stimulated trehalose production in Pseudomonas aeruginosa. The report hypothesizes that secretion on R2A medium may reflect constitutive stress protection rather than overflow. [src: fw300_metabolic_consistency] See [[entities/trehalose]].

## Other reports: limits and a null result

Growth-predictive KEGG orthologs (KOs) and metabolite-production KOs are different feature sets (ρ ≈ 0.04) in the revised H5 of genotype_to_phenotype_enigma. [src: genotype_to_phenotype_enigma]

In the IBD phage-targeting work, an NB07c cross-feeding hypothesis was not supported by paired sample-level metabolite-metagenomic data (NB09c). NB07c had deferred separating cross-feeding from shared-environment co-occurrence to that test. The report concludes that such paired data can disambiguate the two. The paired substrate-product signature is a species × metabolite correlation, not a Crohn's disease (CD)-versus-control aggregate differential abundance. The same report still proposes a metabolic-partner interpretation in which pathobiont-produced substrates support butyrate-producing commensals, and reads *Anaerostipes caccae* coupling as consistent with cross-feeding on pathobiont-released substrates. [src: ibd_phage_targeting] See [[concepts/pathobiont-co-occurrence-modules-versus-cross-feeding-with-commensals]].

A related asymmetry appears in neon_mag_functional_discovery. Palsa-peat Acidobacteriota cannot initiate limonene catabolism and can only process downstream ring-opened intermediates supplied by other community members or plant-litter lactones. [src: neon_mag_functional_discovery]

## Tensions

- The WoM snapshot used here records no consumption action for any organism; all 742 D observations belong to the control. [src: webofmicrobes_explorer] It records production but not consumption, so production cannot be tested against the same organism's consumption. [src: webofmicrobes_explorer] See [[concepts/production-versus-consumption-coverage-in-exometabolomic-databases]].
- The CD cross-feeding hypothesis was not supported by paired data, [src: ibd_phage_targeting] while the same report proposes cross-feeding interpretations. [src: ibd_phage_targeting]

## Proposed tests in the FW300-N2E3 report

The report proposes four follow-ups:
- Map fitness-important genes to GapMind pathway steps (NB04) to see whether tryptophan fitness genes are biosynthetic, catabolic or regulatory, which would separate overflow from active catabolism. [src: fw300_metabolic_consistency]
- Repeat the analysis in other ENIGMA isolates with WoM and FB data, such as Pseudomonas stutzeri RCH2, to test whether the pattern is species-specific or general. [src: fw300_metabolic_consistency]
- Compare WoM profiles across growth media to find which metabolites are constitutively produced and which are medium-dependent. [src: fw300_metabolic_consistency]
- Use the tryptophan overflow finding to parameterize a community metabolic model of cross-feeding between FW300-N2E3 and known tryptophan auxotrophs in the Oak Ridge groundwater community. [src: fw300_metabolic_consistency]

## Open Directions

- Run the GapMind step mapping (NB04) on the 231 tryptophan fitness genes to settle overflow versus active catabolism.
- Repeat the WoM, FB and BacDive comparison for Pseudomonas stutzeri RCH2 to test generality.
- Compare trehalose and tryptophan WoM profiles across media, including R2A, to separate constitutive from overflow production.
- Test tryptophan cross-feeding with paired sample-level data, as NB09c did for the CD module, before community modelling.
