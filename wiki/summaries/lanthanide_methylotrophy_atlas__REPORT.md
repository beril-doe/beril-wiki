---
type: "Summary"
description: "Summary of the project Lanthanide Methylotrophy Atlas — Distribution and Environmental Context of REE-Dependent Methanol Oxidation Across 293K Genomes."
doc_type: "short"
full_text: "sources/lanthanide_methylotrophy_atlas__REPORT.md"
---
# Lanthanide Methylotrophy Atlas — Distribution and Environmental Context of REE-Dependent Methanol Oxidation Across 293K Genomes

This report asks where lanthanide-dependent methanol oxidation occurs across 293,059 GTDB-r214 genomes in the KBase Data Lakehouse pangenome, and in which environments. Its main answer is that xoxF is far more common than mxaF, that lanmodulin is confined to a few α-Proteobacterial families, and that soil/sediment is the strongest environmental enrichment. The REE-impacted-site result is descriptive only at n=37. The acid-mine-drainage (REE-AMD) result is descriptive and comes from a single bioproject. The PQQ results are gene-call level only. [src: lanthanide_methylotrophy_atlas]

## Key Findings

### xoxF dominates mxaF, including outside classical methylotrophs

eggNOG calls xoxF (K00114) in 3,690 genomes and mxaF (K14028) in 195. The xoxF fraction of joint methanol dehydrogenase calls is 0.9498 [95% CI (confidence interval) 0.9425, 0.9558]. The directional result survives Benjamini-Hochberg false discovery rate (BH-FDR) correction in every phylum with enough data. The report acknowledges that the per-phylum framework does not formally control phylogenetic non-independence. Its validation notebook compares three methods: naive pooling, a family-equal-weight bootstrap, and a Bayesian binomial mixed model. The naive pooled genome-level estimate is 0.950 [0.942, 0.956]. The family-equal-weight bootstrap gives 0.960 [0.941, 0.976] and shows the result is not driven by Pseudomonadota's genome count. The variational-Bayes binomial mixed model uses phylum and family random intercepts, and the report says it gives the strongest xoxF dominance signal. The signal therefore appears under all three methods. [src: lanthanide_methylotrophy_atlas] See [[concepts/taxonomic-distribution-and-relative-prevalence-of-xoxf-and-mxaf-methanol-dehydrogenases]].

Several phyla carry xoxF with zero mxaF annotations, including Bacteroidota, Chloroflexota, Cyanobacteriota, Planctomycetota, Campylobacterota, Actinomycetota and archaea. The highest per-genome rates are in phyla rarely tied to one-carbon metabolism, for example Methylomirabilota at 28.7 %. [src: lanthanide_methylotrophy_atlas]

### Lanmodulin is clade-restricted; its xoxF link falls just short

All 62 bakta-validated lanmodulin genomes lie in Beijerinckiaceae, Acetobacteraceae or Hyphomicrobiaceae, so H3a is strongly supported. Co-occurrence with xoxF is 49 / 62 = 79.0 %, just under the pre-registered 80 % threshold (one-sided binomial p = 0.65), so H3b is not formally supported. The report says that lanmodulin is not a phylogenetically widespread REE handler only at this 62-genome resolution. It suggests the 13 lanmodulin genomes without xoxF may reflect annotation gaps or alternative lanthanide handling. [src: lanthanide_methylotrophy_atlas] See [[concepts/lanmodulin-clade-restriction-and-xoxf-co-occurrence]].

### Environment: soil enrichment is robust, REE-impacted enrichment is not established

Soil/sediment is the strongest enrichment (OR (odds ratio) 1.92, p_BH 6.1 × 10⁻³⁹ across 13,779 genomes). Host-associated genomes are strongly depleted (OR 0.058 across 107,600 genomes). The report calls H2 only partially supported. [src: lanthanide_methylotrophy_atlas]

REE-impacted samples show a 3.5-fold descriptive elevation (10.8 % vs 3.7 %). With n=37 this does not clear the FDR threshold (p_BH = 0.082). Volcanic/geothermal and mining classes are not significantly different from the reference. The environmental signal is dominated by soil rather than by volcanic or REE-mining settings. [src: lanthanide_methylotrophy_atlas] See [[concepts/environmental-association-of-lanthanide-dependent-methanol-oxidation-genes]].

### Real REE-AMD communities are stress-adapted, not methylotroph-rich

The 37 REE-AMD MAGs (metagenome assembled genomes) are taxonomically diverse and not dominated by canonical methylotrophs. None carries bakta-validated lanmodulin, and only 4 of 37 carry any xoxF. Their functional profile is acid-stress and metal-resistance defense, and methylotrophs are present but rare. The evidence is descriptive and comes from a single bioproject. [src: lanthanide_methylotrophy_atlas] See [[concepts/community-function-of-rare-earth-acid-mine-drainage-mags]].

### Annotation source shapes every marker call

