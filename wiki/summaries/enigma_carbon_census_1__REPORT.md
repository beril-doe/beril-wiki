---
type: "Summary"
description: "Summary of the project ENIGMA Carbon Census — A Tiered Knowledge Census of 83 Enrichment Compounds."
doc_type: "short"
full_text: "sources/enigma_carbon_census_1__REPORT.md"
---
# ENIGMA Carbon Census — A Tiered Knowledge Census of 83 Enrichment Compounds

The ENIGMA Carbon Census asked which of 83 enrichment compounds (59 from SSO groundwater, 24 from necromass) can be tied to utilizing organisms through the queried resources. Its main answer is that most cannot: 74 of 83 are organism-dark, and only 9 are callable. The class-gradient, physicochemical and biome-atlas results are directional or exploratory, and the report says so. [src: enigma_carbon_census_1]

## Key Findings

### The census is mostly dark, and darkness follows chemical class

74 of 83 compounds (89%) are organism-dark. Their utilization determinants are not linkable through the queried the KBase Data Lakehouse and curated resources. This is resource-darkness, not absence from science: class-level catabolic literature exists for some of these compounds. The dark fraction is nearly identical for groundwater (53/59 = 90%) and necromass (21/24 = 88%), so the report reads darkness as a chemical-class property and not a sampling artifact. Alkaloids, Shikimates/Phenylpropanoids, Terpenoids and Fatty acids dominate the dark set. The dark set has internal structure: 33 compounds are KEGG-linked with no reaction in any queried genome, 29 are fully orphan, 6 are biosynthesis-known/catabolism-unknown and 6 have only generic reactions. The dark fraction depends on the catabolic-direction filter and would move under a different one. [src: enigma_carbon_census_1]

### The callable set is small and its class patterns are confounded with annotation coverage

Eight compounds are callable on an ENIGMA-isolate call. Lauric acid is callable on measured fitness in a reference bacterium that is not an ENIGMA isolate. Xanthine is mis-scored as carbon-catabolic, because its allowlisted reaction belongs to nitrogen acquisition. The effective carbon-callable set is therefore 8 of the 9. The pre-registered class gradient (H1) is not formally supported. ENIGMA-isolate callable coverage runs from zero (Fatty acids 0/10) up to Shikimates/Phenylpropanoids 5/25, but the design is underpowered and confounded with KEGG/ModelSEED/genome_depot annotation coverage. [src: enigma_carbon_census_1] Callable compounds are smaller and simpler (median Complexity 133 vs 207, p=0.034). With n=9 this is directional, uses uncorrected Mann–Whitney p-values, and the report reads it as at least as much an annotation-coverage ceiling as a bioavailability one. [src: enigma_carbon_census_1] Evidence here is weak and descriptive.

### Callable capacity is a specialist, Burkholderiales-concentrated trait, not a modular one

The report finds no broad cross-module modularity (H2). The one positive co-occurrence signal lies within the broad aromatic-catabolism phenotype. Only 25/3109 genomes carry both an aromatic and a non-aromatic capacity. Capacity is concentrated in Burkholderiales, with 675 single-capacity genomes versus 18 generalists. Per-clade conservation shows compound-specific specialization, but those fractions are denominated over genomes that already carry a catabolic call, so they are not absolute prevalence. The first co-occurrence metric, φ, compresses toward zero for rare capacities, and the within-other odds ratio (OR) of 7.43 rests on Haldane correction of near-zero counts. [src: enigma_carbon_census_1]

### Isolate predictions cover only the callable compounds

The report provides 569 ENIGMA-isolate utilizer prediction rows across 8 compounds. Utilizers concentrate in Pseudomonadota/Burkholderiales. H4 is strongly supported for the 8 ENIGMA-isolate-callable compounds and null for the other 75, which have no isolate-level placement. High-certainty calls are not comparable across compounds. Terephthalic acid has a single-reaction signature that any carrier scores 1.0 on. [src: enigma_carbon_census_1]

### Source tracking is untestable, and the global atlas is only a biome proxy

H3 (groundwater versus necromass) is untestable. Source is confounded with chemical class at n=2 necromass callables, which are fully confounded with phthalate chemistry. Lauric acid adds nothing to the contrast. NB07 was reframed as an SSO field-occurrence atlas. The global atlas places 86 implicated genera across NMDC and Planet Microbe environments. It recovers sensible biogeography, for example Mycobacterium soil-enriched at log2 +5.09 and Cellvibrio freshwater-enriched at −2.19. It is a biome-abundance proxy, not catabolic activity: no environmental dataset measures the compounds, so genus abundance locates organisms and not compound degradation. Environmental coherence validates the taxonomy/abundance pipeline but not the compound-to-pathway-to-organism inference. The marine arm is small and gene-blind, with 302 runs. [src: enigma_carbon_census_1]

## Dark fraction of the census and structure of the dark set

