---
type: "Dataset"
description: "Strain-level gene-content and strain-competition reference (LSS-PRISM) covering 59 gut commensal species, used to test IBD-biased adaptation genes."
sources: ["summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md"]
aliases: ["Kumbhari", "LSS-PRISM"]
---
# Kumbhari strain-adaptation gene inference dataset

The Kumbhari strain-adaptation gene inference dataset (also Kumbhari, LSS-PRISM) is a strain-level gene-content and strain-competition reference covering 59 gut commensal species. The ibd_phage_targeting project used it to test whether inflammatory bowel disease (IBD)-biased adaptation genes exist. The evidence is from one cohort and supports a commensal-methodology result more than a pathobiont one. [src: ibd_phage_targeting]

## Key facts

- NB10a used the precomputed `ref_kumbhari_s7_gene_strain_inference` table, with 219,121 gene × species rows across 59 species. It cross-referenced `fact_strain_competition`, with 15,520 strain × sample rows and 100 UHGG genome IDs in 94 LSS-PRISM participants. [src: ibd_phage_targeting]
- It is the only project dataset with strain-level resolution, so the H3b test is restricted to it. [src: ibd_phage_targeting]
- NB10a analyzed 23,579 genes with false discovery rate (FDR) <0.10: 12,159 IBD-biased and 11,420 health-biased, across 59 species. [src: ibd_phage_targeting]
- Elsewhere in the project, NB05 uses it as a scoring input. The CD-versus-healthy-control reference signal uses log₂FC > 0.5 and FDR < 0.10. [src: ibd_phage_targeting] A strain-competition disease-dominance or IBD-adapted-strain gene signal scores 0.5 on the engraftment/strain-adaptation axis. [src: ibd_phage_targeting]

## H3b result: adaptation enrichment

The report calls hypothesis H3b, that strain-adaptation gene content discriminates disease-adapted from health-adapted strains, SUPPORTED. IBD-biased genes were enriched for adaptation functions and depleted for housekeeping functions. [src: ibd_phage_targeting]

| Category | IBD-biased set | Background | Fisher OR | p |
|---|---|---|---|---|
| Adaptation (7 subcategories) | 2.13 % | 1.59 % | 1.38 | 2.4e-6 [src: ibd_phage_targeting] |
| Housekeeping (6 subcategories) | 2.81 % | 4.36 % | 0.62 | 6.4e-20 [src: ibd_phage_targeting] |
| Unclassified | 95.06 % | 94.05 % | — | — [src: ibd_phage_targeting] |

The strict housekeeping-domination falsifiability bound was rejected. [src: ibd_phage_targeting]

Mucin/glycan utilization was the dominant adaptation theme, with 94 IBD-biased genes. [src: ibd_phage_targeting] The other adaptation subcategories were:

- two-component signaling, 52 genes [src: ibd_phage_targeting]
- antibiotic resistance, 35 genes [src: ibd_phage_targeting]
- membrane transport specialty, 33 genes [src: ibd_phage_targeting]
- virulence/secretion, 15 genes [src: ibd_phage_targeting]
- bile acid, 15 genes [src: ibd_phage_targeting]
- oxidative stress response, 15 genes [src: ibd_phage_targeting]

### Genes shared across species

These KEGG orthologs were IBD-biased in the most species:

| KO | Species | Annotation |
|---|---|---|
| K03088 | 21 | Sigma factor (RpoE/RpoS, environmental stress response) [src: ibd_phage_targeting] |
| K01990 | 20 | ABC (ATP-binding cassette) transporter ATP-binding protein [src: ibd_phage_targeting] |
| K06147 | 19 | ABC-2 type transport system [src: ibd_phage_targeting] |
| K02529 | 18 | LacI/GalR family transcriptional regulator [src: ibd_phage_targeting] |
| K07240 | 17 | TIM44-like protein [src: ibd_phage_targeting] |
| K03424 | 17 | TatD-related deoxyribonuclease [src: ibd_phage_targeting] |
| K08303 | 16 | SmpB (tmRNA-binding, translation rescue) [src: ibd_phage_targeting] |
| K03466 | 15 | DNA topoisomerase [src: ibd_phage_targeting] |

Top gene symbols included corC (Mg²⁺/Co²⁺ efflux), luxQ (autoinducer-2 quorum sensing), pglA and rfbC (capsule polysaccharide/lipopolysaccharide), bepC (efflux pump) and abgB (aminobenzoyl-glutamate utilization). Each was consistent across 9-10 species. The report reads the pattern as classic niche adaptation, dominated by transport, regulation, stress response and DNA repair. It also reads it as consistent with a real IBD-niche gene signature across several commensals. [src: ibd_phage_targeting]

## Null results: species-abundance mediation

The discoveries digest records "zero strain-adaptation gene signal in Kumbhari" and reads it as species-abundance mediation, with no within-species strain-content escape route for phage targeting. [src: discoveries] The project report itself found many FDR-passing genes across the panel (see above). [src: ibd_phage_targeting] Its zero results are stated for individual species. The digest's phrase does not name a species, so this page does not say which result it refers to.

*Flavonifractor plautii* (see [[entities/flavonifractor-plautii]]) had zero FDR<0.10 strain-adaptation genes among 3,245 genes tested. This held despite its Crohn's disease (CD) association at species level and its bile-acid 7α-dehydroxylation evidence. The report interprets this as an informative null. It says the CD association depends on how much *F. plautii* is present, not on which strain dominates. It corroborates the NB07b within-carrier analysis. The report hypothesizes that the 7α-dehydroxylation activity is encoded by core bai-operon genes present in essentially all strains. [src: ibd_phage_targeting]

For phage design, the report predicts that targeting species with this profile depletes the encoded activity predictably. It sees no within-species escape route through gene-content selection. For *Mediterraneibacter gnavus* (see [[entities/mediterraneibacter-gnavus]]), NB10a found no Kumbhari signal. The report labels its mechanism species-abundance-mediated. [src: ibd_phage_targeting]

## Caveats

- Only *F. plautii* of the actionable Tier-A core is among the 59 species. [src: ibd_phage_targeting] *Hungatella hathewayi*, *Mediterraneibacter gnavus*, *Eggerthella lenta*, *Enterocloster bolteae* and *Escherichia coli* are absent, because Kumbhari focused on commensal strain heterogeneity, not pathobiont mechanism. [src: ibd_phage_targeting]
- H3b therefore validates the methodology on 59 commensals and directly tests one actionable Tier-A species. [src: ibd_phage_targeting] It does not directly extend to pathobiont mechanisms. [src: ibd_phage_targeting]
- The result comes from one cohort, and the cross-cohort sensitivity test was acknowledged to be weak. [src: ibd_phage_targeting]
- About 95 % of FDR-passing genes are unclassified by the gene-symbol regex. The enrichment therefore applies to the category-classified subset, not the full gene set. [src: ibd_phage_targeting] See [[concepts/annotation-coverage-and-annotation-density-bias-in-functional-enrichment]].

See also [[summaries/ibd_phage_targeting__REPORT]] and [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]].