eggNOG and bakta disagree sharply, so the report picks a source per marker. It trusts bakta only for lanmodulin and xoxJ. It uses eggNOG K00114 as primary for xoxF, with bakta as a union. It trusts eggNOG for mxaF, and uses eggNOG as primary for pqqA-E because bakta over-calls. eggNOG 'lanM' calls are false positives in unrelated gut Bacillota. This calibration also shapes the PQQ result. Of 2,185 genomes with no eggNOG pqq, 1,288 (59 %) have a bakta PQQ product, so most apparent PQQ absences are annotation gaps. A further 897 genomes (24 % of xoxF carriers) have no PQQ evidence from either source. [src: lanthanide_methylotrophy_atlas] See [[concepts/pqq-cofactor-biosynthesis-support-in-xoxf-bearing-genomes]] and [[concepts/annotation-source-disagreement-and-coverage]].

## xoxF versus mxaF dominance and its taxonomic distribution

In the report's KBase Data Lakehouse pangenome of 293,059 GTDB-r214 genomes, xoxF (lanthanide-dependent methanol dehydrogenase) is far more common than mxaF (calcium-dependent methanol dehydrogenase). The result is supported by direct counts, a pre-registered binomial test, per-phylum tests and three phylogenetic-correction analyses. Several of the highest per-genome xoxF rates fall in phyla rarely linked to methylotrophy. The per-phylum framework does not itself control phylogenetic non-independence [src: lanthanide_methylotrophy_atlas], which is why the report adds the three corrections.

### Global dominance (hypothesis H1)

The report calls its pangenome the largest annotated bacterial and archaeal collection assembled to date, and presents the analysis as the first quantitative test of the hypothesis that lanthanide-dependent oxidation has displaced the calcium-dependent pathway. Gene identities used are eggNOG K00114 for xoxF (EC 1.1.2.8) and K14028 for mxaF (EC 1.1.2.7). xoxF is annotated in 3,690 genomes and mxaF in 195, a global ratio of 18.92 : 1 with Clopper-Pearson 95% CI [13.07, 27.69]. The report summarises this as about 19 : 1. The xoxF fraction of joint calls is 0.9498 [95% CI 0.9425, 0.9558]. A one-sided binomial test against the pre-registered threshold (xoxF fraction > 10/11 ≈ 0.909) gives p = 7.6 × 10⁻²², so H1 is strongly supported. [src: lanthanide_methylotrophy_atlas]

The directional result survives Benjamini-Hochberg false discovery rate (BH-FDR) correction across 29 testable phyla. It holds in every phylum with MDH calls and adequate sample size, including Pseudomonadota, Acidobacteriota, Actinomycetota, Bacteroidota, Campylobacterota, Verrucomicrobiota, Chloroflexota, Gemmatimonadota, Methylomirabilota, Halobacteriota and Thermoproteota. [src: lanthanide_methylotrophy_atlas]

### Phylogenetic-correction validation (NB08)

NB08 runs three validations: a naive pooled analysis, a family-level equal-weight bootstrap, and a Bayesian binomial generalized linear mixed model (GLMM) with (1|phylum) + (1|family) random intercepts. The GLMM is a variational-Bayes model fitted with statsmodels.BinomialBayesMixedGLM. All three give estimates above the H1 threshold. The report concludes that H1 is robust to all three frameworks, with 95% CI lower bounds above 10 : 1. [src: lanthanide_methylotrophy_atlas]

| Method | Units | xoxF fraction | Interval |
|---|---|---|---|
| NB03 naive pooled (genome level) | 3,885 | 0.950 | [0.942, 0.956] [src: lanthanide_methylotrophy_atlas] |
| NB08 family-level equal weight | 271 | 0.960 | [0.941, 0.976] [src: lanthanide_methylotrophy_atlas] |
| NB08 GLMM | 3,885 | 0.993 | [0.992, 0.994] [src: lanthanide_methylotrophy_atlas] |

The family bootstrap counts each of 271 MDH-informative GTDB families once. It shows that H1 is not driven by the 117 K-genome size of Pseudomonadota. The GLMM gives a phylogeny-corrected ratio of ~143 : 1, with 95% credible interval [122, 169]. The report attributes this higher value to random effects absorbing phylum-level heterogeneity, which it says reveals more extreme dominance within typical phyla. [src: lanthanide_methylotrophy_atlas]

### Taxonomic distribution

The report finds the biggest per-genome xoxF rates in phyla rarely tied to one-carbon metabolism in textbook accounts. In the table below, Methylomirabilota (28.7 %), Acidobacteriota (28.3 %) and Gemmatimonadota (25.4 %) have the highest phylum rates. The report's text names Acidobacteriota (28 %) and Gemmatimonadota (25 %) as highest and calls them rarely cited in the methylotrophy literature. It also lists Methylomirabilota (29 %) among high-rate carriers outside the methylotroph canon. Pseudomonadota has 2,988 xoxF calls, but its per-genome rate is only 2.5 %. [src: lanthanide_methylotrophy_atlas]

