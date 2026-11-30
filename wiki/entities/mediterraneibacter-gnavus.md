---
type: "Organism"
description: "Mucin-degrading, glucorhamnan-producing gut Lachnospiraceae species, formerly Ruminococcus gnavus, a top Crohn's-associated target with only temperate phages known."
sources: ["summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md"]
aliases: ["M. gnavus", "R. gnavus", "Ruminococcus gnavus"]
---
# Mediterraneibacter gnavus

Mediterraneibacter gnavus (also written M. gnavus, R. gnavus or Ruminococcus gnavus) is a mucin-degrading, glucorhamnan-producing gut species that the ibd_phage_targeting project scored as an actionable Crohn's disease (CD) phage target. Its evidence for CD enrichment is strong across several analyses. Its phage options are weak, because only temperate phages are known. [src: ibd_phage_targeting] See [[summaries/ibd_phage_targeting__REPORT]] for the full project.

## Key facts

- Producer of an inflammatory glucorhamnan polysaccharide (Henke et al. 2019). [src: ibd_phage_targeting] The report calls it a mucin-glucorhamnan producer with a well-characterized mucin-degradation mechanism. [src: ibd_phage_targeting]
- NB05 scored it 3.8, rank 2 among six actionable Tier-A targets. [src: ibd_phage_targeting]
- It carries 39 BGCs (biosynthetic gene clusters) with 26 CD-enriched CB-ORFs, the largest such count. [src: ibd_phage_targeting] A separate count gives 58 BGCs, 31 of them lanthipeptides. [src: ibd_phage_targeting] NB08a also lists 58 BGCs with 0 iron MIBiG and 0 genotoxin MIBiG matches. [src: ibd_phage_targeting] The report gives both BGC counts.
- The NB17 matrix lists E1+E3 ecotype membership, no bile-acid cost, a temperate-only phage tier and 91 % UC Davis prevalence. It rates the species Tier-1 limited. [src: ibd_phage_targeting]

## Evidence for CD association

CD enrichment appears under several methods.

- NB00 finds it CD-enriched under both raw and CLR (centered log-ratio) Mann–Whitney tests. [src: ibd_phage_targeting]
- In NB04c's within-substudy meta-analysis, the pooled CLR-Δ is +5.13 (FDR ~0, sign concordance 4/4). [src: ibd_phage_targeting] The discoveries digest also reports within-substudy CD↑ +5.13 and LinDA E3 +1.64. [src: discoveries]
- NB04e ranks it first among E1 Tier-A candidates (CLR-Δ +4.85, FDR 2e-12). [src: ibd_phage_targeting] In HMP2 it is a top E1 replicator (effect +1.08, FDR 3e-13). [src: ibd_phage_targeting]
- In the provisional E3 analysis of a single study (HallAB_2017), its CLR-Δ is +4.46. [src: ibd_phage_targeting]
- The report retracts NB04's within-ecotype results for it (E1 CD↓ −2.7, E3 CD↑ +1.6). [src: ibd_phage_targeting]
- In HMP2 NB07d it loads positively (+0.195) on CC1, in the CD direction. [src: ibd_phage_targeting]
- Its NB08a CB-ORFs: 19 matched, 5 (26 %) CD-up at FDR<0.10, 0 CD-down, mean effect +1.43. [src: ibd_phage_targeting]
- NB07a attributed 8 Tier-A pathway pairs > 0.4 to it. [src: ibd_phage_targeting] NB07b found 0 CD-up and 0 CD-down pathways, and H3a (b) was untestable. [src: ibd_phage_targeting]

## Ecology and bile acids

M. gnavus and E. coli show positive correlation with primary tauro-bile acids and negative correlation with secondary bile acids. The report therefore places them outside the HMP2 7α-dehydroxylation network. [src: ibd_phage_targeting] The discoveries digest likewise says they do not actively 7α-dehydroxylate. [src: discoveries] Targeting it therefore carries low bile-acid cost. [src: ibd_phage_targeting] See [[concepts/bile-acid-7-dehydroxylation-deficit-and-the-ecological-cost-of-targeting-bile-acid-transforming-species]].

NB10a finds no Kumbhari signal, and the report labels its mechanism species-abundance-mediated. NB07c reports A. caccae–M. gnavus coupling of ρ_meta +0.31 and a mean iron-pathway correlation of +0.16. The report reads negative B. nordii coupling with M. gnavus and F. plautii as consistent with niche competition for similar polysaccharide substrates. [src: ibd_phage_targeting]

In HMP2 NB11, ANCA × M. gnavus has partial r=+0.31, raw ρ=+0.24 and FDR=0.40. The Harvard cohort gives r=+0.456 (p=0.008) and CCHMC (Cincinnati Children's Hospital Medical Center) gives r=−0.03, not significant. In paired HMP2 data it correlates with the Unknown phage family at ρ −0.134, p 7e-4. NB14 reports the same negative correlation, in a family-classification gap covering 80 % of observations. [src: ibd_phage_targeting]

## Phage availability

Only temperate phages are known: 6 temperate siphoviruses. The species is absent from the [[entities/phagefoundry]] collection and has weak in-vivo signal. The report classes it as limited, so alternatives are needed. [src: ibd_phage_targeting] See [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]].

The report proposes two routes:
- Lytic-locked phage engineering, if natural lytic phages remain unavailable after INPHARED/IMG-VR querying. [src: ibd_phage_targeting] Targeting is considered possible if this succeeds. [src: ibd_phage_targeting]
- Biochemical glucorhamnan-synthesis targets or inhibitors (Henke 2019), if engineering fails. [src: ibd_phage_targeting]

## UC Davis cohort and monitoring

In NB15, the per-target prescribing rate is 91 %. The report calls it near-universal but temperate-only, and an unmet phage-targeting need. [src: ibd_phage_targeting] See [[entities/uc-davis-kuehl-wgs-crohn-s-disease-cohort]].

Patient 6967 is the only multi-timepoint UC Davis CD patient with biological replicates. This patient shifted from E1 to E3 across 2 visits. M. gnavus expanded 14.0× (0.53 → 7.45), the dominant signature. Other Tier-A species rose 1.3–3.1×. The longitudinal data file also reports this expansion. [src: ibd_phage_targeting]

From this, the report hypothesizes that M. gnavus qPCR could be a cheap ecotype-state proxy. A 5-fold change would trigger a full ecotype re-test, avoiding metagenomics at every visit. Validation requires a prospective cohort with paired qPCR and metagenomics across timepoints. [src: ibd_phage_targeting] See [[concepts/ecotype-aware-per-patient-phage-cocktail-design-and-state-dependent-dosing]].

## Slots Into

- [[concepts/pathobiont-target-prioritization-for-ibd-phage-therapy]]: score 3.8 and Tier-1 limited priority. [src: ibd_phage_targeting]
- [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]]: temperate-only evidence. [src: ibd_phage_targeting]
