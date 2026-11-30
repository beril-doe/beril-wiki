---
type: "Summary"
description: "Summary of the project Metabolic Consistency of Pseudomonas FW300-N2E3 Across Four KBase Data Lakehouse Databases."
doc_type: "short"
full_text: "sources/fw300_metabolic_consistency__REPORT.md"
---
# Metabolic Consistency of Pseudomonas FW300-N2E3 Across Four KBase Data Lakehouse Databases

This report asks whether the metabolites that Pseudomonas FW300-N2E3 produces in Web of Microbes (WoM) agree with three other sources: Fitness Browser (FB), BacDive and GapMind. Most testable metabolites agree, but the agreement is largely built into the comparison. Tryptophan is the one robust discordance. The evidence comes from one organism and a small set of cross-referenced metabolites. The report calls its work the first systematic single-organism cross-database metabolic consistency analysis spanning exometabolomics, mutant fitness, species phenotypes and pathway predictions. [src: fw300_metabolic_consistency]

## Key Findings

### Overall concordance

Of 58 metabolites produced or increased by FW300-N2E3 in WoM, 21 could be cross-referenced against at least one other database. Of these 21, 17 (81%) were fully concordant, 4 (19%) were partially concordant, and none were fully discordant. The mean concordance score was 0.94. Across all 41 individual metabolite-database comparisons, 37 were concordant (90.2%). [src: fw300_metabolic_consistency]

The report calls the 94% concordance largely structural. FB (21/21 = 100%) and GapMind (13/13 = 100%) always agree with WoM production. BacDive is the only variable component, with 3/7 = 43% of matched metabolites utilized. A binomial test found no significant difference between this rate and the overall *P. fluorescens* baseline of 22/80 = 27.5% (p = 0.40). [src: fw300_metabolic_consistency]

Excluding two approximate FB matches reduced testable metabolites from 21 to 19. The two matches were Cytosine→Cytidine and Uracil→Uridine, base-to-nucleoside mappings flagged fb_match_quality=approximate. Mean concordance shifted from 0.937 to 0.930, a change the report calls negligible because both matches were fully concordant. The report's sensitivity analysis states that excluding them does not affect concordance results. [src: fw300_metabolic_consistency]

The report states that this integration of WoM exometabolomics with FB gene fitness is feasible and yields biologically meaningful insights. It also states that no published study has systematically compared the two, although both come from the same research program (ENIGMA/Arkin Lab). [src: fw300_metabolic_consistency]

### Matching coverage

The comparison started with 58 WoM metabolites, 27 Emerged and 31 Increased. Manual curation identified 28 WoM–FB and 8 WoM–BacDive matches. [src: fw300_metabolic_consistency] The matches were:

- 28/58 (48%) to FB carbon/nitrogen source conditions. [src: fw300_metabolic_consistency]
- 8/58 (14%) to BacDive *P. fluorescens* utilization data. [src: fw300_metabolic_consistency]
- 13/58 (22%) to GapMind pathway predictions. [src: fw300_metabolic_consistency]

Of 31 mapped FB conditions, 7 had no FW300-N2E3 experiments: 4-aminobutanoate, 5-oxo-proline, Betaine, Guanine, Nicotinamide, Sarcosine and trans-Aconitate. The downstream analysis uses only the 24 conditions with actual fitness data. [src: fw300_metabolic_consistency]

The remaining 37 metabolites (64%) were observed only in WoM. They were not tested in BacDive, not predicted by GapMind, and not used as FB conditions for this organism. The report attributes the low matching rates to nomenclature differences and to scope differences. Many WoM metabolites, such as N-acetylated amino acids and nucleotide derivatives, have not been tested in FB, BacDive or GapMind. It cautions that further matches may exist but were missed because of nomenclature differences. [src: fw300_metabolic_consistency]

### Tryptophan: the robust discordance