| Phylum | Genomes | xoxF | mxaF | xoxF rate | xoxF:mxaF | p_BH |
|---|---|---|---|---|---|---|
| Acidobacteriota | 1,006 | 285 | 3 | 28.3 % | 95 : 1 | 1.2 × 10⁻⁷⁹ [src: lanthanide_methylotrophy_atlas] |
| Gemmatimonadota | 386 | 98 | 1 | 25.4 % | 98 : 1 | 1.5 × 10⁻²⁷ [src: lanthanide_methylotrophy_atlas] |
| Methylomirabilota | 80 | 23 | 7 | 28.7 % | 3.3 : 1 | 0.011 [src: lanthanide_methylotrophy_atlas] |
| Pseudomonadota | 117,619 | 2,988 | 171 | 2.5 % | 17.5 : 1 | 0.0 [src: lanthanide_methylotrophy_atlas] |
| Verrucomicrobiota | 2,440 | 19 | 5 | 0.78 % | 3.8 : 1 | 0.015 [src: lanthanide_methylotrophy_atlas] |

Methylomirabilota and Verrucomicrobiota have modest ratios, 3.3 : 1 and 3.8 : 1, but both remain significant after BH-FDR correction. [src: lanthanide_methylotrophy_atlas]

Within Pseudomonadota, Pseudomonadaceae alone contributes 566 xoxF genomes against 1 mxaF genome. Xanthobacteraceae (Bradyrhizobium) and Rhizobiaceae (Mesorhizobium) follow. The canonical methylotroph families are enriched: Beijerinckiaceae has 171 xoxF genomes in 508 (33.7 %) and Hyphomicrobiaceae has 33 in 56 (58.9 %). [src: lanthanide_methylotrophy_atlas]

Several phyla are xoxF-only, with zero mxaF annotations: Bacteroidota, Cyanobacteriota, Chloroflexota, Planctomycetota, Campylobacterota, Actinomycetota, and the archaeal Halobacteriota and Thermoproteota. The report interprets these findings as expanding the candidate set of free-living lanthanide-utilising organisms beyond classical methylotrophs. [src: lanthanide_methylotrophy_atlas]

### Relation to the literature

Pol et al. (2014, Nature) is described as the founding paper for lanthanide-dependent methanol dehydrogenase. It characterised XoxF in Methylacidiphilum fumariolicum SolV from a volcanic mudpot. The report says its survey supports their assertion that XoxF is the more widespread enzyme and extends the count to thousands of genomes. It places ~3,690 xoxF-bearing genomes across diverse phyla, including Acidobacteriota, Gemmatimonadota, Bacteroidota and archaea. [src: lanthanide_methylotrophy_atlas]

Chistoserdova (2016) reviewed methylotroph diversity and hypothesised xoxF predominance from ~hundreds of genomes. The report's References list this paper, "Lanthanides: New life metals?", in World Journal of Microbiology and Biotechnology, 32(8), 138. The report states that its 19 : 1 ratio at 293K genomes confirms this hypothesis at larger scale. It describes the work as the first pangenome-scale (293K-genome) atlas of the lanthanide-dependent methanol-oxidation cassette. It also calls the 19 : 1 ratio, with 95% CI [13.07, 27.69], the first numerical answer at scale to how dominant xoxF is. [src: lanthanide_methylotrophy_atlas]

## Lanmodulin clade restriction and xoxF co-occurrence

Bakta-validated lanmodulin is confined to three α-Proteobacterial methylotroph families in the atlas (62 of 62 genomes), so hypothesis H3a is strongly supported. Co-occurrence with xoxF is 79.0 %, just under the pre-registered 80 % threshold, so H3b is not formally supported. The report limits one conclusion, that lanmodulin is not a phylogenetically widespread REE handler, to its 62-genome resolution. [src: lanthanide_methylotrophy_atlas] See also [[concepts/lanmodulin-clade-restriction-and-xoxf-co-occurrence]] and [[entities/lanmodulin]].

### Clade restriction (H3a)

Bakta-validated `product = 'Lanmodulin'` is detected in 62 genomes representing 10 species. All 62 (100 %) fall within Beijerinckiaceae, Acetobacteraceae or Hyphomicrobiaceae, the three α-Proteobacterial methylotroph families pre-specified in H3. A one-sided binomial test against the 80 % threshold gives p = 9.8 × 10⁻⁷, so H3a is strongly supported. [src: lanthanide_methylotrophy_atlas]

The report calls this restriction unusual for a protein supposedly "central to bacterial REE biology". At the 62-genome resolution, it concludes that lanmodulin is not a phylogenetically widespread REE handler. The report says this 100 % restriction at KBase Data Lakehouse scale tightens the restriction substantially compared with Cotruvo's small-scale survey. Cotruvo et al. (2018, JACS) discovered lanmodulin in Methylobacterium extorquens AM1 and characterised its picomolar REE binding. [src: lanthanide_methylotrophy_atlas]

#### Carrier taxa

