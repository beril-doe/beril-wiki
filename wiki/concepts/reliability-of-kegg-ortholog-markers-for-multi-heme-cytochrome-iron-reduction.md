---
type: "Concept"
description: "How misidentified or non-canonical KEGG orthologs corrupted an iron-reduction marker analysis and how a domain-and-motif multi-heme cytochrome detector replaces them; stops at marker-calling methodology."
sources: ["summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/discoveries.md", "summaries/essential_metabolome__REPORT.md"]
---
# Reliability of KEGG ortholog markers for multi-heme cytochrome iron reduction

The clay_confined_subsurface project used three KEGG ortholog (KO) markers for iron reduction (IR) that were not iron-reduction genes. The bacillota_b_subsurface_accessory report replaced them with a multi-heme cytochrome detector. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] Two project reports and a digest document the mismatch. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface, discoveries] The corrected rates reverse the original shallow-versus-deep pattern, and no cohort comparison stays significant. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] See [[entities/multi-heme-cytochrome-detector]] for the detector and [[concepts/iron-and-sulfate-reduction-signatures-in-clay-subsurface-porewater-versus-rock-attached-communities]] for the biology.

## Literature Context

The candidate papers describe multi-heme c-type cytochromes (MHCs) as the machinery of extracellular iron respiration. They also show how specific these proteins are. In Shewanella, dissimilatory iron reduction runs through six multiheme c-type cytochromes, and the outer membrane cytochromes OmcA and MtrC are the terminal reductases that pass electrons to iron (hydr)oxides [PMID 32978123](https://pubmed.ncbi.nlm.nih.gov/32978123/). The two proteins differ in function. In whole-cell attachment experiments with wild type and deletion mutants on goethite, OmcA gave rapid initial attachment, and MtrC gave a larger contact area and a longer-term interfacial reaction [PMID 32978123](https://pubmed.ncbi.nlm.nih.gov/32978123/). MtrA is a periplasmic decaheme cytochrome. Its hemes are bound through CXXCH motifs and distal histidines. In Shewanella sp. strain ANA-3, mutating six of nine proximal histidines in CXXCH lowered MtrA expression, and the proximal histidine mutants could not reduce ferrihydrite [PMID 22923588](https://pubmed.ncbi.nlm.nih.gov/22923588/). Distal histidine mutations had graded effects, and extracellular respiration could still proceed with them [PMID 22923588](https://pubmed.ncbi.nlm.nih.gov/22923588/). Multiheme cytochromes are also not limited to bacterial iron reducers. Members of the Methanoperedenaceae, grown in a freshwater sediment bioreactor, expressed several shared MHCs that were differentially expressed. This suggests different extracellular electron transfer pathways, in a community that coupled methane oxidation to Mn(IV) reduction [PMID 31988473](https://pubmed.ncbi.nlm.nih.gov/31988473/).

The corpus's CXXCH-motif criterion is **consistent with** this literature. The heme-binding CXXCH motif is functionally important in MtrA, because changes at proximal histidines abolished ferrihydrite reduction [PMID 22923588](https://pubmed.ncbi.nlm.nih.gov/22923588/). That supports using motif counts, together with the PFAM domains PF02085 and PF22678, as a marker for multi-heme cytochrome iron-reduction potential. The candidate papers do not test the detector itself. They do not evaluate its threshold of at least 4 CXXCH motifs, its false-positive rate, or PF22678, a nitrite-reductase family. Those points stay open, as the hub's Open Directions say.

The corpus's main claim is that K07811, K17324 and K17323 encode TMAO reductase and glycerol ABC transport proteins, not iron-reduction genes. That claim is **novel** relative to these papers, which do not address KEGG ortholog assignment. The papers do give a biological reason why a KO-based approach would be fragile. Shewanella iron reduction depends on a specific set of multiheme cytochromes with distinct roles, namely OmcA, MtrC and MtrA [PMID 32978123](https://pubmed.ncbi.nlm.nih.gov/32978123/) [PMID 22923588](https://pubmed.ncbi.nlm.nih.gov/22923588/). The hub reports that KEGG has no canonical KO for these omcS and mtr cytochromes. Substituting unrelated KOs would therefore miss them. The same reasoning suggests that the corrected cohort rates, which showed no significant differences, should be read cautiously. The anchor_deep cohort has only n=9, and the candidate papers say nothing about the clay subsurface cohorts. They are also mechanistic or single-system studies, and two of them are in vitro or laboratory-strain work. They cannot confirm or contradict the corpus's cohort-level results.

See [[concepts/limits-of-keyword-and-marker-based-functional-annotation]] and [[entities/multi-heme-cytochrome-detector]].

## What went wrong with the original markers

The clay project (PR #231, merged) used K07811, K17324 and K17323 as iron-reduction markers in its H3 porewater-versus-rock-attached test. [src: discoveries] These KOs encode TMAO reductase, glycerol ABC (ATP-binding cassette) transport ATP-binding protein, and glycerol ABC transport permease. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] The reports give KOfam thresholds of 1336.87, 363.93 and 318.27 for the three. [src: bacillota_b_subsurface_accessory] The digest gives them as 1336, 363 and 318. [src: discoveries]

The underlying cause is that KEGG has no canonical KO for the Geobacter omcS or Shewanella mtr operon multi-heme outer-surface cytochromes. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface, discoveries] The original analysis therefore substituted unrelated genes without noticing. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] The report adds that the eggNOG-mapper threshold filters on sequence similarity, not on the biological identity of the KO, so the mismatch passed unchecked. [src: bacillota_b_subsurface_accessory]

