---
type: "Concept"
description: "Whether deep-subsurface bacteria show higher amino-acid biosynthetic pathway completeness (self-sufficiency), as measured in cultured genomes; includes ceiling and quality-filter caveats and stops at the cultured clay cohort."
sources: ["summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/discoveries.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/nmdc_community_metabolic_ecology__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md"]
---
# Biosynthetic self-sufficiency as a deep-subsurface adaptation

Biosynthetic self-sufficiency is proposed as the canonical deep-subsurface adaptation. In cultured genomes of the KBase Data Lakehouse, the clay-confined cohort does not show higher amino-acid pathway completeness than soil baselines. The evidence is weak in power and limited by a ceiling in the metric. [src: clay_confined_subsurface] The page stops at the cultured clay cohort. See also [[concepts/genome-streamlining-and-genome-size-in-ecological-specialists]] and [[concepts/cultivation-bias-in-genome-collections-versus-uncultivated-lineages]].

## The hypothesis

The Beaver & Neufeld (2024) synthesis claims biosynthetic self-sufficiency, exemplified by Ca. Desulforudis audaxviator (Becraft 2021), is the canonical adaptation of deep-subsurface life. [src: clay_confined_subsurface] The Becraft genome suggested complete self-sufficiency, with all genes for carbon and nitrogen fixation and all amino acid biosynthesis pathways. [src: bacillota_b_subsurface_accessory] See [[entities/candidatus-desulforudis-audaxviator]].

## Support from genome expansion

One report reads the expanded gene content of [[entities/bacillota-b]] as consistent with this hypothesis and with the non-streamlined Becraft genome. Deep-clay Bacillota_B encode ~25% more orthogroups than soil congeners. [src: bacillota_b_subsurface_accessory] The within-Bacillota_B eggNOG OG (ortholog group) count is 2,771 versus 2,233 (d=+1.32, p=0.009). [src: discoveries] This is gene-content expansion, not a direct measure of amino-acid pathway completeness.

## Direct test with GapMind completeness

Pathway completeness was scored with [[entities/gapmind]] across 18 amino-acid pathways. The tests were two-sided Mann–Whitney U with Cohen's d. Unfiltered, deep-clay completeness was not above soil baseline: mean 16.2/18 versus 16.7/18 (p=0.15, d=−0.17). After a CheckM filter (≥80% completeness, ≤5% contamination) it fell below baseline. [src: clay_confined_subsurface] Shallow clay was higher than baseline.

| Comparison | Filter | n (cohort, baseline) | Mean (cohort, baseline) | d | p |
|---|---|---|---|---|---|
| anchor_deep vs baseline | unfiltered | 9, 150 | 16.22, 16.66 | −0.17 | 0.153 [src: clay_confined_subsurface] |
| anchor_shallow vs baseline | unfiltered | 30, 150 | 17.87, 16.66 | +0.52 | 0.006 [src: clay_confined_subsurface] |
| anchor_deep vs baseline | CheckM≥80 | 6, 137 | 15.50, 17.14 | −0.84 | 0.009 [src: clay_confined_subsurface] |
| anchor_shallow vs baseline | CheckM≥80 | 30, 137 | 17.87, 17.14 | +0.43 | 0.029 [src: clay_confined_subsurface] |
| anchor_deep vs baseline | within Bacillota_B | 4, 19 | 16.50, 16.79 | −0.13 | 0.073 [src: clay_confined_subsurface] |

Within Bacillota_B, deep-clay completeness was not significantly higher than baseline (16.5 versus 16.8, p=0.07). The report attributes the shallow-clay excess almost certainly to cultivation-quality selection among agricultural isolates. [src: clay_confined_subsurface]

## Interpretation

The report concludes that the archetype holds for uncultivated MAG (metagenome assembled genome) or single-cell lineages such as Ca. Desulforudis audaxviator. It does not propagate to the cultivable cohort in the Lakehouse. It reads the negative result as an absence of extreme self-sufficient lineages from the cultured cohort. Those lineages are characteristically uncultivated. [src: clay_confined_subsurface] A related digest states that the Tian et al. 2020 streamlining pattern for Patescibacteria/CPR (candidate phyla radiation) does not generalize to cultivable subsurface Firmicutes. It frames streamlining as specific to CPR episymbiotic life. Cultivable subsurface Firmicutes show the opposite pattern. [src: discoveries] The report also cites Props et al. 2019, who document expansion and positive selection in oligotrophic engineered cooling water. It cites Cortez et al. 2022, who show streamlining is acidophile-specific. [src: clay_confined_subsurface]

## Caveats

- The deep cohort has n=9 genomes. Only large effects (Cohen's d > 0.7) are reliably detectable in unfiltered comparisons. [src: clay_confined_subsurface]
- Marginal p-values, such as the within-Bacillota_B p=0.07, are descriptive. [src: clay_confined_subsurface]
- The 18-pathway universe saturates near 18 for most cultivable bacteria, so resolution at the upper end is limited. [src: clay_confined_subsurface] Most cultured organisms reach 17–18/18 regardless of habitat, leaving little room for a positive signal. [src: clay_confined_subsurface]
- GapMind completeness measures gene presence, not expression. [src: nmdc_community_metabolic_ecology]
- Amino-acid completeness depends on accessory pangenome genes for a substantial fraction of bacteria. [src: pathway_capability_dependency]
- A separate report finds amino-acid auxotrophies concentrated in nutrient-rich environments. [src: metabolic_capability_dependency] It reads variable pathways as retained independence in some populations and loss in others. [src: metabolic_capability_dependency]

## Tensions

- Expanded gene content in deep-clay Bacillota_B (+25% orthogroups) fits self-sufficiency. [src: bacillota_b_subsurface_accessory] Direct GapMind completeness is not higher, and is lower after CheckM filtering. [src: clay_confined_subsurface]

## Next steps proposed by the report

The report proposes ingesting deep-subsurface MAGs from Mont Terri, Olkiluoto, MX-80 bentonite and Oak Ridge. It would then re-run the tests to see whether self-sufficiency emerges once rock-attached and uncultivated lineages are present. It also proposes a finer-grained metric: presence of all standard amino-acid biosynthesis EC (Enzyme Commission) numbers in eggNOG, as a sensitivity check. [src: clay_confined_subsurface]

## Open Directions

- Ingest the deep-subsurface MAGs named above and re-run the comparison, to close the gap that uncultivated lineages are missing from the cultured cohort.
- Apply the EC-number metric to the same genomes, to test sensitivity beyond the saturated 18-pathway ceiling.
- Compare MAG-derived and cultured genomes within Bacillota_B at matched quality, to separate cultivation bias from true habitat signal.