FW300-N2E3 increases tryptophan in its exometabolome (WoM action = I). It has 231 genes with significant fitness when grown on tryptophan in FB. GapMind predicts a complete tryptophan biosynthesis pathway. Yet 0 of 50 *P. fluorescens* strains in BacDive utilize tryptophan as a carbon source (high confidence, n=50, pct_positive=0.0, per-strain consensus). [src: fw300_metabolic_consistency]

The report calls this the most robust discordance in the dataset. The organism produces tryptophan and grows on it as a sole carbon source, but the species as a whole cannot catabolize it. The report interprets the pattern as overflow metabolism serving a cross-feeding or signaling function rather than a catabolic one. It frames this as a tryptophan overflow hypothesis, supported by converging evidence from four databases: produced (WoM), genetically important for growth (FB), complete biosynthetic pathway (GapMind) and universally non-utilizable at the species level (BacDive). [src: fw300_metabolic_consistency]

The 231 fitness genes are read as complex regulatory and transport machinery rather than simple catabolism, which fits a secretion or signaling role. The report interprets tryptophan secretion by a prototroph that cannot re-assimilate it as a hallmark of cross-feeding potential for auxotrophic community members. It cites Ramoneda et al. (2023), who found tryptophan auxotrophy particularly common across thousands of bacterial genomes. This would create niches for tryptophan-producing prototrophs like FW300-N2E3. The report says the tryptophan finding aligns with Fritts et al. (2021), who reviewed extracellular metabolism as a driver of microbial cross-feeding. It also cites Sibanyoni et al. (2025), who documented amino acid cross-feeding between Priestia megaterium and Pseudomonas fluorescens in the rhizosphere. Yousif et al. (2025) found obligate metabolite cross-feeding common in soil microbial communities, with amino acids as key exchanged currency. [src: fw300_metabolic_consistency] These ecological readings are interpretations, not measurements.

### Reliability of the production-versus-utilization discordances

Four metabolites showed WoM production but BacDive non-utilization, and their reliability varies dramatically. BacDive counts use per-strain consensus, a majority vote among duplicate records per strain, applied before computing species-level utilization rates. Only tryptophan reaches high confidence as a genuine discordance. [src: fw300_metabolic_consistency]

| Metabolite | WoM action | BacDive counts | Confidence | Report's reading |
|---|---|---|---|---|
| tryptophan | Increased | 0+/50- | High (n=50) | Robust overflow/cross-feeding signal [src: fw300_metabolic_consistency] |
| trehalose | Increased | 1+/5- | Moderate (n=6) | Strain-variable; likely osmoprotectant, not catabolic [src: fw300_metabolic_consistency] |
| lysine | Emerged | 0+/3- | Moderate (n=3) | Consistent negative, but small sample [src: fw300_metabolic_consistency] |
| glycine | Increased | 0+/1- | Low (n=1) | Single measurement, unreliable [src: fw300_metabolic_consistency] |

Trehalose utilization was strain-variable (1/6 positive), which suggests that trehalose metabolism varies across *P. fluorescens* isolates. The report reads trehalose production with low species-level catabolism as likely reflecting trehalose's documented osmoprotectant role in Pseudomonads. It cites Wang et al. (2020), who showed that Pseudomonas protegens, described as closely related to *P. fluorescens*, upregulates trehalose synthesis under osmotic stress. It also cites Harty et al. (2019), who demonstrated ethanol-stimulated trehalose production in Pseudomonas aeruginosa. The report hypothesizes that trehalose secretion during growth on R2A medium may reflect constitutive stress protection rather than metabolic overflow. The single-strain glycine measurement is insufficient to draw conclusions. [src: fw300_metabolic_consistency]

The report's sample-size-based confidence scoring indicates that many BacDive discordances are data-limited, and only tryptophan (n=52) is said to have sufficient data for a confident conclusion. Using BacDive consensus without sample-size context can produce false discordance calls. BacDive compound coverage varies from 1 to 51 strains under per-strain consensus, and raw record counts can be higher because of duplicate entries per strain. BacDive aggregates across *P. fluorescens* strains, which under GTDB reclassification spans a broad clade (Pseudomonas_E fluorescens_E). Strain variation, such as trehalose at 1/6 positive, means the species consensus may not reflect FW300-N2E3's own capabilities. [src: fw300_metabolic_consistency]