The census is mostly dark: 74 of 83 compounds (89%) are organism-dark, meaning their utilization determinants are not linkable through the queried resources. Only 9 are callable. Eight are callable by an ENIGMA-isolate call, and lauric acid is callable by measured fitness in a reference bacterium that is not an ENIGMA isolate. The report ties the darkness to chemical class rather than sampling source. It also sorts the dark set into reason-based buckets that it uses to rank discovery targets. "Dark" is conditional on the queried resources and on the catabolic-direction filter. [src: enigma_carbon_census_1] See also [[concepts/resource-darkness-of-compound-catabolism]].

### Headline numbers and the callable definition

The census holds 83 compounds, 59 from SSO groundwater and 24 from necromass. All 83 resolved to structures through PubChem InChIKeys, and 54 linked to KEGG. Only 9 are callable, made up of 8 by ENIGMA-isolate call and 1 by measured fitness. The report defines callable as an ENIGMA-isolate utilizer call or a Tier-1 measured RB-TnSeq (random barcode transposon sequencing) carbon-source fitness experiment. An isolate call needs at least one ENIGMA-isolate prediction with a catabolic, compound-degrading reaction in a genome. [src: enigma_carbon_census_1]

The ninth callable compound is lauric acid. It has a Tier-1 measured carbon-source growth experiment in the Fitness Browser, confirmed structurally by an InChIKey re-match in NB02c. Its organism is a reference bacterium, not an ENIGMA isolate, so the ENIGMA-isolate deliverable is unchanged. Lauric acid's call is independent of the catabolic-direction filter. A different filter would move the callable/dark boundary, so the dark fraction depends on that choice. [src: enigma_carbon_census_1]

### What "dark" means

The remaining 74 of 83 (89%) are organism-dark: their genetic determinants of utilization are not linkable through the queried the KBase Data Lakehouse and curated resources. This is resource-darkness, not proof of absence from science. Class-level catabolic literature exists for monoterpenes (Marmulla & Harder, *Front. Microbiol.* 2014) and alkaloids such as nicotine (Huang et al., *Front. Microbiol.* 2020). The literature-rescue channel NB02b returned zero because it used only a shallow PubMed-title screen. The report calls this a method floor, not evidence of absence, and suggests that a PaperBLAST or abstract-level pass would likely reclassify part of the dark set. [src: enigma_carbon_census_1]

The report earlier referred to 75 dark compounds. The 74 figure replaced it. [src: enigma_carbon_census_1]

### Dark by class, not by source

Alkaloids, Shikimates/Phenylpropanoids, Terpenoids and Fatty acids dominate the dark set, matching the classes the report predicted. The report says catabolic knowledge in the queried resources is deep for the aromatic/phthalate subset and absent for most alkaloids and terpenoids. The dark fraction is nearly the same across sources: groundwater 53/59 (90%) and necromass 21/24 (88%). The report concludes that darkness is a chemical-class property, not a sampling-source artifact. [src: enigma_carbon_census_1] See [[concepts/confounding-of-compound-source-with-chemical-class]].

### Structure within the dark set

NB09 Part 4 splits the 74 organism-dark compounds (post-I1) into four buckets [src: enigma_carbon_census_1]:

| Bucket | Compounds |
|---|---|
| KEGG-linked, no reaction in any queried genome | 33 [src: enigma_carbon_census_1] |
| Fully orphan (no KEGG link) | 29 [src: enigma_carbon_census_1] |
| Biosynthesis-known, catabolism-unknown | 6 [src: enigma_carbon_census_1] |
| Only generic reactions | 6 [src: enigma_carbon_census_1] |

The 29 fully orphan compounds are the hardest discovery targets. They skew toward necromass: 13/24 necromass compounds are orphan, against 16/59 groundwater compounds. [src: enigma_carbon_census_1]

The 6 biosynthesis-known compounds are tyramine, guanidineacetic acid, cinnamic acid, caffeic acid, palmitic acid and farnesol. They have annotated biosynthetic-direction signatures but no catabolic call. The report flags them for triage against MIBiG and the biosynthetic literature before discovery enrichment. That consult is external, because MIBiG was not queried in the KBase Data Lakehouse. [src: enigma_carbon_census_1]

### Use for enrichment design

The report presents the stratified dark list as the actionable enrichment-design output. It separates not-linkable-here compounds, which are candidate discovery targets, from the small characterize-known set. It frames the dark compounds as a deliverable, not a method failure. It proposes ranking the 74 as discovery-mode enrichment targets by why they are dark. For the 29 orphans, especially necromass-heavy alkaloids and terpenoids, it recommends anonymous community enrichment with metagenomics. It also proposes that targeted PaperBLAST/PubMed mining for alkaloid and terpenoid catabolic enzymes, searched back into the genomes, would move some dark compounds from Tier 5 to Tier 3 and make them callable without new experiments. The census links 83 named compounds through structures, pathways, ENIGMA isolate strains, GTDB phylogeny, SSO field occurrence and global biome abundance, and treats the Tier 0 gap as a result. [src: enigma_carbon_census_1]

## Chemical-class coverage gradient and physicochemical ceiling

The report asked whether the compounds it calls vary by chemical class, and whether physicochemistry limits what the atlas can call. Both lines give directional patterns only. The pre-registered class gradient (H1) is not formally supported, and the physicochemical contrasts rest on n=9 callable compounds with uncorrected p values. The report reads both patterns as confounded with annotation coverage. [src: enigma_carbon_census_1]

