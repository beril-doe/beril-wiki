---
type: "Concept"
description: "Covers whether genomes carrying one catabolic capacity tend to carry others, whether capacities form portable modules, and the effect-size methods used to test this; it stops at genome-level presence data."
sources: ["summaries/enigma_carbon_census_1__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/prophage_ecology__REPORT.md"]
---
# Co-occurrence and modularity of catabolic capacities across genomes

This page covers whether genomes carrying one catabolic capacity tend to carry others, whether capacities form portable modules, and the effect-size methods used to test this. It stops at genome-level presence data. The main evidence is one census, the ENIGMA Carbon Census, which finds specialists and no broad cross-module modularity. [src: enigma_carbon_census_1]

## Literature Context

The candidate papers are mostly genome-level descriptions of aromatic catabolism in single taxa. They say little about whether capacities co-occur across many genomes. Several show that aromatic degradation is concentrated in particular lineages and is often carried on mobile or clustered genetic elements. In the genus Rhodococcus, a pan-genome of 109 high-quality genomes found that every member had at least one gene in the benzoate degradation pathway, while biphenyl degradation was mainly restricted to strains closely related to the authors' isolates [PMID 38376357](https://pubmed.ncbi.nlm.nih.gov/38376357/). In 164 Pseudomonas putida strains, protocatechuate and phenylacetate degradation were widely conserved. Capacities for ferulate, phenol and cresols varied markedly between strains [PMID 41919942](https://pubmed.ncbi.nlm.nih.gov/41919942/). Comparative work on marine Roseobacters likewise lists aromatic compound degradation among genes shared across the clade [PMID 17526795](https://pubmed.ncbi.nlm.nih.gov/17526795/).

