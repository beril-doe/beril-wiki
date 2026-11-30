---
type: "Concept"
description: "Using discordance between gene presence and family-level prevalence, plus core versus accessory placement, to infer horizontal gene transfer; limited by the proxy nature of the evidence."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md", "summaries/module_conservation__REPORT.md", "summaries/pangenome_openness__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/prophage_amr_comobilization__REPORT.md", "summaries/snipe_defense_system__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Horizontal transfer of storage-pathway genes inferred from pangenome core/accessory status

This page covers horizontal gene transfer of storage-pathway genes inferred from pangenome core/accessory status. The most developed case is phaC, the polyhydroxyalkanoate (PHA) synthase gene, where 311 species carry phaC despite sitting in families with <20% phaC prevalence, and 60.1% of those carry it as accessory versus 32.3% across all phaC carriers. The evidence is a proxy: the report itself proposes a gene tree to test it directly. [src: phb_granule_ecology] Other reports use accessory status in the same way. See also [[concepts/core-versus-accessory-partitioning-of-gene-functions-and-trait-genes]].

## Literature Context

The candidate papers show that horizontal gene transfer (HGT) of polyhydroxyalkanoate (PHA) genes has been inferred many times, mostly by phylogenetic methods rather than by core/accessory placement. A comparison of 253 sequenced genomes found discrepancies between the phaA, phaB and phaC trees, which suggested that HGT may be a major contributor to PHA pathway evolution. Twenty four organisms were found to be involved in HGT [PMID 17113245](https://pubmed.ncbi.nlm.nih.gov/17113245/). A Halomonas sp. TD01 comparative genomics study found that PHA synthase, depolymerase, regulator and phasin showed different HGT events between strains. This was an in silico analysis of one draft genome and its relatives [PMID 22040376](https://pubmed.ncbi.nlm.nih.gov/22040376/). In Betaproteobacteria (66 genomes), the organization of PHA gene clusters pointed to an influence of HGT [PMID 30062554](https://pubmed.ncbi.nlm.nih.gov/30062554/).

Several papers give more direct or lineage-specific evidence. In 859 Pseudomonas genomes, several phaC genes lay inside putative genomic islands, phages and plasmids, which supports acquisition by multiple horizontal routes [PMID 40674104](https://pubmed.ncbi.nlm.nih.gov/40674104/). In SAR11, Pha proteins sat on a long branch. The authors reported an origin at the common ancestor of the brackish IIIa and freshwater LD12 subclades, followed by horizontal transfer within SAR11 [PMID 40305681](https://pubmed.ncbi.nlm.nih.gov/40305681/). A Halovibrio sp. HP20-59 genome showed a phaC with 91% similarity to Halovibrio variabilis and 89% similarity to the Vreelandella genus, which the authors say suggests possible HGT of the cluster [PMID 41520089](https://pubmed.ncbi.nlm.nih.gov/41520089/). An extracellular depolymerase (PhaZ) gene in Alteromonas was present in 4/20 strains examined. Its differing genomic context suggested transfer after a certain degree of species division [PMID 40500476](https://pubmed.ncbi.nlm.nih.gov/40500476/). In Accumulibacter, ancestral genome reconstruction identified 135 laterally derived genes, including some in glycogen and PHA metabolism [PMID 27128993](https://pubmed.ncbi.nlm.nih.gov/27128993/). A Himalayan isolate survey suggested possible HGT of phaC among distant taxa from partial phaC phylogenies [PMID 29912320](https://pubmed.ncbi.nlm.nih.gov/29912320/).

The hub's inference of phaC transfer is consistent with this literature in direction. The hub reports 311 putative acquisitions, and 60.1% of those species carry accessory phaC, against 32.3% across all phaC-carrying species. The hub also names Pelagibacteraceae, with 13 putative acquisitions, as a recipient lineage. That fits the SAR11 phylogenetic evidence for within-clade transfer [PMID 40305681](https://pubmed.ncbi.nlm.nih.gov/40305681/). Likewise, the wider Pseudomonas and Halomonas results agree that PHA genes move between lineages [PMID 40674104](https://pubmed.ncbi.nlm.nih.gov/40674104/), [PMID 22040376](https://pubmed.ncbi.nlm.nih.gov/22040376/). The hub's contribution is new in scale. It uses pangenome-wide family prevalence and core/accessory status as proxies across many families, where the candidate papers use trees or mobile-element context in selected genomes.

The candidates also show why the proxy is only indirect. The tree-based and mobile-element studies used evidence the hub lacks: incongruent gene trees and islands, phages or plasmids [PMID 17113245](https://pubmed.ncbi.nlm.nih.gov/17113245/), [PMID 40674104](https://pubmed.ncbi.nlm.nih.gov/40674104/). A Paracoccaceae study found PHA genes in the soft-core genome of a family with extensive mobile-element evidence of HGT. That study did not test whether the PHA genes themselves were transferred [PMID 41276040](https://pubmed.ncbi.nlm.nih.gov/41276040/). It therefore does not contradict the hub, but it shows that gene placement and lineage-level HGT are separate questions. The hub's own proposed phaC gene tree against species tree test follows the approach of these phylogenetic studies and would settle the question directly.

## How the proxy is built

The phaC analysis calls a gene cluster core if it is present in >90% of genomes within a species, and accessory otherwise. A putative acquisition is a species that carries phaC although its family has <20% phaC prevalence. A putative loss is a species that lacks phaC in a family with >80% prevalence. [src: phb_granule_ecology] Core/accessory labels depend on species-level pangenome calling (motupan), so the same gene can have a different conservation status in different species. [src: prophage_amr_comobilization]

## The phaC case

The report identifies 311 potential phaC acquisition events and 278 potential loss events. Among the 311 discordant phaC-positive species, 60.1% carry phaC as accessory, against 32.3% across all phaC-carrying species. The report reads this as strong support for horizontal acquisition, because recently transferred genes have not yet been fixed in the core genome. It calls this the first systematic quantification of phaC HGT frequency. Overall, 5,371 species carry core phaC and 1,959 carry accessory phaC, and some species carry both. [src: phb_granule_ecology]

The report cites Kalia et al. (2007) and Catone et al. (2014) as documenting phaC HGT in individual species. It also cites Cai et al. (2011) for distinct HGT patterns among PHA pathway genes in Halomonas. The pangenome result is presented as consistent with these single-species studies. [src: phb_granule_ecology]

| Family | Putative phaC acquisitions | Family phaC prevalence |
|---|---|---|
| Lachnospiraceae | 38 [src: phb_granule_ecology] | 3.1% [src: phb_granule_ecology] |
| Chitinophagaceae | 22 [src: phb_granule_ecology] | 12.4% [src: phb_granule_ecology] |
| Pelagibacteraceae | 13 [src: phb_granule_ecology] | 5.3% [src: phb_granule_ecology] |
| Enterobacteriaceae | 11 [src: phb_granule_ecology] | 2.3% [src: phb_granule_ecology] |
| Planococcaceae | 10 [src: phb_granule_ecology] | 12.8% [src: phb_granule_ecology] |

The report takes the spread across Lachnospiraceae, Chitinophagaceae, Pelagibacteraceae and Enterobacteriaceae as showing a widespread phenomenon. High accessory fractions in SAR324, Bacillota_A and Eremiobacterota suggest these lineages are active recipients of phaC. [src: phb_granule_ecology]

## Other uses of accessory status as an HGT signal

These readings are interpretations of accessory status, not direct tests.

- Nearly the whole *Klebsiella pneumoniae* resistome is accessory: 1,115 antimicrobial resistance (AMR) gene clusters, of which only 7 are core. The report reads this as HGT-driven variation in clinical settings. [src: amr_environmental_resistome] See [[entities/klebsiella-pneumoniae]].
- A different report suggests that putatively acquired AMR genes are more often inherited clonally within lineages than acquired at random by HGT. [src: amr_strain_variation] This **limits** a simple reading of accessory status as transfer.
- Accessory-enriched defense systems have singleton fractions 1.5–1.8× above the 37.9% background baseline. The report reads this as consistent with active transfer through mobile genetic elements. [src: phage_defense_arsenal]
- SNIPE's patchy distribution across many phyla and families is read as consistent with HGT of defense islands. [src: snipe_defense_system]
- Costly but dispensable genes are interpreted as HGT debris, including insertion sequences, prophage remnants, transposases and defense systems that are not conserved across the species pangenome. [src: costly_dispensable_genes]
- Accessory module families may be horizontally transferred functional units or niche-specific operons. This is stated as a hypothesis. [src: module_conservation]
- In plant microbiome work, a subclade result is read as supporting plant adaptation by horizontal acquisition of accessory gene clusters in any phylogenetic background. [src: plant_microbiome_ecotypes]
- Strong GC deviation (|z| > 2) affects 9.2% of truly dark genes versus 4.0% of annotation-lag genes, consistent with recent HGT outpacing annotation databases. [src: truly_dark_genes]
- Benzerara et al. (2026) is cited as direct evidence of recent Cyanobacteria to Gammaproteobacteria transfer of the ccyA gene. [src: gene_function_ecological_agora]

## Contrary evidence and limits

Core placement can argue against transfer. Plant growth promoting (PGP) genes are predominantly core, which the report says runs counter to the HGT narrative in the PGPB literature. The exception is pqqD, which is 55.5% core versus 63–81% for other PGP genes. It has the highest singleton fraction, 27.5%, suggesting occasional horizontal spread as a standalone gene. [src: pgp_pangenome_ecology]

Openness being uncorrelated with environment effects is read as consistent with HGT being opportunistic rather than ecologically directed. [src: pangenome_openness]

The proxies have stated weaknesses.

- GC deviation is an imperfect HGT indicator. It can also reflect gene-specific composition biases, such as in membrane proteins, or amelioration over time. [src: truly_dark_genes]
- Without GeNomad mobile-element annotations, one report assessed HGT indirectly. It found strong transposase co-occurrence but lower-than-baseline singleton enrichment, which the report says shows the limits of proxy approaches. [src: plant_microbiome_ecotypes]
- The phaC report itself proposes a direct test, replacing the core/accessory proxy. [src: phb_granule_ecology]

## Open Directions

- Reconstruct a phaC gene tree and compare it with the species tree to find incongruent branches. This tests whether the 311 discordant species are true acquisitions rather than proxy artefacts.
- Check the 60.1% versus 32.3% accessory contrast with a different core threshold than >90%. This would show whether the result depends on the motupan calling noted in the limits.
- Apply the family-prevalence discordance test to other PGP genes, starting with pqqD. This would show whether discordance explains its low core fraction.
- Add mobile-element annotations such as GeNomad to the phaC acquisition set. This would resolve the mixed transposase and singleton signal.