### Which compounds are callable

The callable compounds are mostly pollutant-adjacent aromatics. The Shikimates/Phenylpropanoids are salicylic acid, 3-hydroxybenzoic acid, 4-hydroxybenzaldehyde, phthalic acid and terephthalic acid. The Alkaloids are Phenylethylamine and xanthine. Abscisic acid (Terpenoid) has a single 2-strain call. Lauric acid (Fatty acid) is callable on a measured_fitness basis only. The aromatic/phthalate concentration is unaffected by the xanthine caveat. It directionally matches the prediction that callables cluster where curated biodegradation knowledge and KEGG have coverage. [src: enigma_carbon_census_1] See [[concepts/annotation-coverage-bias-in-chemical-class-callability]] and [[concepts/measured-fitness-as-independent-evidence-of-carbon-utilization]].

### Test of uniform coverage

The χ² test does not reject the pre-registered null of uniform coverage across classes. It used the 8 `enigma_isolate_call` callables and gave χ²=5.07, p=0.53 (df=6). [src: enigma_carbon_census_1] Per-class coverage:

| Class | Callable / compounds |
|---|---|
| Shikimates | 5/25 [src: enigma_carbon_census_1] |
| Alkaloids | 2/26 [src: enigma_carbon_census_1] |
| Terpenoids | 1/17 [src: enigma_carbon_census_1] |
| Fatty acids | 0/10 [src: enigma_carbon_census_1] |
| Polyketides | 0/2 [src: enigma_carbon_census_1] |
| AA/Peptides | 0/2 [src: enigma_carbon_census_1] |
| mixed | 0/1 [src: enigma_carbon_census_1] |

Adding the measured-fitness lauric acid (Fatty acids 1/10) does not change the verdict. [src: enigma_carbon_census_1]

### Verdict and limits

With about 9 callables across 83 compounds, the design is underpowered to detect a class gradient. The directional pattern is also confounded with which classes KEGG, ModelSEED and genome_depot annotate, so it is not a clean biological degradability gradient. The report's verdict is that H1 is not formally supported. The per-class Tier-0 list remains a useful descriptive enrichment-design deliverable, which does not require H1 to hold. [src: enigma_carbon_census_1]

### Physicochemical ceiling

NB09 Part 1 resolves PubChem physicochemical descriptors for all 83 census compounds and contrasts callable with dark compounds. With only n=9 callable, this is directional, not inferential. The tests are Mann–Whitney, reported as direction plus uncorrected p. [src: enigma_carbon_census_1] See [[entities/mann-whitney-u-test]].

Callable compounds are smaller and structurally simpler than dark ones:

| Descriptor | Callable median | Dark median | p (uncorrected) |
|---|---|---|---|
| Complexity | 133 | 207 | 0.034 [src: enigma_carbon_census_1] |
| MolecularWeight | 152 | 179 | 0.066 [src: enigma_carbon_census_1] |
| HeavyAtomCount | 11 | 13 | 0.057 [src: enigma_carbon_census_1] |

Polarity is directionally higher in callable compounds: TPSA 57 versus 41 and H-bond donors 2 versus 1. [src: enigma_carbon_census_1]

The report's reading is that this is at least as much an annotation-coverage ceiling as a biological-bioavailability one. Simple, common, pollutant-adjacent aromatics are the molecules KEGG, ModelSEED and genome_depot annotate, so "callable" tracks structural simplicity partly because the knowledge base does. The report says these contrasts should be read as descriptive, not as calibrated significance. [src: enigma_carbon_census_1]

Groundwater and necromass compounds show no physicochemical separation (all contrasts p>0.14). The report takes this as reinforcing that source does not predict chemistry here. [src: enigma_carbon_census_1] See [[concepts/confounding-of-compound-source-with-chemical-class]].

## Cross-module co-occurrence, aromatic funnel and specialist clade structure

The report tested whether catabolic capacities co-assemble across mechanistically distinct modules (hypothesis H2). It found no broad cross-module modularity beyond a shared aromatic funnel. Callable capacity is instead concentrated in Burkholderiales and is a specialist, clade-level trait. The evidence is a co-occurrence analysis across 3109 genomes and per-clade conservation fractions, which are denominated over depot genomes that already carry some catabolic call. [src: enigma_carbon_census_1]

### Co-occurrence and the aromatic funnel

The verdict is no broad cross-module modularity: the one positive signal is itself aromatic-derived, so it reflects co-occurrence within the broad aromatic-catabolism phenotype. It does not reflect co-assembly of mechanistically distinct modules. Among genomes carrying at least one of the 8 `enigma_isolate_call` capacities, versatility is right-skewed, with mean ~1.19, median 1 and max 4 capacities per genome. [src: enigma_carbon_census_1]

The first co-occurrence analysis used the φ coefficient. φ compresses toward zero when a capacity is rare, and most capacities are present in only tens to hundreds of the 3109 genomes. This can hide a real multiplicative enrichment. The NB05b review step therefore recomputed a Haldane-corrected odds ratio (OR) with 95% confidence interval (CI) and the Jaccard index for each pair. It used the saved 2×2 counts and did not rerun Spark. [src: enigma_carbon_census_1]