Some papers describe several catabolic modules in one genome. Pseudomonas putida CSV86 carries genes for naphthalene, salicylate, benzoate, benzylalcohol, p-hydroxybenzoate, phenylacetate and p-hydroxyphenylacetate degradation on its chromosome. The naphthalene genes sit in a proposed genomic island, which is consistent with transferability [PMID 24475028](https://pubmed.ncbi.nlm.nih.gov/24475028/). That is a single draft genome. In Mycobacterium vanbaalenii PYR-1, high-molecular-weight PAH degradation is proposed to feed the beta-ketoadipate pathway through protocatechuate [PMID 18421421](https://pubmed.ncbi.nlm.nih.gov/18421421/). In the 31 reconstructed subseafloor Chloroflexi genomes, most genomes simultaneously contained degradation pathways for complex carbohydrates, detrital protein, aromatic compounds and hydrogen. The authors link this to acetogenesis [PMID 32372496](https://pubmed.ncbi.nlm.nih.gov/32372496/). These are uncultured, reconstructed genomes, and the paper does not test pairwise co-occurrence statistically. Horizontal transfer is also suggested for the anaerobic hydroxyhydroquinone pathway. Mobile elements flank some of its clusters, and the pathway was detected in only a few Proteobacteria genomes [PMID 30884168](https://pubmed.ncbi.nlm.nih.gov/30884168/).

The corpus result fits the clade-structure picture. In the ENIGMA Carbon Census, among genomes carrying at least one of the 8 aromatic/alkaloid capacities, 675 carry exactly one and only 18 carry three or more. Only 25/3109 genomes carry both an aromatic and a non-aromatic capacity. The report reads versatility as a clade trait, concentrated in Burkholderiales. This agrees with the taxon-restricted distributions seen in Rhodococcus and P. putida, where capacities vary with phylogeny and strain [PMID 38376357](https://pubmed.ncbi.nlm.nih.gov/38376357/), [PMID 41919942](https://pubmed.ncbi.nlm.nih.gov/41919942/). The report's within-aromatic co-occurrence, explained by a shared lower pathway, matches the funnel into protocatechuate and the beta-ketoadipate route described for PYR-1 [PMID 18421421](https://pubmed.ncbi.nlm.nih.gov/18421421/).

The corpus is in partial tension with the multi-pathway genomes. Chloroflexi genomes combining aromatic, carbohydrate and protein degradation [PMID 32372496](https://pubmed.ncbi.nlm.nih.gov/32372496/) and the mobile-element evidence [PMID 24475028](https://pubmed.ncbi.nlm.nih.gov/24475028/) suggest portable modules. The corpus finds no broad cross-module modularity, but its test is limited to 15 cross-block pairs. It extends the literature by supplying effect sizes (Haldane odds ratio and Jaccard index) across thousands of genomes. None of the candidates reports such measures. The phenylethylamine×aromatic enrichment (OR 2.84 and 3.37) has no direct counterpart in these papers. It is a single-dataset result, and gene proximity was not examined.

## Specialists dominate the ENIGMA census

Callable catabolic capacity in the census is concentrated in Burkholderiales and is a specialist trait. Among genomes carrying at least one of the 8 aromatic/alkaloid capacities, 675 are specialists with exactly 1 capacity. Only 18 are generalists with 3 or more capacities, and the maximum is 4. Versatility is right-skewed, with mean ~1.19, median 1 and maximum 4 capacities per genome. [src: enigma_carbon_census_1] See also [[entities/burkholderiales]] and [[concepts/taxonomic-distribution-of-aromatic-compound-catabolism]].

Generalists cluster in Paraburkholderia (5), Burkholderia (4), Hydrogenophaga (2) and scattered Burkholderiaceae. The report reads this as versatility being a clade trait, not a widely portable module. Per-clade conservation shows compound-specific clade specialization, not a shared generalist toolkit. [src: enigma_carbon_census_1]

The conservation fractions come only from depot genomes that already carry some catabolic call. They describe specialization within the called set, not absolute genus prevalence. [src: enigma_carbon_census_1]

## Cross-module co-occurrence is near zero

Cross-module co-occurrence is near zero in share terms. Jaccard is about 0, and only 25 of 3109 genomes carry both an aromatic and a non-aromatic capacity. That is 0.8% of genomes. The report's verdict is no broad cross-module modularity. Its one positive signal is aromatic-derived, so it reflects co-occurrence within the broad aromatic-catabolism phenotype, not co-assembly of distinct modules. [src: enigma_carbon_census_1]

Within the aromatic block, the six callable aromatics share one lower pathway and co-occur. [src: enigma_carbon_census_1] See [[entities/ketoadipate-pathway]].

### The phenylethylamine exception

A Haldane odds ratio shows a modest phenylethylamine×aromatic enrichment (OR ≈ 2.8–3.4). The report calls this aromatic-derived, not evidence for portable module sets. [src: enigma_carbon_census_1] Two pairs carry the signal:

- 4-hydroxybenzaldehyde with phenylethylamine: OR 2.84 (95% CI 1.49–5.40, q=0.035, n11=11). [src: enigma_carbon_census_1]
- Phthalic acid with phenylethylamine: OR 3.37 (95% CI 1.46–7.75, q=0.071, n11=6). [src: enigma_carbon_census_1]

Phenylethylamine goes by amine oxidation to phenylacetate and the phenylacetyl-CoA (paa) pathway. That route is mechanistically separate from the β-ketoadipate funnel. The report calls the enrichment expected, because versatile aromatic degraders tend to carry both. Even for these pairs Jaccard stays ≈ 0.04, so only ~4% of genomes with either capacity carry both. [src: enigma_carbon_census_1]

## Effect-size methods

The census first used the φ coefficient. φ compresses toward zero when a capacity is rare, and most capacities occur in tens to hundreds of 3109 genomes. That can hide a real multiplicative enrichment. A follow-up (NB05b) recomputed a Haldane-corrected odds ratio with 95% CI (confidence interval) and the Jaccard index from the saved 2×2 counts, with no Spark re-run. The outputs are two 28-row tables, one with φ, p and q and one with the odds ratios and Jaccard. [src: enigma_carbon_census_1]

| Pair class | Result |
|---|---|
| Within-aromatic | Median OR 1.12; 3/10 pairs with CI entirely > 1; median Jaccard 0.026 [src: enigma_carbon_census_1] |
| Within-other | Median OR 7.43; 1/3 positive, driven by Haldane correction on near-zero counts [src: enigma_carbon_census_1] |
| Cross-block (distinct lower pathways) | Median OR 2.28; 4/15 with CI > 1; median Jaccard ≈ 0 [src: enigma_carbon_census_1] |

## Related co-occurrence results in other gene sets

These results come from other gene sets. They do not test catabolic modularity.

- Prophage modules show more co-occurrence. Across 15 phylogenetically stratified species (one per phylum, max 300 genomes each, 200 null permutations), 44/95 module-species tests (46.3%) were significantly above chance (z > 1.96, one-tailed). [src: prophage_ecology] The report calls this the first large-scale empirical validation of the modular theory of phage evolution at the pangenome level. [src: prophage_ecology] Modules show environment effects beyond phylogeny but lineages do not, which suggests modular exchange. [src: prophage_ecology] See [[concepts/modular-architecture-and-co-occurrence-of-prophage-genes]].
- Defense systems: the phage_defense_arsenal report flags R-M Type II × Gabija (OR = 24) for mechanistic follow-up. [src: phage_defense_arsenal] See [[concepts/defense-system-co-occurrence-syndromes-and-defense-islands]].
- Plant-growth-promoting (PGP) genes: across 11,272 species with at least one PGP gene, 8 of 10 focal-gene pairs were significantly associated after BH-FDR (Benjamini-Hochberg false discovery rate) correction. [src: pgp_pangenome_ecology] See [[concepts/co-occurrence-of-plant-growth-promoting-genes-and-trait-guilds]].

## Tensions

- Co-occurrence can reflect general capacity, not a specific link. In the PGP report, tyrosine-pathway completeness, used as a negative control, predicted ipdC presence at similar effect size (OR = 3.62, p = 2.3e-11). [src: pgp_pangenome_ecology] The report concludes that autonomous trp biosynthesis capacity does not predict ipdC prevalence within soil species. [src: pgp_pangenome_ecology] It says a better test must control for genome completeness (size, COG coverage) or genome-wide pathway completeness. [src: pgp_pangenome_ecology] See [[concepts/aromatic-amino-acid-biosynthesis-and-auxin-pathway-gene-coupling]].
- Presence is not rate. KO (KEGG ortholog) presence/absence says whether an organism can use a substrate, not how fast, and the genotype_to_phenotype_enigma report calls this a fundamental biological limitation, not a data problem. [src: genotype_to_phenotype_enigma]

## Open Directions

- Repeat the census co-occurrence test with a genome-size or total-pathway-completeness covariate. This would show whether the phenylethylamine×aromatic enrichment and the PGP associations reflect general metabolic capacity.
- Compute pair statistics against a phylogeny-aware null, such as within-genus permutation. This would separate clade-trait co-occurrence from portable modules in Burkholderiales.
- Denominate conservation over all genomes of each genus, not only genomes with a catabolic call. This would give absolute prevalence.
- Report Jaccard beside every odds ratio, and apply the same effect-size pair to the defense-system pairs (R-M Type II × Gabija) to check that large ORs are not driven by near-zero counts.
- Look for plasmid or island context around the rare cross-block genomes (25 of 3109) to see whether any catabolic capacity moves as a unit.
