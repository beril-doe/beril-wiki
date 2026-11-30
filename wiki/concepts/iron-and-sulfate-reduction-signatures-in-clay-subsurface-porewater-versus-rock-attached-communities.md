---
type: "Concept"
description: "Whether corrected multi-heme cytochrome iron-reduction and sulfate-reduction marker prevalence differ between deep clay, shallow clay and soil cohorts."
sources: ["summaries/bacillota_b_subsurface_accessory__REPORT.md", "summaries/clay_confined_subsurface__REPORT.md", "summaries/discoveries.md", "summaries/enigma_sso_asv_ecology__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md"]
---
# Iron- and sulfate-reduction signatures in clay subsurface porewater versus rock-attached communities

Once the iron-reduction (IR) detector is corrected to multi-heme cytochrome signals, IR prevalence does not differ significantly between deep clay, shallow clay and soil cohorts. [src: bacillota_b_subsurface_accessory, discoveries] Sulfate reduction (SR) still separates the deep clay cohort from the shallow cohort and from soil baseline, and from the rock-attached null. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] The evidence comes from one re-analysis of one small deep cohort (n=9), so it is suggestive and not general. [src: clay_confined_subsurface]

## What the correction changed

The original clay project scored IR with the wrong KEGG ortholog (KO) markers. The correction scores a genome positive if any of three signals is present: PFAM PF02085 (Cytochrom_CIII multi-heme c-type), PFAM PF22678 (Cytochrom_c_NrfB-like multi-heme nitrite reductase), or a CXXCH heme-binding motif count ≥4 in gene_cluster.faa_sequence. [src: bacillota_b_subsurface_accessory] See [[entities/multi-heme-cytochrome-detector]] and [[concepts/reliability-of-kegg-ortholog-markers-for-multi-heme-cytochrome-iron-reduction]].

Original versus corrected IR rate by cohort:

- anchor_deep (Mont Terri Opalinus + bentonite), n=9: 11.1% (1/9) originally, 55.6% (5/9) corrected. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface, discoveries]
- anchor_shallow (Coalvale + Cerrado + agricultural), n=30: 50.0% (15/30) originally, 40.0% (12/30) corrected. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface, discoveries]
- soil_baseline, n=149: 20.1% (30/149) originally, 40.9% (61/149) corrected. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface, discoveries]

The original pattern was shallow far above deep. The report had read it as a Mitzscherling rock-attached IR-rich pattern in shallow clay, with a 3.7-fold shallow enrichment over soil baseline (p=0.0025). [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] After correction, shallow is lower than deep, and the report calls the original interpretation an artefact. [src: bacillota_b_subsurface_accessory, discoveries] The pairwise Fisher's exact tests were all non-significant: deep vs shallow OR=1.88 p=0.46, deep vs baseline OR=1.80 p=0.49, shallow vs baseline OR=0.96 p=1.0. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] The report withdraws the IR-side narrative. [src: clay_confined_subsurface]

## Sulfate reduction still holds

The deep clay cohort is enriched for SR markers: 5/9 are SR-positive, against a Mitzscherling rock-attached null of 0.2% (binomial p=4×10⁻¹²). [src: bacillota_b_subsurface_accessory, clay_confined_subsurface, discoveries] The SR markers K11180, K11181, K00394, K00395 and K00958 were correctly identified, so this result stands. [src: bacillota_b_subsurface_accessory, discoveries] Five of nine anchor_deep genomes carry the dissimilatory sulfate reduction module (Sat, AprAB, DsrAB). [src: clay_confined_subsurface] See [[entities/dissimilatory-sulfate-reduction-pathway]].

SR_complete comparisons from the clay report (Fisher's exact test):

- Deep vs shallow: OR=∞, p=2×10⁻⁴. [src: clay_confined_subsurface]
- Deep vs soil baseline: OR=33.8, p=5×10⁻⁵. [src: clay_confined_subsurface] A second table gives 5/9 deep against 5/140 baseline, OR=33.8, p_BH=2.5×10⁻⁴. [src: clay_confined_subsurface]
- Shallow vs soil baseline: OR=0.0, p=0.59. [src: clay_confined_subsurface]

The report also gives a CheckM-filtered marker-class breakdown. Deep had IR_only=1, SR_only=5, both=0, neither=3. Shallow had IR_only=15, SR_only=0, both=0, neither=15. Soil baseline had IR_only=29, SR_only=4, both=1, neither=106. IR_complete under the original markers was 1/9 in deep against 30/140 in baseline (OR=0.46, p_BH=0.69). [src: clay_confined_subsurface]

## What survives of the porewater framing

The "porewater bias" headline holds on SR alone. The Mitzscherling rock-attached versus Bagnoud porewater dichotomy is half-supported (SR side) and half-unsupported (IR side). [src: bacillota_b_subsurface_accessory, clay_confined_subsurface] One report notes that the correction is robust for multi-heme cytochromes but does not settle whether the original porewater-pattern narrative is fully recovered or partly undercut. It proposes a correction notebook and a report amendment saying the IR-side H3 finding is artefactual. [src: bacillota_b_subsurface_accessory] See [[concepts/porewater-bias-as-a-general-signature-of-cultivation-based-subsurface-collections]] and [[concepts/cultivation-bias-toward-porewater-versus-rock-attached-subsurface-communities]].

## Related context from other projects

In the Oak Ridge cultivation-gap comparison of cultured genomes with subsurface MAGs (metagenome-assembled genomes), SR splits by gene. The dsrAB genes (K11180, K11181) are 3.0-3.1 log2 depleted in cultured genomes. aprAB (K00394) shows no significant difference, and sat/PAPSS (K00395, K00958) are cultured-enriched. The category has 5 KOs, mean log2 ratio +0.79, 4/5 significant, and only partly matches predictions. The report suggests the two SR subsystems have different taxonomic distributions. The same report says its enrichment of aerobic respiration (log2 = +7.3), motility/chemotaxis (log2 = +7.2) and denitrification (log2 = +2.1) recapitulates the clay porewater-bias signature. Across 10 marker categories (36 KOs), its H1 depletion hypothesis is only partially supported. It cites Jungbluth et al. (2017) for dissimilatory sulfate reduction as a core deep-subsurface metabolism. [src: oak_ridge_cultivation_gap]

In ENIGMA SSO genus-based inference, IR peaks at U1 (2.3%) with Anaeromyxobacter, read as suboxic with available Fe(III). Geobacter is 0.00 in sediment and 0.01 in groundwater, a 5.5× groundwater enrichment. [src: enigma_sso_asv_ecology] These are separate datasets and are not directly comparable to the clay cohorts.

## Tensions

- The original clay analysis reported shallow IR enrichment (50% vs 11%). [src: bacillota_b_subsurface_accessory] After correction shallow is 40% and deep 55.6%, with no significant difference. [src: bacillota_b_subsurface_accessory, clay_confined_subsurface]
- The porewater headline is kept via SR. [src: bacillota_b_subsurface_accessory] The IR half of the dichotomy is withdrawn. [src: clay_confined_subsurface]

## Open Directions

- Re-test the deep cohort with a larger set of deep-clay genomes, since n=9 gives little power for the non-significant IR comparisons.
- Compare the multi-heme detector's three signals separately, to see which drives the deep cohort's 5/9 positives.
- Test the SR contrast with taxonomy-aware controls, linking to [[concepts/phylum-level-confounding-of-habitat-specific-anaerobic-gene-content]].
- Check the Oak Ridge sat/PAPSS versus dsrAB split in the clay cohorts, to see whether SR gene subsets differ by taxon.