Results by pair class:
- Within-aromatic pairs: median OR 1.12, 3/10 pairs with CI entirely > 1, median Jaccard 0.026. [src: enigma_carbon_census_1]
- Within-other pairs: median OR 7.43, 1/3 positive, driven by the Haldane correction on near-zero counts. [src: enigma_carbon_census_1]
- Cross-block pairs (distinct lower pathways): median OR 2.28, 4/15 with CI > 1, median Jaccard ≈ 0. This is the genuine modularity test. The odds ratios are elevated, but the Jaccard is near zero. [src: enigma_carbon_census_1]

Two phenylethylamine pairs stand out. 4-Hydroxybenzaldehyde with phenylethylamine has OR 2.84 (95% CI 1.49–5.40, q=0.035, n11=11). Phthalic acid with phenylethylamine has OR 3.37 (95% CI 1.46–7.75, q=0.071, n11=6). The report calls this enrichment expected and mechanistically coherent. Phenylethylamine is itself aromatic-derived: it is deaminated to phenylacetate and then enters the *paa*/phenylacetyl-CoA route, so versatile aromatic degraders tend to carry both. Even for these pairs the Jaccard stays ≈ 0.04, so only ~4% of genomes with either capacity carry both. Only 25 of 3109 genomes (0.8%) carry both an aromatic and a non-aromatic capacity. The digest summary gives the enrichment as OR ≈ 2.8–3.4 and reads it as aromatic-derived. It does not take it as evidence for portable module sets. [src: enigma_carbon_census_1]

### Pathway context for the funnel

Five of the eight tabulated ENIGMA-isolate-call compounds route through well-characterized aromatic catabolism: salicylic acid, 3-hydroxybenzoic acid, 4-hydroxybenzaldehyde, phthalic acid and terephthalic acid. Salicylate, the hydroxybenzoates/-aldehyde and the two phthalates converge on protocatechuate/catechol and the β-ketoadipate pathway. The literature context calls this funnel the canonical bacterial route for hydroxybenzoates, salicylate and phthalates. The report says this fits its finding that the five callable aromatics share one lower pathway and co-occur within the aromatic block. [src: enigma_carbon_census_1] See [[entities/ketoadipate-pathway]].

Phenylethylamine does not use that funnel. It enters the phenylacetyl-CoA (*paa*) ring-cleavage route. The report cites Hanlon et al. (*Microbiology* 1997) for amine oxidation to phenylacetate and then the *paa* pathway. It calls this mechanistically separate from the β-ketoadipate funnel, and so its cross-block co-occurrence signal is not part of that funnel. Xanthine is another compound outside the funnel: it is a purine (nitrogen) pathway that was mis-included here. Abscisic acid, a terpenoid, is also among the eight tabulated compounds, and lauric acid is in the overall callable set of nine through measured fitness. [src: enigma_carbon_census_1]

### Phylogenetic concentration and specialist structure

Phylogenetic concentration is supported. Burkholderiales dominate utilizer counts, and the high-versatility genera Polaromonas, Alcaligenes, Burkholderia, Paraburkholderia, Comamonas and Hydrogenophaga cluster in that order. See [[entities/burkholderiales]] and [[entities/comamonas]]. The literature support for Burkholderiales/Comamonadaceae dominance is strongest for phthalate/terephthalate catabolism, which matches the versatility ranking. That catabolism is the best-characterized necromass aromatic catabolism in the census. Terephthalate goes via terephthalate dioxygenase to protocatechuate. Degraders are concentrated in Pseudomonadota (Ideonella/Comamonas) and actinobacteria. [src: enigma_carbon_census_1]

Among genomes carrying at least one of the eight tabulated ENIGMA-isolate-call capacities, 675 are specialists with exactly 1 capacity. Only 18 are generalists, with ≥3 capacities and a maximum of 4. Generalist chassis concentrate in Paraburkholderia (5), Burkholderia (4) and Hydrogenophaga (2), plus scattered Burkholderiaceae. This is the same clade that dominates the versatility ranking. The report reads this as confirming that versatility is a clade trait, not a widely portable module. [src: enigma_carbon_census_1]

Per-clade conservation shows compound-specific clade specialization rather than a shared generalist toolkit. These fractions are denominated over depot genomes that already carry some catabolic call. They are not a census of all genomes of each genus. They describe within-called-set specialization, not absolute prevalence. [src: enigma_carbon_census_1] Examples:
- Castellaniella and Hylemonella carry 3-hydroxybenzoic-acid capacity in ~100% of such genomes. [src: enigma_carbon_census_1]
- Novosphingobium/Sphingobium carry 4-hydroxybenzaldehyde capacity at ~92–100%. [src: enigma_carbon_census_1]
- Paenarthrobacter carries phthalic-acid capacity at 100%. [src: enigma_carbon_census_1]
- Comamonas spans 3-hydroxybenzoate (92%) and 4-hydroxybenzaldehyde (85%). [src: enigma_carbon_census_1]

Capacity breadth across the chassis is led by 3-hydroxybenzoic acid (296 genomes, 53 genera) and salicylic acid (197 genomes, 28 genera). Abscisic acid is a 2-genome edge case. [src: enigma_carbon_census_1]

