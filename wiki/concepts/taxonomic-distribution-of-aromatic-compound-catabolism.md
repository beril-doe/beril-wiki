---
type: "Concept"
description: "How predicted or enriched aromatic and phthalate degraders cluster in clades such as Burkholderiales, and whether versatility is a clade trait; inferred from genomes and taxonomy only."
sources: ["summaries/enigma_carbon_census_1__REPORT.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/lignin_community_enrichment__REPORT.md", "summaries/neon_mag_functional_discovery__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/pseudomonas_carbon_ecology__REPORT.md"]
---
# Taxonomic distribution of aromatic-compound catabolism

This page covers how aromatic and phthalate degraders cluster in clades such as [[entities/burkholderiales]], and whether versatility is a clade trait. It rests on genomes and taxonomy only. The ENIGMA Carbon Census supports clade concentration but not a portable generalist toolkit. [src: enigma_carbon_census_1] The lignin-enrichment data give taxon labels, abundances and literature roles. They do not test clade concentration, so they are weaker evidence here.

## Genome-based evidence for clade concentration

Callable catabolic capacity in the census is concentrated in Burkholderiales and is a specialist trait. The census counts 675 single-capacity genomes against 18 generalists with at least 3 capacities. Burkholderiales dominate utilizer counts. The high-versatility genera Polaromonas, Alcaligenes, Burkholderia, Paraburkholderia, Comamonas and Hydrogenophaga cluster in that order. [src: enigma_carbon_census_1]

Generalist genome chassis concentrate in Paraburkholderia (5), Burkholderia (4) and Hydrogenophaga (2). The report says this is the same clade that dominates the versatility ranking. It reads this as showing that versatility is a clade trait, not a widely portable module. [src: enigma_carbon_census_1]

Per-clade conservation shows compound-specific clade specialization, not a shared generalist toolkit. These fractions are counted only among depot genomes that already carry some catabolic call. They describe specialization within that called set, not absolute genus prevalence. [src: enigma_carbon_census_1] Examples from the report:
- Castellaniella and Hylemonella carry 3-hydroxybenzoic-acid capacity in ~100% of such genomes. [src: enigma_carbon_census_1]
- Novosphingobium and Sphingobium carry 4-hydroxybenzaldehyde capacity at ~92–100%. [src: enigma_carbon_census_1]
- Paenarthrobacter carries phthalic-acid capacity at 100%. [src: enigma_carbon_census_1]
- Comamonas carries 3-hydroxybenzoate capacity at 92% and 4-hydroxybenzaldehyde capacity at 85%. [src: enigma_carbon_census_1]

Capacity breadth across the chassis is led by 3-hydroxybenzoic acid (296 genomes, 53 genera) and salicylic acid (197 genomes, 28 genera). Abscisic acid is a 2-genome edge case. [src: enigma_carbon_census_1]

## Phthalate and terephthalate degraders

The report calls terephthalate and phthalate catabolism the best-characterized necromass aromatic catabolism in the census. Terephthalate goes through terephthalate dioxygenase to protocatechuate. Its degraders concentrate in Pseudomonadota (Ideonella and Comamonas) and in actinobacteria. The report says the literature supports Burkholderiales and Comamonadaceae dominance best for phthalate and terephthalate catabolism, and that this matches its versatility ranking. [src: enigma_carbon_census_1]

Of the 8 ENIGMA-isolate-callable compounds, only 2 are necromass-sourced: terephthalic and phthalic acid. Both are phthalate-class aromatics with Actinomycetota-heavy utilizers. [src: enigma_carbon_census_1] See [[concepts/confounding-of-compound-source-with-chemical-class]].

## Predicted isolate placements

The isolate deliverable gives 494 strain placements on the [[entities/gtdb]] taxonomy, covering 359 distinct strains. By certainty tier, 64 are high-certainty gene-complete-pathway Tier 2, 387 are medium-certainty Tier 2 pathway, and 43 are medium-certainty Tier 3 signature enzyme. [src: enigma_carbon_census_1]

Predicted utilizers concentrate in Pseudomonadota and Burkholderiales. Pseudomonadales and Sphingomonadales add to specific compounds. One example is 47 Sphingomonadales strains for 4-hydroxybenzaldehyde. [src: enigma_carbon_census_1]

The report judges its hypothesis H4 (tier-stratified, phylogenetically concentrated isolate predictions per compound) partially supported. Support is strong for the 8 ENIGMA-isolate-callable compounds. H4 is null for the other 75 compounds, which are Tier 0 with no isolate-level placement. [src: enigma_carbon_census_1]

## Enrichment and trait-based evidence