Methylobacterium extorquens is the dominant carrier, with 22 genomes and 1 lanmodulin copy each, so the report finds no paralog story. The report names further contributors, listed in the table. The table is partial: the listed counts do not account for all 62 genomes. [src: lanthanide_methylotrophy_atlas]

| Taxon | Lanmodulin-carrying genomes |
|---|---|
| Methylobacterium extorquens | 22 [src: lanthanide_methylotrophy_atlas] |
| Uncharacterised Acetobacteraceae genus g__BOG-930 | 12 [src: lanthanide_methylotrophy_atlas] |
| M. thiocyanatum | 6 [src: lanthanide_methylotrophy_atlas] |
| M. rhodesianum | 6 [src: lanthanide_methylotrophy_atlas] |
| M. aminovorans | 4 [src: lanthanide_methylotrophy_atlas] |
| Hyphomicrobium_B | 2 [src: lanthanide_methylotrophy_atlas] |
| Methylocella | 2 [src: lanthanide_methylotrophy_atlas] |

### xoxF co-occurrence (H3b)

Lanmodulin and xoxF co-occur, from any annotation source, in 49 / 62 = 79.0 % of lanmodulin genomes. This is just under the pre-registered 80 % threshold (one-sided binomial p = 0.65), so H3b is not formally supported. [src: lanthanide_methylotrophy_atlas]

The report suggests the 13/62 lanmodulin-without-xoxF genomes may reflect annotation incompleteness or genuine alternative lanthanide-handling pathways, because lanmodulin can bind REEs without being co-located with a lanthanide-MDH operon. It reads the mismatch in both directions as suggesting two things. Lanmodulin may have binding or transport roles decoupled from methanol-oxidation operons. XoxF-bearing genomes may also handle REEs without lanmodulin's small-protein chelation pathway. [src: lanthanide_methylotrophy_atlas] These are interpretations, not tested results.

### Literature context

Skovran & Martinez-Gomez (2015, Science) is a review establishing the "lanthanide switch" in Methylobacterium. The report finds xoxF in 102/209 Methylobacterium genomes and lanmodulin in 46/209. It calls both counts consistent with that model. Picone & Op den Camp (2019, Curr Opin Chem Biol) reviewed REE-dependent enzymes and noted that XoxF distribution beyond cultured methylotrophs was an open question. The report's data place ~3,690 xoxF-bearing genomes across diverse phyla, including Acidobacteriota, Gemmatimonadota, Bacteroidota and archaea. [src: lanthanide_methylotrophy_atlas]

### Proposed follow-up

The report proposes a multiple-sequence alignment of representative lanmodulin cluster proteins in M. extorquens. It would test whether the protein has diversified within a single operon-defined locus or is invariant across the species. [src: lanthanide_methylotrophy_atlas]

## Environmental associations of the xoxF cassette

Soil/sediment is the strongest environmental enrichment of the xoxF cassette in this report. Host-associated genomes are strongly depleted. REE-impacted sites are elevated only descriptively, because the sample is too small to pass the false discovery rate threshold. The soil and host results rest on large genome counts and very small corrected p-values. The REE-impacted result rests on 37 genomes. [src: lanthanide_methylotrophy_atlas]

### Test and results by environment class

The report ran per-class Fisher's exact tests of any_xoxF against the generic_environmental reference class. It applied Benjamini-Hochberg FDR correction. The reference class has 21,538 genomes and an xoxF rate of 3.69 %. [src: lanthanide_methylotrophy_atlas]

| Class | Genomes | xoxF rate | OR (vs generic_environmental) | p_BH |
|---|---|---|---|---|
| soil_sediment | 13,779 | 6.84 % | 1.92 | 6.1 × 10⁻³⁹ [src: lanthanide_methylotrophy_atlas] |
| marine | 15,554 | 4.76 % | 1.31 | 7.8 × 10⁻⁷ [src: lanthanide_methylotrophy_atlas] |
| volcanic_geothermal | 3,450 | 3.19 % | 0.86 | 0.20 [src: lanthanide_methylotrophy_atlas] |
| mining | 1,636 | 4.10 % | 1.12 | 0.38 [src: lanthanide_methylotrophy_atlas] |
| ree_impacted | 37 | 10.81 % | 3.51 | 0.082 [src: lanthanide_methylotrophy_atlas] |
| methylotrophic | 5 | 20.0 % | 8.70 | 0.20 [src: lanthanide_methylotrophy_atlas] |
| host_associated | 107,600 | 0.22 % | 0.058 | 0.0 [src: lanthanide_methylotrophy_atlas] |

Volcanic_geothermal, mining, ree_impacted and methylotrophic do not reach significance. [src: lanthanide_methylotrophy_atlas]

### Interpretation

The report considers H2 partially supported. It calls soil/sediment by far the strongest broad-class enrichment. It sees this as consistent with methanol oxidation being a known soil process and with the lanthanide minerals in soil. It reports that soil typically contains 100–300 mg/kg total REE and is the natural habitat of the methylotroph families that carry the cassette. In the KBase Data Lakehouse pangenome, the signal is dominated by soil/sediment rather than by volcanic or REE-mining environments. [src: lanthanide_methylotrophy_atlas]