### Scope of the callable evidence

The NB03 filter was intended to retain catabolic-direction signatures, but the committed calls include the xanthine error, whose calls score nitrogen acquisition rather than carbon catabolism. Lauric acid qualifies independently of NB03, through measured fitness. The filter yields 846 Tier-2 pathway and 102 Tier-3 signature genome-compound calls. Biosynthetic-only signatures are excluded and land in the dark set. [src: enigma_carbon_census_1] See [[concepts/co-occurrence-and-modularity-of-catabolic-capacities-across-genomes]] and [[concepts/taxonomic-distribution-of-aromatic-compound-catabolism]].

## Source tracking and SSO field occurrence of implicated genera

The census's source-tracking hypothesis (H3, groundwater versus necromass) is reported as untestable with these compounds, because source is confounded with chemical class. The report reframed notebook NB07 as a field-occurrence atlas of the implicated utilizer genera. [src: enigma_carbon_census_1] The evidence is a stated design limit plus a descriptive atlas.

### Why H3 is untestable

Of the 8 ENIGMA-isolate-callable compounds, only 2 are necromass-sourced: terephthalic acid and phthalic acid. Both are phthalate-class aromatics with Actinomycetota-heavy utilizers. Lauric acid, the 9th callable compound, is also necromass-sourced. It has no ENIGMA-isolate utilizers and no field data, so it adds nothing to the source contrast. Source is therefore inseparable from chemical class at n=2, and the report states there is no honest statistical contrast to run. The report's limitations repeat this: H3 is untestable with these compounds because the n=2 necromass callables are fully confounded with phthalate chemistry. The report says so rather than forcing a result. [src: enigma_carbon_census_1] See [[concepts/confounding-of-compound-source-with-chemical-class]] for the wider issue.

### SSO field-occurrence atlas

Rather than fabricate a confounded result, the report reframed NB07 as a straight SSO field-occurrence atlas. It used Zhou Lab 16S data from `enigma_coral` bricks. The atlas observes 62 of the implicated utilizer genera in the SSO field at genus resolution. Top field prevalences are about 0.7–0.9 for the aromatic utilizers. For example, utilizers of 3-hydroxybenzoic acid reach 0.90 field prevalence. [src: enigma_carbon_census_1]

## ENIGMA isolate utilizer predictions, phylogenetic placement and callable-compound table

The report gives per-compound predictions of which ENIGMA isolates can use each callable compound. Of the 9 callable compounds, 8 have isolate-level predictions, and H4 is strongly supported for these but null for the 74 Tier-0 compounds. Lauric acid sits outside both arms. The predictions concentrate in a few taxa. One callable, xanthine, is mis-scored as a carbon source, so the effective carbon-callable set is 8. [src: enigma_carbon_census_1]

### Predictions and phylogenetic placement

Deliverable (a) holds 569 ENIGMA-isolate utilizer prediction rows across 8 isolate-callable compounds. Lauric acid is callable only on measured fitness and has no isolate rows. Aromatics carry most of the strains: salicylic acid 129, 3-hydroxybenzoic acid 127, 4-hydroxybenzaldehyde 125, phthalic acid 36, terephthalic acid 34, Phenylethylamine 28, xanthine 13 and Abscisic acid 2. [src: enigma_carbon_census_1]

Deliverable (b) places 494 strains on the GTDB taxonomy, covering 359 distinct strains, each with a tier × certainty score. The placements split into 64 high-certainty (gene-complete pathway, Tier 2), 387 medium (Tier 2 pathway) and 43 medium (Tier 3 signature enzyme). Utilizers concentrate in Pseudomonadota/Burkholderiales. Pseudomonadales and Sphingomonadales add to specific compounds, for example 47 Sphingomonadales strains for 4-hydroxybenzaldehyde. [src: enigma_carbon_census_1] See also [[entities/burkholderiales]] and [[concepts/taxonomic-distribution-of-aromatic-compound-catabolism]].

The report judges H4 (tier-stratified, phylogenetically concentrated isolate predictions per compound) partially supported. It is strongly supported for the 8 isolate-callable compounds. It is null for the 74 Tier-0 compounds, which have no isolate-level placement. An earlier count in the report's Data section gave 75 dark compounds before lauric acid was reclassified, which leaves 74. Lauric acid, the 9th callable, qualifies only on measured RB-TnSeq fitness in a reference bacterium. It contributes no isolate phylogenetic prediction and sits outside both arms. [src: enigma_carbon_census_1]

### Callable-compound table

The table below is the one a wet-lab planner reads. Columns are origin, chemical class, evidence tier, strains, high-certainty strains, genera, field genera and top field prevalence. [src: enigma_carbon_census_1]

