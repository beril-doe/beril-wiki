<!-- tension-hash: 4bae210df27134a8 -->
# Metal Genes in AMR Catalogs: Abundant and Enriched, or Near-Null?

Metal resistance genes make up a large share of what AMR (antimicrobial resistance) catalogs count, so AMR totals are not purely antibiotic resistance. The disagreement is that one project reports metal genes as abundant in AMR catalogs and enriched in COG P, while another treats them as a near-null category (β ≈ 0) in its niche-ecology work. This matters because it is unclear whether metal genes should be read together with other AMR genes or separately. Concept page: [[concepts/metal-resistance-genes-within-amr-catalogs]].

## Evidence Sides

**Side A: metal genes are abundant and enriched**

- Metal genes are abundant in AMR catalogs. [src: amr_pangenome_atlas]
- Metal genes are enriched in COG P. [src: amr_pangenome_atlas]

**Side B: metal genes are a near-null category in niche ecology**

- In the niche-ecology work, metal genes are a near-null category, with β ≈ 0. [src: comprehensive_metal_ecology]
- This is a near-null result and is kept as such. It is not a finding that metal genes are absent from catalogs.

## Possible Reconciliations

- **Hypothesis 1: different questions.** Abundance and enrichment in catalogs describe what a catalog contains. A β near zero in the niche-ecology work describes a different relationship. Both could hold at once. This is untested.
- **Hypothesis 2: different gene sets or definitions.** The two projects may define "metal genes" differently, so the categories may not match. This is untested.
- **Hypothesis 3: different analysis frames.** The catalog counts and the niche-ecology estimate may use different units or comparison groups, so the two results may not be directly comparable. This is untested.

None of these is established, and neither side is preferred.

## Resolving Work

- Data: the metal gene lists used by `amr_pangenome_atlas` and `comprehensive_metal_ecology`. Method: compare their membership directly. Question: do both projects mean the same set of genes?
- Data: the COG P enrichment in `amr_pangenome_atlas`. Method: rerun the enrichment with the gene set used in the niche-ecology work. Question: does the enrichment persist under that definition?
- Data: the niche-ecology model inputs. Method: refit with the catalog's metal gene set. Question: does β stay near 0?
- Data: both projects' outputs on shared genomes. Method: tabulate catalog abundance beside the niche-ecology estimate for the same genomes. Question: do high-abundance genomes differ in the niche-ecology result?
- Data: the niche-ecology null result. Method: report its uncertainty alongside the catalog counts. Question: is β ≈ 0 a precise null or an imprecise estimate?