The report reads the host-associated depletion as consistent with methylotrophy being absent from the gut/host niche. [src: lanthanide_methylotrophy_atlas]

Within Acidobacteriota, soil-sediment enrichment survives (within-phylum OR=2.16, p_BH=2.2 × 10⁻⁵). The report suggests that at least part of the soil signal is therefore not pure phylogenetic confounding. [src: lanthanide_methylotrophy_atlas]

### Limits

- The REE-impacted xoxF rate is 10.8 % against a 3.7 % baseline, with OR=3.51. This is a descriptive elevation. With n=37 it does not clear the FDR threshold (p_BH = 0.082). [src: lanthanide_methylotrophy_atlas] The report treats it as descriptive only. A larger collection of explicitly REE-impacted metagenomes would test whether REE supply itself selects for the cassette. [src: lanthanide_methylotrophy_atlas]
- H2 relies on within-phylum stratified analyses, not a fully phylogeny-aware mixed model. The report says that extension would benefit from a higher-quality REE-impacted sample collection. [src: lanthanide_methylotrophy_atlas]
- The ncbi_env environmental classes come from text mining with hierarchical regex priorities. The host_associated class is broad and covers gut, skin, oral and infection contexts. [src: lanthanide_methylotrophy_atlas] Misclassifications are possible, but the report states that the soil/sediment enrichment and host depletion survive. [src: lanthanide_methylotrophy_atlas]
- AlphaEarth coverage of xoxF genomes is 39.5 % (1,457 / 3,690), against a 28 % pangenome baseline. [src: lanthanide_methylotrophy_atlas] That leaves 60.5 % of xoxF carriers without environmental coordinates. [src: lanthanide_methylotrophy_atlas] The report scoped out embedding-based niche analysis, though a coverage-restricted supplementary analysis is feasible. [src: lanthanide_methylotrophy_atlas]

### Proposed follow-up

- Run PCA/UMAP on AlphaEarth environmental embeddings, stratified by phylum. This would test whether xoxF-bearing organisms cluster in distinct biogeographic niches. [src: lanthanide_methylotrophy_atlas]
- Recruit REE-mining tailings, leachate and bioreactor metagenomes from existing sequence archives. This would make the REE-impacted signal inferential rather than descriptive. [src: lanthanide_methylotrophy_atlas]
- Run targeted RB-TnSeq with lanthanum / cerium chloride in the FitnessBrowser organism panel. This follows the metal_fitness_atlas Priority 2 wet-lab proposal. [src: lanthanide_methylotrophy_atlas]
- Measure genome-wide gene fitness under La/Ce stress. The report says this would identify the first transposon-validated REE-tolerance gene set in xoxF-carrying *Pseudomonas putida*, *Cupriavidus*, *Sphingomonas* and similar soil organisms. [src: lanthanide_methylotrophy_atlas]

See also [[concepts/environmental-association-of-lanthanide-dependent-methanol-oxidation-genes]].

## Community profile of REE acid-mine-drainage MAGs

The report's 37 metagenome assembled genomes (MAGs) from rare earth element acid mine drainage (REE-AMD) water are taxonomically diverse and are not dominated by canonical methylotrophs. Their functional profile reads as acid-stress and metal-resistance defense, not methanol oxidation. The evidence is descriptive only, from a single bioproject. [src: lanthanide_methylotrophy_atlas] See also [[concepts/community-function-of-rare-earth-acid-mine-drainage-mags]].

### Taxonomic composition

The MAGs come from samples tagged "rare earth elements-acid mine drainage (REEs-AMD) contaminated river water" (BioSamples SAMN16745347-..., MIMAG.water.6.0 package). Acidophilic and metal-tolerant lineages lead the community. These include Acidocella, Acidiphilium, Thiomonas and Metallibacterium. They also include several Burkholderiaceae_A/_B genera (Limnohabitans, Rhodoferax_A, Trinickia), Bacteroidota Chitinophagaceae, Actinomycetota Acidimicrobiia, Chloroflexota and Cyanobacteriota. The set also contains a previously uncharacterised clade, f__REEB76 / g__REEB76, which was discovered from these samples and named for them. The report describes this as the first descriptive characterization of community function for such MAGs. [src: lanthanide_methylotrophy_atlas]

### Lanthanide-related genes are rare

Only 4/37 REE-AMD MAGs carry any xoxF. Bakta-validated lanmodulin is present in 0/37 MAGs. Bakta-validated xoxJ is also present in 0/37. The report states that methylotrophs are present but rare. [src: lanthanide_methylotrophy_atlas]

### Stress-defense functional signature

The report calls the functional profile a textbook acid-mine-drainage stress profile. Counts below are the number of MAGs, out of 37, in which each Bakta product appears. [src: lanthanide_methylotrophy_atlas]