| Compound | Origin | Class | Tier | Strains | High-cert. | Genera | Field genera | Top prevalence |
|---|---|---|---|---|---|---|---|---|
| salicylic acid | groundwater | Shikimates/Phenylpropanoids | T2_3_reaction | 129 | 2 | 24 | 20 | 0.86 [src: enigma_carbon_census_1] |
| 3-hydroxybenzoic acid | groundwater | Shikimates/Phenylpropanoids | T2_3_reaction | 127 | 18 | 42 | 33 | 0.90 [src: enigma_carbon_census_1] |
| 4-hydroxybenzaldehyde | groundwater | Shikimates/Phenylpropanoids | T2_3_reaction | 125 | 10 | 34 | 25 | 0.86 [src: enigma_carbon_census_1] |
| phthalic acid | necromass | Shikimates/Phenylpropanoids | T2_3_reaction | 36 | 0 | 15 | 12 | 0.75 [src: enigma_carbon_census_1] |
| terephthalic acid | necromass | Shikimates/Phenylpropanoids | T2_3_reaction | 34 | 34 | 17 | 10 | 0.67 [src: enigma_carbon_census_1] |
| Phenylethylamine | groundwater | Alkaloids | T2_3_reaction | 28 | 0 | 11 | 7 | 0.61 [src: enigma_carbon_census_1] |
| xanthine (committed table, mis-scored) | groundwater | Alkaloids | T3_kegg | 13 | 0 | 6 | 4 | 0.75 [src: enigma_carbon_census_1] |
| Abscisic acid | groundwater | Terpenoids | T2_3_reaction | 2 | 0 | 1 | 1 | 0.02 [src: enigma_carbon_census_1] |
| lauric acid | necromass | Fatty acids | T1_measured | 0 | 0 | 0 | 0 | none [src: enigma_carbon_census_1] |

Lauric acid is callable on measured_fitness only. Its Tier-1 Fitness Browser carbon-source experiment used a reference bacterium, not an ENIGMA isolate. It therefore has no isolate or field rows and is absent from deliverable (a). [src: enigma_carbon_census_1]

### Caveats

#### Xanthine is mis-scored

The allowlisted reaction R02107 (xanthine to urate, xanthine oxidase) belongs to the purine pathway, which is nitrogen acquisition, not carbon catabolism. The carbon-callable set is therefore effectively 8 of the 9 callable. This replaces the xanthine row as printed in the committed table. A bacterial carbon route for purines exists, but it is a distinct anaerobic gene cluster that the census does not score. R02107 has been removed from the carbon allowlist in build_nb03.py. The committed tables still list xanthine because they were not regenerated, and rerunning NB03→NB04→NB08 would drop it. [src: enigma_carbon_census_1] See [[concepts/catabolic-direction-filtering-and-mis-scored-carbon-calls]].

#### Certainty is not comparable across compounds

The 8 isolate-call callables rest on a genome-prevalence-<10% signature-reaction filter. It keeps a reaction only if it is catabolic for the compound, by KEGG degradation map membership or a 3-reaction curated allowlist. The metric sig_completeness is the fraction of a compound's own signature reactions that a genome carries. A single-reaction signature, as for terephthalic acid, trivially scores 1.0 ("high") for any carrier. A 3-reaction signature, as for phthalic acid, cannot. The all-high-certainty result for terephthalic acid (34 of 34) is a single-reaction-signature artifact, not a strength. The report calls it the weakest completeness call. It advises reading certainty as the raw n_sig_carried / n_required in phylo_utilizer_map.tsv. [src: enigma_carbon_census_1]

#### Taxonomic bridge

The pangenome-to-ENIGMA taxonomic bridge is genus-level at best. The report therefore avoids isolate-specific transfer of pangenome Tier-2 reconstructions and uses direct genome_depot annotation instead. [src: enigma_carbon_census_1]

## Global biome abundance atlas of implicated genera

The report placed 86 implicated utilizer genera across global environments. It used terrestrial/freshwater metagenomes from NMDC (`kbase.nmdc_arkin` in the KBase Data Lakehouse) and marine runs from Planet Microbe as a contrast. The atlas recovers coherent biome patterns, but it is a biome-abundance proxy and not a measure of catabolic activity. The soil-versus-freshwater statistics are exploratory, so only direction and rank are trusted. [src: enigma_carbon_census_1] See also [[concepts/biome-abundance-atlases-as-a-proxy-for-catabolic-potential]] and [[concepts/calibration-and-denominators-in-environmental-abundance-contrasts]].

### Scale and labelling of the NMDC atlas

The NMDC atlas has 3825 taxonomy-bearing metagenomes, and the denominator is the set of covstats files with taxonomy. It detects 83/86 genera in 1719 metagenomes. It is 99% sample-labeled through two independent ontologies, the ENVO MIxS triad and the GOLD ecosystem path. Labels come from `nmdc_metadata.biosample_set`, joined to covstats `sample_id` through `kbase.nmdc_arkin.sample_file_lookup`. This gives 99% coverage, against ~13% for `study_table` GOLD alone. The macro-environment distribution is soil 2260, freshwater 723, periphyton 472, plant 119 and sediment 42. [src: enigma_carbon_census_1] See [[entities/nmdc-integrated-collections]].

### Soil versus freshwater contrast