The report's framing is that production, measured by exometabolomics, and utilization, measured by BacDive growth assays, test fundamentally different capabilities. A bacterium can produce a metabolite through overflow metabolism, biosynthetic byproduct release, or ecological secretion without being able to catabolize it for energy. FW300-N2E3 was isolated from groundwater at the Oak Ridge Field Research Center (ENIGMA SFA), where it exists in complex microbial communities. [src: fw300_metabolic_consistency]

### Full agreement across four databases

Three metabolites achieved concordance across all four databases. [src: fw300_metabolic_consistency]

- Malate was Increased, supported FB growth (92 genes), was utilized in BacDive (49/49, 100%), and had a complete GapMind pathway. [src: fw300_metabolic_consistency]
- Arginine was Increased, supported FB growth (270 genes), was utilized in BacDive (40/48, 83%), and had a complete GapMind pathway. [src: fw300_metabolic_consistency]
- Valine Emerged, supported FB growth (160 genes), was utilized in BacDive (1/1), and had a complete GapMind pathway. [src: fw300_metabolic_consistency]

The report treats these as the gold standard of cross-database consistency. The organism produces the metabolite and grows on it, the species utilizes it, and the pathway is computationally complete. [src: fw300_metabolic_consistency]

## GapMind Agreement

GapMind predicted complete pathways for every metabolite that could be mapped to one. These were lactate, valine, alanine, arginine, aspartate, glutamic acid, glycine, phenylalanine, proline, trehalose, tryptophan, malate and lysine. All 13 also showed growth in FB experiments. The report reads this perfect agreement as validating GapMind's utility for this organism. This is a single-organism result. The report says it aligns with Price et al. (2022), who reported high accuracy for GapMind predictions validated against fitness data. It adds that GapMind 2024 further improved amino acid biosynthesis annotations, and that pangenome-level predictions in the KBase Data Lakehouse inherit this accuracy. [src: fw300_metabolic_consistency]

## Fitness Gene Patterns

Across the 21 WoM metabolites with matching FB experiments, FW300-N2E3 showed significant fitness effects (|fit| > 1, |t| > 4) for 601 unique genes. There were 4,764 total significant gene-condition hits. [src: fw300_metabolic_consistency] The most genetically complex metabolisms were:

- carnitine, 283 genes [src: fw300_metabolic_consistency]
- alanine, 295 genes across D/L forms [src: fw300_metabolic_consistency]
- arginine, 270 genes [src: fw300_metabolic_consistency]
- tryptophan, 231 genes [src: fw300_metabolic_consistency]

In FB, 231 genes were significant in 3 or more metabolite conditions. The top 18 genes, significant in all 21 conditions, are amino acid biosynthesis enzymes. Examples are homoserine O-acetyltransferase (methionine), ATP (adenosine triphosphate) phosphoribosyltransferase (histidine), dihydroxy-acid dehydratase (branched-chain amino acids), isopropylmalate dehydrogenase (leucine), shikimate dehydrogenase (aromatic amino acids) and imidazoleglycerol-phosphate dehydratase (histidine). They are significant because they are essential for histidine, leucine, methionine and aromatic amino acid biosynthesis, not substrate-specific catabolism. The report reads these as "housekeeping fitness", essential for growth on any minimal medium, rather than substrate-specific metabolism. The ~370 genes significant in only 1-2 conditions are the truly substrate-specific ones. Examples are carnitine-specific transporters, lactate dehydrogenases and trehalose-specific phosphotransferases. The report recommends separating housekeeping from substrate-specific components in future WoM–FB integration. [src: fw300_metabolic_consistency] See [[concepts/housekeeping-versus-substrate-specific-fitness-genes]].

The report also compared Emerged metabolites (produced de novo) with Increased metabolites (already present but amplified). [src: fw300_metabolic_consistency]