| Category | Bakta product | MAGs (of 37) |
|---|---|---|
| DNA repair | RecN | 33 [src: lanthanide_methylotrophy_atlas] |
| DNA repair | RadA | 32 [src: lanthanide_methylotrophy_atlas] |
| DNA repair | RecO | 31 [src: lanthanide_methylotrophy_atlas] |
| DNA repair | RecA | 28 [src: lanthanide_methylotrophy_atlas] |
| DNA repair | RadC | 24 [src: lanthanide_methylotrophy_atlas] |
| Acid resistance | FtsH zinc metalloprotease | 31 [src: lanthanide_methylotrophy_atlas] |
| Acid resistance | proton-translocating NAD(P)+ transhydrogenase | 27 [src: lanthanide_methylotrophy_atlas] |
| Heavy-metal response | MerR-family regulators | 30 [src: lanthanide_methylotrophy_atlas] |
| Oxidative stress | thioredoxin reductase | 25 [src: lanthanide_methylotrophy_atlas] |
| Oxidative stress | glutathione peroxidase | 24 [src: lanthanide_methylotrophy_atlas] |

### Interpretation

The report reads this case as complicating the narrative that REE-impacted environments are full of REE-utilising microbes. In real REE-rich acidic mine drainage, it finds the dominant biology is acid-stress and metal-resistance defense. It calls the profile consistent with a hostile, carbon-poor, low-pH water that selects for chemolithotrophic acidophiles. This is the report's explanation, not a measured result. [src: lanthanide_methylotrophy_atlas]

### Caveats and next steps

The anchor is small (n=37), comes from a single bioproject and is descriptive only. Inferential claims about REE-impacted environments would need a larger and more independent collection. The report proposes a larger REE-impacted metagenome collection. It also proposes studying f__REEB76: its phylogenomic placement, predicted metabolism and any xoxF or lanmodulin presence. [src: lanthanide_methylotrophy_atlas]

## PQQ cofactor support in xoxF-bearing genomes

Most xoxF-bearing genomes that look like they lack PQQ support are annotation gaps, not true absences. PQQ is an obligate XoxF cofactor, yet the pilot exploration found 2,320 xoxF-bearing genomes with no eggNOG PQQ-biosynthesis annotation. The completed analysis cross-checked 2,185 genomes lacking eggNOG pqq against Bakta `product`-field PQQ matches. The evidence is an annotation-level comparison of two sources, assessed at the gene-call level with no sequence-level checks. [src: lanthanide_methylotrophy_atlas]

### Support by annotation source

eggNOG alone supports PQQ biosynthesis poorly in the xoxF set. Complete eggNOG pqqA-E occurs in 33 genomes (0.9 % of the xoxF set), and partial eggNOG pqq (1–4 of A-E) occurs in 1,472 genomes (39.9 %). Bakta adds support where eggNOG has none. Bakta-only strong support (≥3 PQQ products) occurs in 899 genomes (24.4 %), and Bakta-only partial support (1–2 PQQ products) occurs in 389 genomes (10.5 %). Neither source detects PQQ in 897 genomes (24.3 %). [src: lanthanide_methylotrophy_atlas]

Of the 2,185 genomes with no eggNOG pqq, 1,288 (59 %) have at least one Bakta PQQ product. The report calls these pure annotation gaps, where Bakta detects PQQ that eggNOG misses. It therefore resolves the "PQQ paradox" by attributing 59 % of xoxF-without-PQQ cases to eggNOG gaps that Bakta detects. For future PQQ work in the KBase Data Lakehouse pangenome, the report recommends the union of eggNOG and Bakta sources. [src: lanthanide_methylotrophy_atlas] See also [[concepts/annotation-source-disagreement-and-coverage]].

### The unresolved remainder

The report states that about 24 % of xoxF carriers genuinely lack PQQ evidence and are candidates for further investigation. These are the 897 genomes (24.3 %) with no PQQ detected by either source. The report lists three candidate explanations: assembly incompleteness, pseudogenization, and genuine reliance on community-acquired PQQ. It does not establish any one of them. [src: lanthanide_methylotrophy_atlas]

Telling these explanations apart needs sequence-level inspection, which is outside the report's scope. The limit is that xoxF and PQQ presence or absence is assessed at the gene-call level. The report did not screen for pseudogenes, truncated ORFs or assembly fragmentation. The report proposes sequence-level genome-quality filtering for these genomes. Its stated next step is per-genome ORF integrity and CheckM2 completeness scoring of the roughly 897 no-PQQ-detected genomes. [src: lanthanide_methylotrophy_atlas]

## Marker-source calibration, annotation limits and data sources

eggNOG and bakta (two genome annotation tools) disagree sharply for several lanthanide-methylotrophy markers, so the report picks a trusted source per marker. The calibration rests on a 134,578-row hit-bearing genome matrix. The bakta product field is the trusted source for lanmodulin and xoxJ, and eggNOG is primary for xoxF, mxaF and pqqA-E. [src: lanthanide_methylotrophy_atlas] The evidence is a direct count comparison.

### Per-marker agreement between sources