The contrast is labelled exploratory. It recovers textbook biogeography. Soil-enriched genera are classic soil taxa: Mycobacterium (log2 +5.09), Terriglobus (+5.29) and Nitrobacter (+4.79). Afipia, Streptomyces, Nocardioides and Mesorhizobium are also soil-enriched. Freshwater-enriched genera are aquatic Betaproteobacteria. Cellvibrio has log2 −2.19. Curvibacter, Rhodoferax, Comamonas and Acidovorax are also freshwater-enriched. [src: enigma_carbon_census_1]

The p/q-values are not calibrated. A rank test treats each metagenome as independent, even though the abundances are compositional and zero-inflated and the samples are not independent. All 83 genera reach q<0.05, many at q~1e-70, which the report attributes to massively inflated significance. The report regards the direction and rank as trustworthy, and the p-values as not calibrated significance. It recommends a study-aware mixed model, or a sample-level permutation respecting study structure, to replace the per-sample rank test. [src: enigma_carbon_census_1]

### Periphyton reservoir and outliers

A periphyton class (freshwater epilithon, epipsammon and epiphyton biofilms), separated from bulk freshwater, is a strong reservoir for Rhizobacter, Variovorax, Polaromonas, Methylibium, Sphingomonas and Hydrogenophaga. These genera show ~96–97% prevalence and mean relative abundance ~0.005–0.009. Bulk-water labels hide this Comamonadaceae/Burkholderiales reservoir, which matters for siting SSO enrichments. The report suggests freshwater-biofilm inocula for the aromatic-utilizer enrichments. It rests this on its own abundance data (~97% prevalence in periphyton samples). It treats the finding as its own observation pending a targeted literature anchor. [src: enigma_carbon_census_1] See [[entities/burkholderiales]].

The report calls label-free outlier discovery (Arm B) its most defensible signal, robust to label noise. The top genus×sample spikes are Nocardioides at 0.43 in epipsammon, Hydrogenophaga at 0.28 in epiphyton, and Mycobacterium at 0.22 in soil. Outliers peak in periphyton (34 genera) and soil (32). [src: enigma_carbon_census_1]

### Marine contrast

In Planet Microbe's 302 runs, 68/68 listed genera show positive abundance. Marine is mostly a negative biome contrast: terrestrial/freshwater genera sit at ~1e-3 to 1e-4 in open ocean. Genuine marine members are the exception. Alteromonas has abundance 0.048 in 240/302 runs, with prevalence 0.79. Cosmopolitan Pseudomonas has 0.011 and Sphingomonas 0.0063. The marine arm is small and gene-blind, with presence/abundance only, so it suits only a negative biome contrast. [src: enigma_carbon_census_1] See [[entities/planet-microbe]].

### Interpretation and limits

The report calls the signal biologically coherent: soil generalists in soil, aquatic Betaproteobacteria in freshwater, a Comamonadaceae periphyton reservoir, and terrestrial taxa rare in open ocean. This validates the taxonomic/abundance pipeline, meaning the genus calls and ENVO/GOLD labels. It does not validate the compound→pathway→organism inference, and it cannot show that any genus degrades a census compound in any sampled environment. No environmental dataset measures the census compounds, so enrichment in soil does not mean a genus degrades the compound there. [src: enigma_carbon_census_1]

### Pitfalls in genus-level abundance

NMDC covstats and Planet Microbe `taxonomy.name` are species-level. Genus-level claims need species-to-genus aggregation first. Any genus-level analysis over `covstats_taxonomy_rollup` or Planet Microbe `run_to_taxonomy` needs this rollup. Filtering on bare genus names matches only near-zero genus-rank reference rows. This bug first showed 0/68 marine genera. The NMDC denominator is the 3825 covstats files with taxonomy, not the ~6700 `sample_file_lookup` rows. Using the larger count deflates relative abundances by ~1.75×. [src: enigma_carbon_census_1]

## External resources and data sources used

The census draws on PubChem (external), ModelSEED biochemistry and several Data Lakehouse collections. They cover compound identity, biochemistry linkage, pangenome annotation, measured fitness, ENIGMA isolate genomes, and local and global abundance data. [src: enigma_carbon_census_1]

### Compound identity and biochemistry

PubChem (external) supplies identity resolution through PUG-REST. The census maps each compound name to a CID, then to an InChIKey and SMILES. It also takes KEGG, ChEBI and ModelSEED cross-references from this step. The [[entities/modelseed-biochemistry|ModelSEED biochemistry]] compound, reaction and enzyme data link each compound to reactions and then to enzymes at Tier 2/3. [src: enigma_carbon_census_1]

### Genomic and measured-utilization evidence

- `kbase_ke_pangenome` supplies KEGG, EC and eggNOG functional annotations. The census uses them to assess enzyme presence across GTDB species pangenomes. The null denominator is 3109 genomes. [src: enigma_carbon_census_1]
- `kescience_fitnessbrowser` supplies RB-TnSeq carbon-source experiments. These form the measured-utilization channel for Tier 1. [src: enigma_carbon_census_1]
- `enigma_genome_depot_enigma` links `browser_protein` to `_kegg_reactions`, `_kegg_orthologs` and `_ec_numbers`. This gives catabolic annotations directly on ENIGMA isolate proteins. The path `browser_gene`→`browser_genome`→`browser_strain`→`browser_taxon` gives an isolate-to-strain-to-NCBI-taxid crosswalk. The report ties both to deliverables a and b. [src: enigma_carbon_census_1]

