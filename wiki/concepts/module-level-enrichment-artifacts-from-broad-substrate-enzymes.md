---
type: "Concept"
description: "How pathway-module enrichment can be driven by generic or broad-substrate KOs, and how per-KO step dissection (e.g. limonene degradation) corrects false-positive pathway calls."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md"]
---
# Module-level enrichment artifacts from broad-substrate enzymes

Module-level pathway enrichment can flag a pathway because one generic or broad-substrate KO (KEGG ortholog) is present, not because the pathway is. The clearest case is in the NEON metagenome-assembled genome (MAG) analysis, where per-KO step dissection overturned a limonene-degradation call. [src: neon_mag_functional_discovery] The evidence is one worked example from one report, plus a stated methodological lesson. Other reports supply contrasting cases where enrichment held up under checks.

## The limonene case

KEGG-module enrichment first flagged M00322 (limonene degradation, limonene to β-ketoadipate) as field-only-enriched. Per-step dissection showed that this framing is largely an artifact. The module enrichment hid large differences in which limonene-pathway step each MAG encodes. KEGG ko00903 carries five informative KOs for this dissection. [src: neon_mag_functional_discovery]

Two of those KOs are not specific to limonene:
- K00128 is an NAD-dependent aldehyde dehydrogenase (EC 1.2.1.3). It is a housekeeping enzyme present in essentially every aerobic organism. [src: neon_mag_functional_discovery]
- K14731 is ε-lactone hydrolase (EC 3.1.1.83). It is a broad-substrate late-pathway enzyme that opens lactone intermediates and is not limonene-exclusive. [src: neon_mag_functional_discovery]

### Classes of MAGs

| Class | MAGs | Content |
|---|---|---|
| GENERIC_ONLY | 43 | K00128 only. The limonene-degrader signal is a false positive. Includes all 14 Planktothrix and Dolichospermum MAGs [src: neon_mag_functional_discovery] |
| LATE_ONLY | 15 | K14731 ± K00128. These MAGs can process lactone intermediates but cannot initiate limonene oxidation [src: neon_mag_functional_discovery] |
| PARTIAL_NO_HYDROLASE | 2 | Both Bradyrhizobium. They carry the entry-point monooxygenase and lactone hydrolase but lack the diol-forming step [src: neon_mag_functional_discovery] |
| OTHER | 1 | A 13-2-20CM-66-19 MAG with only the Step 2 hydrolase K10533 [src: neon_mag_functional_discovery] |
| ENTRY_ONLY | 1 | A Rubrivivax MAG with K14733 and nothing downstream [src: neon_mag_functional_discovery] |
| FULL | 1 | A Mycobacterium MAG with entry, step2 and late steps, 5 KOs [src: neon_mag_functional_discovery] |

The report lists the LATE_ONLY MAGs as Sulfotelmatobacter (4), Palsa-465 (3), Palsa-1447 (3), Acidoferrum (1), 13-2-20CM-66-19 (1), Terracidiphilus (1), Rhizomicrobium (1), Palsa-295 (0, generic-only) and Rubrivivax (1). [src: neon_mag_functional_discovery]

### Consequences for the biological claims

- The report downgraded its novel claim for sub-Arctic palsa-peat Acidobacteriota. Their field-only KO is K14731, which also acts on caprolactam, various Baeyer-Villiger products and other ε-lactones. [src: neon_mag_functional_discovery] These organisms cannot initiate limonene catabolism. They can only process downstream intermediates that other community members or plant-litter lactones supply. [src: neon_mag_functional_discovery]
- None of the novel-genus MAGs carry the entry-point monooxygenase K14733. [src: neon_mag_functional_discovery]
- The apparent cyanobacterial signal at NEON PRLA (Prairie Lake, ND) came from 14 Planktothrix and Dolichospermum MAGs. It was driven entirely by K00128. [src: neon_mag_functional_discovery] These MAGs carry none of K14733, K07381, K07382 or K14731. [src: neon_mag_functional_discovery] The report says this fits the literature's framing of these organisms as terpene producers, not degraders. [src: neon_mag_functional_discovery]
- The only MAG with the full pathway is a [[entities/mycobacterium|Mycobacterium]] MAG. Mycobacterium has been the workhorse of cultivated limonene biocatalysis for about 20 years, so the report finds no lineage novelty there. [src: neon_mag_functional_discovery]
- [[entities/bradyrhizobium|Bradyrhizobium]] MAGs carry K14733 at field abundance comparable to cultured representatives. The report flags them as additional soil biocatalyst candidates, but they are not novel relative to the cultured accessory. [src: neon_mag_functional_discovery] Their partial-pathway KOs also occur in the cultured pangenome, so they are not field-only. [src: neon_mag_functional_discovery]

## General lessons

The report states the lesson directly. Module-level enrichment should be cross-checked with per-KO step assignment before biological conclusions are drawn. Broad-substrate housekeeping enzymes shared by dozens of pathways can drive spurious module enrichment by themselves. [src: neon_mag_functional_discovery]

A related caution concerns universal cellular machinery. Habitat enrichment of such modules usually reflects a taxonomic-abundance shift, for example Cyanobacteria over-represented in water. It does not usually reflect a new functional capability. [src: neon_mag_functional_discovery]

Definitions of "field-only" can also create artifacts. Ribosomal protein KOs appeared field-only in 52 of 54 cases. The report attributes this to the `is_core = false` definition in the [[entities/kbase-ke-pangenome|KE pangenome]], where paralogs that vary across species within a genus look missing. [src: neon_mag_functional_discovery] See also [[concepts/pathway-completeness-inference-from-ko-annotations-and-pleiotropic-enzymes]] and [[concepts/field-only-accessory-gene-content-absent-from-cultured-pangenomes]].

## Enrichments that were checked

Other reports checked their enrichments in different ways.

- The metal fitness atlas core enrichment stayed robust after duplicate-strain removal (OR=2.065, p=5.9e-141, against OR=2.083, p=4.3e-162 with all organisms). The report concludes it is not driven by Pseudomonas overrepresentation. [src: metal_fitness_atlas]
- The AMR co-fitness report calls organism-specific partner sharing a genuine structural property of genome organization, not an artifact of enrichment categories. [src: amr_cofitness_networks]
- The two-database double-signal resistance plasmid enrichment is only marginally significant. It is driven mainly by merD in the Tn21-family mer operon, and the test is underpowered because few double-signal resistance KOs have n ≥ 50. [src: comprehensive_metal_ecology]
- Pathway-overlap KO enrichment for cross-clade exchange is treated as a hypothesis-generating observation that needs architectural investigation. [src: gene_function_ecological_agora]

## Open Directions

- Re-run the other NEON module-level enrichments with per-KO step assignment, to find modules driven by one housekeeping KO.
- Test whether K14731 in the palsa-peat Acidobacteriota co-occurs with K14733-carrying community members, to check the partner-supply interpretation.
- Dissect the merD-driven mer operon enrichment KO by KO, with more double-signal KOs, to see whether it survives without merD (see [[entities/mercury-resistance-mer-genes]]).
- Compare field-only calls under alternative core definitions, to quantify how many ribosomal-style artifacts remain.