Agreement varies sharply by marker. Counts below are genomes in the 134,578-row hit-bearing matrix. [src: lanthanide_methylotrophy_atlas]

| Marker | Both | eggNOG only | bakta only | Source the report trusts |
|---|---|---|---|---|
| lanmodulin | 0 | 505 | 62 | bakta only; eggNOG Preferred_name='lanM' is noise [src: lanthanide_methylotrophy_atlas] |
| xoxJ | 41 | 46,369 | 20 | bakta only; KO K02030 is non-specific [src: lanthanide_methylotrophy_atlas] |
| xoxF | 418 | 3,272 | 1,402 | eggNOG K00114 primary, bakta as union [src: lanthanide_methylotrophy_atlas] |
| mxaF | 4 | 191 | 8 | eggNOG K14028 [src: lanthanide_methylotrophy_atlas] |
| pqqA-E | varied | varied | 50–90K | eggNOG primary, because bakta over-calls [src: lanthanide_methylotrophy_atlas] |

The report states that eggNOG and bakta calls disagree substantially for xoxJ, lanmodulin and PQQ biosynthesis. Headline statistics use the calibrated source per marker, and secondary union-of-sources analyses are reported alongside. [src: lanthanide_methylotrophy_atlas]

### The lanmodulin false positives

The 505 eggNOG Preferred_name='lanM' hits are concentrated in unrelated gut Bacillota that are not lanthanide users. The named species are Streptococcus pneumoniae (10 genomes), Blautia_A wexlerae (9), Enterococcus faecalis (8), Ruminococcus_B gnavus (8) and Streptococcus pyogenes (7). By contrast, bakta product='Lanmodulin' matches 62 genomes, all in canonical α-Proteobacterial methylotroph clades. [src: lanthanide_methylotrophy_atlas]

The report therefore calls eggNOG Preferred_name='lanM' unusable as a marker. It calls KO K02030 non-specific for xoxJ and bakta product the trustworthy lanmodulin source. It recommends using bakta product exclusively for lanmodulin work in the KBase Data Lakehouse pangenome. [src: lanthanide_methylotrophy_atlas] See [[entities/lanmodulin]] and [[concepts/annotation-source-disagreement-and-coverage]].

The report suggests, as an explanation and not a tested result, that eggNOG's seed-ortholog labelling for lanmodulin is stale or rests on a propagated misannotation. It describes the pattern as likely a single propagated seed-ortholog label, concentrated in a handful of Streptococcus, Blautia and Enterococcus species. It proposes reporting this upstream to the eggNOG-mapper team. [src: lanthanide_methylotrophy_atlas]

### Generalization

The report states that for specialty markers such as lanmodulin and XoxJ, bakta's curated product field outperforms eggNOG's Preferred_name. It describes this as a generalizable pattern beyond rare-earth-element biology. [src: lanthanide_methylotrophy_atlas] This generalization is the report's own claim. The calibration shown here covers the lanthanide-methylotrophy markers only.

### Annotation limits

The atlas is bounded by what eggNOG and bakta call. Genuinely novel rare-earth-element-handling enzymes that lack KEGG/RefSeq homologs would not be detected. [src: lanthanide_methylotrophy_atlas]

### Data sources

The report cites the bakta annotation pipeline (Schwengers et al., 2021, Microbial Genomics) and eggNOG-mapper (Cantalapiedra et al., 2021, Mol Biol Evol). [src: lanthanide_methylotrophy_atlas]

- **kbase_ke_pangenome:** The report uses eggnog_mapper_annotations, bakta_annotations, gene, gene_genecluster_junction, gene_cluster, genome, gtdb_taxonomy_r214v1 and ncbi_env. They supply per-genome marker calls (eggNOG and bakta), the gene-to-genome mapping, GTDB taxonomy and environmental metadata. [src: lanthanide_methylotrophy_atlas] See [[entities/kbase-ke-pangenome]].
- **Taxonomy:** GTDB r214 (Parks et al., 2022, Nat Biotechnol) is the taxonomic backbone of the pangenome. [src: lanthanide_methylotrophy_atlas] All H1/H2/H3 phylogenetic stratification uses GTDB phylum, class, family and genus assignments. [src: lanthanide_methylotrophy_atlas]
- **kescience_bacdive:** The report uses culture_condition, strain and metabolite_utilization. DSMZ methylotroph media serve as a taxonomic anchor and as validation of BacDive's lanthanide/methanol coverage. [src: lanthanide_methylotrophy_atlas] That validation found none in metabolite_utilization. [src: lanthanide_methylotrophy_atlas]

## Data files, notebooks and scripts

The report provides analysis notebooks and generated CSV tables for marker calibration, the H1 test, REE-AMD MAGs (metagenome assembled genomes) and PQQ (pyrroloquinoline quinone) supply. [src: lanthanide_methylotrophy_atlas]