### Environmental abundance (deliverable c)

- **Local:** `enigma` (SSO field) provides Zhou Lab 16S data and `enigma_coral` bricks. These give local SSO field genus occurrence. [src: enigma_carbon_census_1]
- **Global, terrestrial and freshwater:** `kbase.nmdc_arkin` and `nmdc_metadata` provide `covstats_taxonomy_rollup`, `sample_file_lookup` and `biosample_set`. These supply genus abundance and ENVO and GOLD environmental labels. [src: enigma_carbon_census_1]
- **Global, marine:** `planetmicrobe.planetmicrobe` provides `run_to_taxonomy`, `taxonomy`, and the `run`, `experiment`, `sample`, `project` and `campaign` tables. They support the marine genus abundance contrast. [src: enigma_carbon_census_1]

## Data files, notebooks and scripts

The report provides tab-separated tables and a numbered series of analysis notebooks. Together they cover compound identity resolution, pathway and enzyme linkage, organism prediction, the three deliverables and a master census table. [src: enigma_carbon_census_1]

The master census table, data/census_master_summary.tsv, has 83 rows, one per compound. Notebook 08_synthesis.ipynb assembles it, with the three deliverables and the gap map, and defines callable as an isolate call OR measured fitness under I1. The report counts 74/83 (89%) compounds as organism-dark. It replaced an earlier count of 75 pre-I1 dark compounds, which was held in data/compound_organism_dark.tsv before lauric acid was reclassified callable. [src: enigma_carbon_census_1]

Each deliverable depends on one notebook and one table:
- Deliverable (a): 04_enigma_utilizers.ipynb produces the isolate utilizer table. [src: enigma_carbon_census_1] data/enigma_utilizer_predictions.tsv holds 569 rows. [src: enigma_carbon_census_1]
- Deliverable (b): 06_phylo_maps.ipynb gives GTDB strain placements and certainty. [src: enigma_carbon_census_1] data/phylo_utilizer_map.tsv holds 494 rows. [src: enigma_carbon_census_1]
- Deliverable (c), global arm: 07b_environmental_atlas_global.ipynb builds the NMDC and Planet Microbe abundance atlas. [src: enigma_carbon_census_1] data/env_atlas_global.tsv holds 400 genus × biome rows. [src: enigma_carbon_census_1]

Notebook 09_deepening.ipynb holds the physicochemistry and chassis analyses. [src: enigma_carbon_census_1]

## Caveats and Open Work

- "Organism-dark" means not linkable through the queried resources, not unknown to science. The report expects a literature/PaperBLAST pass to reclassify some dark compounds. [src: enigma_carbon_census_1]
- The 6 biosynthesis-known dark compounds should be triaged against MIBiG and the biosynthetic literature before discovery enrichment. MIBiG was not queried. [src: enigma_carbon_census_1]
- The committed census tables still list xanthine, because they predate the corrected carbon allowlist and were not regenerated. [src: enigma_carbon_census_1]
- Soil-versus-freshwater p/q-values are exploratory and uncalibrated. Rank tests treat non-independent metagenomes as independent, and all 83 genera reach q<0.05. Only direction and rank are trusted. [src: enigma_carbon_census_1]
- The NMDC denominator is the 3825 taxonomy-bearing covstats files. Using the ~6700 lookup rows deflates relative abundances by ~1.75×. [src: enigma_carbon_census_1]
- The report ranks the 74 dark compounds by why they are dark (Key Findings 9, NB09 Part 4). What it proposes as open work is to prioritize them as discovery-mode enrichment targets according to that reason, triaging by bucket. [src: enigma_carbon_census_1]

## Slots Into

- [[concepts/resource-darkness-of-compound-catabolism]]: 74 of 83 compounds are organism-dark, with similar dark fractions across sources. [src: enigma_carbon_census_1]
- [[concepts/annotation-coverage-bias-in-chemical-class-callability]]: the class gradient and the simplicity of callable compounds are confounded with annotation coverage. [src: enigma_carbon_census_1]
- [[concepts/co-occurrence-and-modularity-of-catabolic-capacities-across-genomes]]: no cross-module modularity beyond the aromatic funnel. [src: enigma_carbon_census_1]
- [[concepts/catabolic-direction-filtering-and-mis-scored-carbon-calls]]: xanthine is mis-scored, and the dark fraction depends on the filter. [src: enigma_carbon_census_1]
- [[concepts/confounding-of-compound-source-with-chemical-class]]: H3 is untestable at n=2. [src: enigma_carbon_census_1]
- [[concepts/biome-abundance-atlases-as-a-proxy-for-catabolic-potential]]: the global atlas is a biome-occupancy proxy. [src: enigma_carbon_census_1]
- [[concepts/calibration-and-denominators-in-environmental-abundance-contrasts]]: the NMDC denominator choice and the uncalibrated p-values. [src: enigma_carbon_census_1]
- [[concepts/measured-fitness-as-independent-evidence-of-carbon-utilization]]: lauric acid is callable on measured fitness in a non-ENIGMA reference bacterium. [src: enigma_carbon_census_1]