In the lignin enrichment, Comamonas is 0.1% in base and 3.6–5.1% in Round 2 groups, a 17–51x enrichment. The report describes Comamonas as an aromatic compound degrader. It is enriched in L in the L-versus-LC comparison (CLR effect -6.8; CLR is centered log-ratio). The report says this later-passage enrichment aligns with Kanokratana et al. (2018), who found Comamonas as a major genus in Napier-grass-enriched lignocellulose-degrading consortia. [src: lignin_community_enrichment] See [[entities/comamonas]].

Other taxa also rose under lignin enrichment. These results are abundances and literature roles for named taxa. They do not show whether the taxa cluster in one clade:
- Round 2 groups with lignin history are Pseudomonas-dominated (52–53%), with low Acinetobacter (<1–20%). [src: lignin_community_enrichment]
- The report links Pseudomonas and Acinetobacter dominance to Hossain et al. (2024), who found these genera had the highest diversity of aromatic-degrading enzymes across 26 soil bacterial genomes. [src: lignin_community_enrichment]
- Acinetobacter rose from <0.1% to 17.0% with CLR effect +12.3, and Pseudomonas from <0.1% to 7.5% with CLR effect +11.5. [src: lignin_community_enrichment]
- Pseudomonas is described as known for the beta-ketoadipate pathway and protocatechuate catabolism. [src: lignin_community_enrichment]
- Flavobacterium rose from 0.1% in base to 14.1% in lignin-only L, with CLR effect +11.2 in Base versus L. [src: lignin_community_enrichment] A separate table gives 9.0% under lignin with the same effect. [src: lignin_community_enrichment]
- Flavobacterium species have documented aromatic-degradation roles, including ring-hydroxylating dioxygenases. [src: lignin_community_enrichment]
- Aminobacter appears only in Round 2, at 7.6% in L-L and 6.4% in LC-L. [src: lignin_community_enrichment] The report describes it as known for aromatic amine metabolism. [src: lignin_community_enrichment]
- Rhodococcus, described as a well-characterized lignin degrader, stays low (0.03–0.67%) and is highest in L. [src: lignin_community_enrichment]
- Sphingomonas is higher in base (1.74%) than in enriched conditions. The report suggests lignin enrichment does not select it despite its known aromatic catabolism. [src: lignin_community_enrichment] See [[entities/sphingomonas]].
- Peredibacter, a bacterial predator, was also enriched in L (CLR -7.3). [src: lignin_community_enrichment]

See [[concepts/selective-filtering-of-communities-by-lignin-enrichment]].

Related model evidence is mechanistic. In the genotype-to-phenotype model, SHAP (Shapley additive explanations) features are coherent: protocatechuate cycloisomerase predicts aromatic catabolism. [src: genotype_to_phenotype_enigma]

The report proposes two checks on the lignin-enriched genera. One maps Pseudomonas, Acinetobacter and Comamonas to [[entities/kbase-ke-pangenome]] for lignin-degradation annotations and aromatic pathway presence. The other uses PICRUSt2 or Tax4Fun on 16S data to test enrichment of beta-ketoadipate and protocatechuate pathways. [src: lignin_community_enrichment]

## Tensions and caveats

- Conservation fractions describe called genomes only, not genus prevalence. [src: enigma_carbon_census_1]
- Functional inference in the SSO study uses literature trait assignments, not direct genomic evidence. [src: enigma_sso_asv_ecology] The report proposes shotgun metagenomics to confirm it. [src: enigma_sso_asv_ecology]
- Plant-associated enrichment is partly confounded by phylogeny, and whether genes cause association or are retained by clades is unresolved. [src: plant_microbiome_ecotypes]
- Evidence for aromatic degradation by free-living forest-soil Bradyrhizobium is supportive context, not direct evidence of limonene catabolism. [src: neon_mag_functional_discovery]
- The report hypothesizes that aromatic degradation pathways, central to Pseudomonas putida ecology, likely carry stronger environmental signal. [src: pseudomonas_carbon_ecology]
- The report reads the Pseudomonas subgenus contrast as consistent with P. aeruginosa keeping amino acid catabolism for host growth and losing plant-derived carbon degradation. [src: pseudomonas_carbon_ecology]

## Open Directions

- Map lignin-enriched Pseudomonas, Acinetobacter and Comamonas to the pangenome for aromatic pathway presence, to test whether enrichment tracks genome content.
- Run PICRUSt2 or Tax4Fun on the 16S data to test enrichment of beta-ketoadipate and protocatechuate pathways.
- Recompute conservation fractions over all genomes of each genus, not only called genomes, to get absolute prevalence.
- Use shotgun metagenomics to check taxonomy-to-trait inferences.
- Extend GapMind-style analysis to KEGG aromatic modules (toluene, benzoate, naphthalene) in Pseudomonas.