Marker calibration rests on `01_marker_calibration.ipynb`. It extracts per-genome eggNOG and bakta markers, calibrates the source of truth, and identifies eggNOG lanM Preferred_name false positives. Two generated tables describe the lanmodulin calls. `data/eggnog_lanm_false_positive_taxa.csv` lists 264 species-level taxa with an eggNOG lanM call but no bakta Lanmodulin call. `data/bakta_lanmodulin_validated_taxa.csv` lists 10 species-level taxa and is designated the trustworthy lanmodulin set. [src: lanthanide_methylotrophy_atlas]

The H1 test (xoxF versus mxaF) uses `03_h1_formal_test.ipynb`. It applies BH-FDR (Benjamini-Hochberg false discovery rate) correction across phyla and a one-sided binomial test against the 10:1 threshold. `08_phylogenetic_validation.ipynb` adds a three-method validation: naive pooled, family-level equal-weight bootstrap, and Bayesian binomial GLMM. `data/h1_phylogenetic_validation.csv` holds 3 rows of this cross-method H1 validation, with a 95% CI for each. [src: lanthanide_methylotrophy_atlas]

`06_ree_amd_case_study.ipynb` documents the case study of 37 REE-AMD MAGs. `data/ree_amd_mag_inventory.csv` lists these 37 MAGs with their full marker matrix and taxonomy. `07_pqq_supply_asymmetry.ipynb` documents the PQQ supply analysis. `data/pqq_supply_categorization.csv` has 2,185 rows that categorize xoxF-bearing genomes lacking eggNOG PQQ as annotation gaps or no-PQQ-detected. [src: lanthanide_methylotrophy_atlas]

## Caveats and Open Work

- The per-phylum test does not formally control phylogenetic non-independence. [src: lanthanide_methylotrophy_atlas]
- H2 still relies on within-phylum stratified analyses, not a fully phylogeny-aware mixed model. [src: lanthanide_methylotrophy_atlas]
- The REE-AMD anchor is small (n=37), from a single bioproject, and descriptive only. A larger collection of explicitly REE-impacted metagenomes would test whether REE supply selects for the cassette. [src: lanthanide_methylotrophy_atlas]
- xoxF and PQQ calls are made at the gene-call level, with no screening for pseudogenes, truncated ORFs or assembly fragmentation. [src: lanthanide_methylotrophy_atlas]
- The 897 no-PQQ genomes are candidates for assembly incompleteness, pseudogenization or community-acquired PQQ. These explanations need sequence-level inspection. [src: lanthanide_methylotrophy_atlas]
- The atlas cannot detect novel REE-handling enzymes that lack KEGG/RefSeq homologs. [src: lanthanide_methylotrophy_atlas]
- Environmental coordinates are missing for 60.5 % of xoxF carriers. Embedding-based niche analysis was scoped out, though a coverage-restricted analysis is feasible. [src: lanthanide_methylotrophy_atlas]
- Environmental misclassification is possible, but the report states that soil enrichment and host depletion survive it. [src: lanthanide_methylotrophy_atlas]
- eggNOG and bakta disagree for several markers. Headline statistics use the calibrated source, with union-of-sources analyses reported alongside. [src: lanthanide_methylotrophy_atlas]
- The report finds no lanthanide or methanol coverage in BacDive metabolite_utilization. [src: lanthanide_methylotrophy_atlas]
- Proposed next step: use per-genome ORF integrity and CheckM2 completeness scoring on about 897 no-PQQ xoxF genomes. [src: lanthanide_methylotrophy_atlas]

## Slots Into

- [[concepts/taxonomic-distribution-and-relative-prevalence-of-xoxf-and-mxaf-methanol-dehydrogenases]]: xoxF outnumbers mxaF about 19:1. [src: lanthanide_methylotrophy_atlas] The result holds under family-equal-weight correction. [src: lanthanide_methylotrophy_atlas] The mixed-model analysis gives the strongest xoxF dominance signal. [src: lanthanide_methylotrophy_atlas]
- [[concepts/lanmodulin-clade-restriction-and-xoxf-co-occurrence]]: lanmodulin is found in 62 of 62 genomes within three α-Proteobacterial families, and co-occurrence with xoxF is 79.0 %. [src: lanthanide_methylotrophy_atlas]
- [[concepts/environmental-association-of-lanthanide-dependent-methanol-oxidation-genes]]: soil/sediment is enriched and host-associated genomes are depleted, while REE-impacted sites are only descriptively elevated. [src: lanthanide_methylotrophy_atlas]
- [[concepts/community-function-of-rare-earth-acid-mine-drainage-mags]]: the 37 REE-AMD MAGs show a stress-defense profile, not methylotrophy. [src: lanthanide_methylotrophy_atlas]
- [[concepts/pqq-cofactor-biosynthesis-support-in-xoxf-bearing-genomes]]: most apparent PQQ absences are annotation gaps. [src: lanthanide_methylotrophy_atlas]
- [[concepts/annotation-source-disagreement-and-coverage]]: eggNOG and bakta disagree by marker, and a trusted source is chosen for each. [src: lanthanide_methylotrophy_atlas]