A sister project (NB04) independently flagged the same problem. KEGG KO assignment is unreliable for niche genes without canonical KOs, such as omcS, mtrCAB and MGE-borne resistance cassettes. KEGG-based marker mining for them silently substitutes unrelated functions. This is one instance of the broader problem of unreliable marker-based annotation, discussed in [[concepts/limits-of-keyword-and-marker-based-functional-annotation]]. [src: clay_confined_subsurface]

## The replacement detector

The corrected detector scores a genome positive for multi-heme cytochrome IR potential if any of three signals is present. [src: bacillota_b_subsurface_accessory] The signals are:

- PFAM PF02085, Cytochrom_CIII multi-heme c-type. [src: bacillota_b_subsurface_accessory]
- PFAM PF22678, Cytochrom_c_NrfB-like multi-heme nitrite reductase. [src: bacillota_b_subsurface_accessory]
- A CXXCH heme-binding motif count of at least 4 in gene_cluster.faa_sequence, a method the report calls canonical since Methé et al. 2003 on Geobacter. [src: bacillota_b_subsurface_accessory]

The report proposes this triple-signal pattern as reusable in the KBase Data Lakehouse when KEGG KO assignment is unreliable. [src: bacillota_b_subsurface_accessory] The clay report describes the same combined detector. [src: clay_confined_subsurface, discoveries]

## Effect on the results

The correction changed the cohort rates in both directions. The table gives the original wrong-KO rate and the corrected multi-heme cytochrome rate. [src: bacillota_b_subsurface_accessory, discoveries]

| Cohort | n | Original | Corrected | Claims |
|---|---|---|---|---|
| anchor_deep (Mont Terri Opalinus + bentonite) | 9 | 11.1% (1/9) | 55.6% (5/9) | [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] |
| anchor_shallow (Coalvale + Cerrado + agricultural) | 30 | 50.0% (15/30) | 40.0% (12/30) | [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] |
| soil_baseline | 149 | 20.1% (30/149) | 40.9% (61/149) | [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] |

The original shallow >> deep pattern reverses, with deep slightly higher. No cohort comparison is significant after correction (all Fisher p ≥ 0.46). [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] Multi-heme cytochrome content is similar across the three clay cohorts and the soil baseline. [src: bacillota_b_subsurface_accessory] The IR_complete comparison of anchor_deep (1 of 9) with soil_baseline (30 of 140) gave Fisher OR (odds ratio) 0.46 and p_BH 0.69. The IR depletion test against the rock-attached null was also not significant (n=9, observed=1, expected=0.63, p=0.87). [src: clay_confined_subsurface]

The correction invalidated the earlier claim of 3.7-fold IR-marker enrichment in shallow clay against the soil baseline (p=0.0025). [src: clay_confined_subsurface] The Mitzscherling rock-attached IR-rich interpretation of shallow clay is withdrawn. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] See [[entities/mitzscherling-et-al-2023-rock-attached-community-profile]].

## Limits of the correction

The corrected porewater-bias headline holds through sulfate reduction (SR) alone. The rock-attached versus porewater dichotomy is half-supported (SR side) and half-unsupported (IR side). [src: clay_confined_subsurface] The same concern about undetected non-canonical pathways appears for GapMind, which does not detect non-canonical or poorly characterized pathways. [src: essential_metabolome]

## Open Directions

- Re-run the corrected detector on other KBase Data Lakehouse cohorts that used KEGG KOs for omcS or mtrCAB-type genes, to find other silent substitutions the NB04 note suggests.
- Validate the triple-signal detector against genomes with known Geobacter and Shewanella iron-reduction phenotypes, to measure its false-positive rate. Nitrite-reductase-like PFAM hits are one likely source.
- Check each signal separately on the anchor_deep cohort (n=9), to see which one drives the 5/9 result and how the small sample limits the null comparisons.
- Add a KO-identity check, comparing the KO name with the intended function, to marker-mining workflows before thresholds are applied.
