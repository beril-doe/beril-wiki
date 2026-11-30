---
type: "Concept"
description: "Whether genera with high metal-gene density have more co-occurrence partners, what those partners look like, and how far the signal is independent of niche breadth; stops at causal assembly mechanisms."
sources: ["summaries/bacdive_metal_validation__REPORT.md", "summaries/bacdive_phenotype_metal_tolerance__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/enigma_carbon_census_1__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/microbeatlas_metal_ecology__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md"]
---
# Co-occurrence network structure and metal-tolerance guilds

This page asks whether genera with high metal-gene density have more co-occurrence partners, what those partners look like, and how much of the signal is independent of niche breadth. The evidence is one exploratory analysis in [[summaries/comprehensive_metal_ecology__REPORT]] using [[entities/microbeatlas]] networks. Metal-gene-rich genera have more positive partners in all three strata, and their soil partners are also metal-gene-rich. Niche breadth is correlated with the signal, so independence has not been shown, and the networks are too dense to support causal assembly claims. [src: comprehensive_metal_ecology]

## Literature Context

The candidate papers are mostly amplicon or metagenomic surveys of contaminated soils and related systems. They do not test whether genera with many metal-resistance genes have more co-occurrence partners. Their network results also point in different directions. In a comparison of contaminated and uncontaminated agricultural areas, the bacterial-fungal co-occurrence network was more complex in the contaminated area. It had more keystone taxa, and those taxa were completely different from the uncontaminated area's. The authors suggest that microorganisms adapt to long-term, moderate contamination through enhanced interactions [PMID 38800759](https://pubmed.ncbi.nlm.nih.gov/38800759/). In the Sedum alfredii phyllosphere, networks of the hyperaccumulating ecotype were more complex than those of the non-hyperaccumulating ecotype. The proportion of positive associations in the hyperaccumulator's bacterial networks rose with heavy metal concentration [PMID 40049897](https://pubmed.ncbi.nlm.nih.gov/40049897/). That comparison is between ecotypes, so it is not a pure exposure contrast. Against these, long-term mining-related contamination in northwestern China substantially reduced network complexity, with fewer nodes, edges and keystone taxa. The same study predicted more functions related to metal resistance and detoxification [PMID 42289642](https://pubmed.ncbi.nlm.nih.gov/42289642/). Metal exposure therefore does not simply make networks denser.

Several papers link metal tolerance to particular taxa or genes. Paddy soils along a Cu and Cd pollution gradient showed enrichment of metal-resistance genes. Chloroflexi lineages (AD3 and HSB_OF53-F07), Rokubacteriales and Nitrospira were identified as tolerant [PMID 37105465](https://pubmed.ncbi.nlm.nih.gov/37105465/). Paddy soils under long-term treated-wastewater irrigation showed co-occurrence of metal and antibiotic resistance genes, and Proteobacteria were the dominant hosts [PMID 37406708](https://pubmed.ncbi.nlm.nih.gov/37406708/). The other candidates cover chromium stress in a millet rhizosphere, biochar amendments, a synthetic consortium, zero-valent iron, and Zn in wetland fuel cells. They add little beyond the general point that stress and amendments reshape networks. Their abstracts do not address genus-level metal-gene density.

The corpus finding is that genera with higher metal-gene density had more significant positive partners in all three MicrobeAtlas strata. The PGLS β values were 138.4 for all samples, 134.0 for environmental samples and 210.5 for soil. This is largely novel, because none of these studies relates gene density to partner count across genera. It is also a different design: the corpus uses genus-level trait density in large survey networks, whereas the literature compares sites or ecotypes. The soil result, that metal-rich genera had partners richer in metal genes and enriched in Firmicutes (40.4% against 39.9% Proteobacteria in controls), is only loosely related to the literature. It is consistent with the idea of tolerant guilds in [PMID 37105465](https://pubmed.ncbi.nlm.nih.gov/37105465/). It differs in taxa from the Proteobacteria hosts in [PMID 37406708](https://pubmed.ncbi.nlm.nih.gov/37406708/), though that study concerns resistance-gene hosts in irrigated paddies, not co-occurrence partners.

The corpus signal is correlational, and it is correlated with niche breadth. The literature is also split on whether metal stress raises or lowers network complexity ([PMID 38800759](https://pubmed.ncbi.nlm.nih.gov/38800759/); [PMID 42289642](https://pubmed.ncbi.nlm.nih.gov/42289642/)). The corpus's non-causal, density-limited reading is therefore consistent with the field's uncertainty. It does not settle a mechanism for non-random assembly.

## Partner counts and metal-gene density

The report counted significant positive partners per genus, and metal-gene density predicted that count in every stratum. The networks covered 3,149–3,389 genera in three strata: all samples (n = 462,716), environmental (n = 382,483) and soil (n = 162,022). Edges came from hypergeometric tests (Veech 2013, FDR < 5%, FDR meaning false discovery rate) with phi coefficients. The report regressed z-scored metal-gene KO density (KO is KEGG ortholog) on partner count per genus with PGLS (phylogenetic generalized least squares). [src: comprehensive_metal_ecology]

- ALL: genera 3,389 → 1,572; β = 138.4, SE = 13.7, t = 10.08, p = 3.4×10⁻²³, λ = 0.599. [src: comprehensive_metal_ecology]
- ENV: genera 3,382 → 1,572; β = 134.0, SE = 13.8, t = 9.74, p = 8.5×10⁻²², λ = 0.625. [src: comprehensive_metal_ecology]
- SOIL: genera 3,149 → 1,547; β = 210.5, SE = 15.3, t = 13.78, p = 8.2×10⁻⁴¹, λ = 0.570. [src: comprehensive_metal_ecology]

The soil effect is the strongest, 2.5× the all-sample β. The association also held for weighted phi-degree (β = 15.2–16.5, p = 3.5×10⁻³²–9.9×10⁻³²) and for negative partners (all β = 27–45, p = 1.6×10⁻⁵–2.2×10⁻⁴). The negative-partner coefficient was smallest in soil (27.4, versus 39.5 for all and 45.3 for env). The report reads this, together with the soil enrichment in its primary analysis (β = −0.033, p = 0.007), as a hint that metal-gene-rich genera sit in more cooperative, less competitive soil networks. That is an interpretation, not a test. [src: comprehensive_metal_ecology]

## What the partners look like in soil

Partners of metal-gene-rich soil genera are themselves metal-gene-rich, which the report calls consistent with a metal-tolerance guild. The analysis compared the top-50 soil focal genera by metal-gene density (mean = 20.32 ko/Mb) with 50 phylum-matched controls of similar density (±0.5 SD of median = 7.95). Strong partners were those with φ > 0.3. [src: comprehensive_metal_ecology]

- Mean partner metal-gene density was 12.776 ± 3.884 ko/Mb for focal genera and 8.903 ± 1.792 ko/Mb for controls (Mann-Whitney U, U = 2005, p = 1.98×10⁻⁷). [src: comprehensive_metal_ecology]
- 56.1% of focal partners were in the top density quartile, against 26.3% for controls. [src: comprehensive_metal_ecology]
- The dominant partner phylum was Firmicutes (40.4%) for focal genera and Proteobacteria (39.9%) for controls. The phylum distributions differed (χ² = 113.74, p = 2.77×10⁻¹³). [src: comprehensive_metal_ecology]
- Focal and mean partner density correlated across all 100 genera (Spearman ρ = 0.604, p = 2.82×10⁻¹¹). [src: comprehensive_metal_ecology]

The Firmicutes bias is notable because Proteobacteria make up 43% of genera in the full PGLS table. The report notes that Firmicutes such as Bacillus and Clostridium are well represented in metal-contaminated soils and carry large metal-resistance gene sets, and it calls the pattern consistent with a metal-tolerance guild. It also takes the Firmicutes bias as a sign of non-random assembly, and proposes comparing mean focal-to-partner phylogenetic distance with a random null from the same network to test whether the guild is phylogenetically structured. [src: comprehensive_metal_ecology]

The guild is not strictly assortative. Within the top 50 the correlation is weaker (ρ = 0.284, p = 0.045), so some high-density genera still associate with lower-density partners. [src: comprehensive_metal_ecology]

## Limits: niche breadth and network saturation

Niche breadth (B_std) correlates with positive partner count (Spearman ρ = 0.33–0.37, p < 10⁻⁴⁰), so the signal is not independent of the primary niche-breadth predictor. The report says partial analyses controlling for B_std are needed before reading it as independent. It proposes regressing partner count on KO density with B_std as a covariate, to learn whether the signal is independent of or mediated by niche breadth. [src: comprehensive_metal_ecology] This fits the picture in [[concepts/metal-resistance-repertoire-breadth-and-ecological-niche-breadth]], where a separate report finds that metal resistance breadth is one of several phylogenetically structured predictors of niche breadth, not the sole driver. That report also finds that outlier species do not push genera into the high metal diversity category in a way that inflates the niche-breadth association. Its coefficient is a partial correlation after phylogenetic correction, not a causal estimate. It links inferred niche breadth to inferred metal tolerance capacity, not to confirmed physiology. [src: microbeatlas_metal_ecology]

All three networks are near-saturated, with 38–42% significant positive pairs and a mean of at least 1,200 partners per genus. Clustering coefficients, betweenness centrality and MPD/SES analysis were therefore not run, because these metrics degenerate in near-complete networks. Only 0.91% of significant positive soil pairs passed φ > 0.3. The positive-partner signal is a relative enrichment within a highly connected global network, not evidence of exclusive associations. Weighted phi-degree and partner count remain informative. [src: comprehensive_metal_ecology]

Co-occurrence is correlation. A related report states that co-occurrence suggests shared or exclusive niches but does not prove direct interaction. [src: genotype_to_phenotype_enigma] Another report cautions that high NMDC trait-condition correlations likely reflect compositional coupling, with shared genera driving both scores, rather than independent validation. [src: functional_dark_matter] See [[concepts/compositional-coupling-in-metagenomic-validation-of-carrier-abundance]].

## Related guild results

The pangenome report treats nifH-bearing nitrogen fixers as a separate ecological guild with different co-occurrence partners and environmental distribution. [src: pgp_pangenome_ecology] See [[entities/bacterial-nitrogen-fixation-nif-genes]]. In the ENIGMA Carbon Census, no broad cross-module modularity appeared. Its one positive co-occurrence signal lay within the broad aromatic-catabolism phenotype, not in co-assembly of distinct modules. [src: enigma_carbon_census_1]

## Tensions

- The BacDive validation report read its metal-tolerance score as capturing metal adaptation beyond phylogeny within the two most-sampled phyla. [src: bacdive_metal_validation] The BacDive phenotype report concluded that its phenotype signal was entirely captured by phylogenetic structure. [src: bacdive_phenotype_metal_tolerance] See [[concepts/phylogenetic-confounding-of-phenotype-metal-tolerance-associations]].

## Open Directions

- Regress partner count on KO density with B_std as a covariate, per stratum, to learn whether the co-occurrence signal is independent of or mediated by niche breadth.
- Compute mean phylogenetic distance between focal genera and their partners against a random null from the same network, to test whether the guild is phylogenetically structured.
- Repeat the partner characterisation at higher φ thresholds, since saturation made standard graph metrics unusable.
- Test whether the Firmicutes partner bias persists when Firmicutes focal genera are excluded, to separate guild effects from phylum effects.