| WoM action | N metabolites | Mean significant genes | Mean detrimental | Mean beneficial |
|---|---|---|---|---|
| Emerged (E) | 7 | 184.4 +/- 115.5 | 221.0 | 21.0 [src: fw300_metabolic_consistency] |
| Increased (I) | 14 | 163.5 +/- 74.1 | 206.5 | 12.8 [src: fw300_metabolic_consistency] |

Emerged metabolites showed slightly more fitness-important genes than Increased ones, though with high variance. Both categories had detrimental:beneficial ratios of about 10:1. The report reads this as most fitness-significant genes being required for growth rather than inhibitory. [src: fw300_metabolic_consistency]

## Data and Methods

The analysis draws on four KBase Data Lakehouse collections:

- kescience_webofmicrobes (tables observation, organism, compound, environment, project) for the FW300-N2E3 exometabolomic profile. [src: fw300_metabolic_consistency]
- kescience_fitnessbrowser (genefitness, experiment, gene, seedannotation) for gene fitness on C/N sources. [src: fw300_metabolic_consistency]
- kescience_bacdive (metabolite_utilization, strain, taxonomy) for species-level metabolite utilization. [src: fw300_metabolic_consistency]
- kbase_ke_pangenome (gapmind_pathways) for pathway completeness predictions. [src: fw300_metabolic_consistency]

## Caveats and Open Work

- Only 21 of 58 metabolites were testable, and 37 (64%) were seen only in WoM. [src: fw300_metabolic_consistency] Only 3 had four-way coverage, and the untested 64% may hold additional discordances. [src: fw300_metabolic_consistency]
- The high concordance is largely structural, because FB and GapMind always agree with WoM production. [src: fw300_metabolic_consistency]
- Only tryptophan is a high-confidence discordance. Lysine rests on n=3, and glycine on a single strain. [src: fw300_metabolic_consistency]
- The two approximate FB matches are base-to-nucleoside mappings. Removing them changed the result negligibly. [src: fw300_metabolic_consistency]
- WoM used R2A rich medium, whereas FB used minimal medium with single C/N sources, so some WoM metabolites may be produced only on rich media. [src: fw300_metabolic_consistency]
- The planned NB04 mapping of fitness genes to GapMind pathway steps was deferred. It would strengthen the mechanistic reading of the tryptophan overflow hypothesis. [src: fw300_metabolic_consistency]

The report proposes these next analyses:

- Pathway-level analysis (NB04) to decide whether tryptophan fitness genes are biosynthetic, catabolic or regulatory, which would separate overflow metabolism from active catabolism. [src: fw300_metabolic_consistency]
- Repeating the analysis in other ENIGMA isolates, such as Pseudomonas stutzeri RCH2, to test whether the production-versus-utilization pattern is species-specific or general. [src: fw300_metabolic_consistency]
- Using InChIKey and CHEBI identifiers rather than name matching to expand WoM–BacDive overlap beyond 8 metabolites. [src: fw300_metabolic_consistency]
- Parameterizing a community metabolic model with the tryptophan overflow finding to predict cross-feeding between FW300-N2E3 and known tryptophan auxotrophs in the Oak Ridge groundwater community. [src: fw300_metabolic_consistency]
- Comparing WoM profiles across growth media to find which metabolites are constitutively produced and which are medium-dependent. [src: fw300_metabolic_consistency]

## Slots Into

- [[concepts/cross-database-concordance-of-metabolite-evidence]]: 17/21 testable metabolites were fully concordant, and the concordance is largely structural. [src: fw300_metabolic_consistency]
- [[concepts/metabolite-production-versus-utilization-discordance]]: tryptophan is produced but not utilized by the species. [src: fw300_metabolic_consistency]
- [[concepts/housekeeping-versus-substrate-specific-fitness-genes]]: the top 18 pleiotropic genes are amino acid biosynthesis enzymes, whereas about 370 genes are substrate-specific. [src: fw300_metabolic_consistency]
- [[concepts/reliability-of-species-level-bacdive-consensus-phenotypes]]: BacDive confidence ranges from n=50 to n=1 across the four discordances. [src: fw300_metabolic_consistency]
