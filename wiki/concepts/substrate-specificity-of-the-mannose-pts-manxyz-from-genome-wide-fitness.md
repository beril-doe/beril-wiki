---
type: "Concept"
description: "What RB-TnSeq fitness across carbon sources shows about the ManXYZ phosphotransferase system versus fructose PTS in Escherichia coli K-12, including cofitness and annotation conflicts."
sources: ["summaries/annotation_gap_discovery__REPORT.md", "summaries/discoveries.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Substrate specificity of the mannose PTS ManXYZ from genome-wide fitness

RB-TnSeq (random barcode transposon sequencing) fitness data from the *Escherichia coli* K-12 Keio collection separate the mannose PTS ManXYZ from the fructose PTS. ManXYZ knockouts are crippled on D-mannose and D-glucosamine but grow normally on D-fructose, and FruA is the fructose transporter. The evidence comes from one organism: the same 168 Fitness Browser experiments, reported in two projects. [src: discoveries, snipe_defense_system] See [[entities/manxyz-mannose-phosphotransferase-system]], [[entities/escherichia-coli]] and [[entities/fitness-browser]].

## Literature Context

The candidate papers describe the Escherichia coli mannose phosphotransferase system (PTS, the phosphoenolpyruvate-dependent sugar uptake and phosphorylation system) as a transporter that handles glucose-class sugars. A purified ManXYZ complex reconstituted into phospholipid vesicles carried out vectorial glucose import coupled to phosphorylation, with Km 30 +/- 6 microM and kcat 401 +/- 32 pmol of Glc/micrograms of IICDMan/min [PMID 7890636](https://pubmed.ncbi.nlm.nih.gov/7890636/). This is an in vitro reconstitution. In Pasteurella multocida, a mannose PTS functionally similar to the E. coli one transports glucose as well as mannose [PMID 9766212](https://pubmed.ncbi.nlm.nih.gov/9766212/). For glucosamine, one study states that it is normally not a substrate of the glucose PTS (PtsG) but is transported by the mannose PTS encoded by manXYZ [PMID 11021940](https://pubmed.ncbi.nlm.nih.gov/11021940/). Mutational work shows that PtsG specificity can be broadened to mannose and glucosamine [PMID 10913076](https://pubmed.ncbi.nlm.nih.gov/10913076/). The N-acetylglucosamine PTS can be altered or overproduced to carry glucose in strains lacking the glucose and mannose PTSs [PMID 29393018](https://pubmed.ncbi.nlm.nih.gov/29393018/). That result comes from revertant mutant backgrounds, not from the unperturbed system. A Clostridium beijerinckii GlcNAc PTS transported glucose but did not complement PTS-dependent mannose utilization in an E. coli mutant [PMID 23995920](https://pubmed.ncbi.nlm.nih.gov/23995920/). In E. coli, growth on N-acetylmuramic acid needed the MurP PTS, and ManXYZ was not necessary [PMID 15060041](https://pubmed.ncbi.nlm.nih.gov/15060041/).

None of these candidate papers addresses fructose transport by ManXYZ, so they neither support nor contradict the fructose result. The corpus finding that manX, manY and manZ knockouts in the Keio collection are severely defective on D-glucosamine and D-mannose but dispensable on D-fructose (fruA, the fructose PTS gene, is -1.44 on fructose) comes from RB-TnSeq (random barcode transposon sequencing) fitness data. It is therefore not tested by these papers. The glucosamine defects (manX -3.79, manY -2.79, manZ -3.63) are consistent with the literature statement that glucosamine is carried by the mannose PTS [PMID 11021940](https://pubmed.ncbi.nlm.nih.gov/11021940/). The strong mannose defects (manX -2.75, manY -3.00, manZ -2.74) are consistent with the mannose PTS's established role. The literature also shows that the mannose PTS transports glucose [PMID 7890636](https://pubmed.ncbi.nlm.nih.gov/7890636/). Glucose was not among the conditions the hub reports, so that part cannot be compared.

The corpus claim that the UniProt "fructose-specific" annotation of ManX is wrong is not addressed by these papers. It remains a novel, annotation-level conclusion that rests on direct measurement in one organism. The tight cofitness of manX, manY and manZ (r = 0.705 to 0.851) agrees with these genes acting as one transporter complex, as in the reconstituted ManXYZ [PMID 7890636](https://pubmed.ncbi.nlm.nih.gov/7890636/). Because the literature shows other PTS components can substitute for glucose transport in altered strains [PMID 29393018](https://pubmed.ncbi.nlm.nih.gov/29393018/), the proposed double-mutant assays are a reasonable way to test cross-talk.

## Fitness profile of manX, manY and manZ

All three genes show severe worst-case defects across 168 experiments, and each has 4 conditions with fit < -2. All scores are log2 ratios from RB-TnSeq. [src: snipe_defense_system]

- manX: worst fitness -3.93, average -0.249, 6 conditions with fit < -1. [src: snipe_defense_system]
- manY: worst fitness -3.82, average -0.171, 10 conditions with fit < -1. [src: snipe_defense_system]
- manZ: worst fitness -4.14, average -0.082, 7 conditions with fit < -1. [src: snipe_defense_system]

ManXYZ was present only in *E. coli* K-12 (Keio) among the 48 Fitness Browser organisms. [src: snipe_defense_system] The result therefore cannot be compared across organisms.

## Substrate specificity against FruA

The substrate comparison shows a clean split. ManXYZ matters on mannose and glucosamine but not fructose, and FruA shows the opposite pattern. [src: snipe_defense_system]

- D-mannose: manX -2.75, manY -3.00, manZ -2.74, fruA -0.06. [src: snipe_defense_system]
- D-glucosamine: manX -3.79, manY -2.79, manZ -3.63, fruA -1.02. [src: snipe_defense_system]
- D-fructose: manX -0.22, manY +0.15, manZ -0.07, fruA -1.44. [src: snipe_defense_system]

The discoveries digest reports the same split in different terms. It gives severe defects on D-mannose (fit = -3.93) and D-glucosamine (fit = -2.75), and dispensability on D-fructose (fit = +0.18 to +0.66). [src: discoveries] The snipe_defense_system report gives sole-carbon means of -3.79, -2.79 and -3.63 on D-glucosamine, and -2.75, -3.00 and -2.74 on D-mannose, for manX, manY and manZ. [src: snipe_defense_system] The cited quotes do not reconcile the digest's single values with these means, so each stands as reported.

Weaker, secondary effects also appear. On D-trehalose fitness is -1.27 for manX and -1.49 for manY, with no manZ value shown. Under sodium chlorite it is -1.47, -1.32 and -1.08 for manX, manY and manZ. [src: snipe_defense_system]

## Cofitness

The three genes are tightly co-fitness correlated: manX↔manZ r=0.851, manX↔manY r=0.705 and manY↔manZ r=0.725. The report reads this as confirming a single operon. [src: snipe_defense_system] This is a correlation-based inference, not a direct test of operon structure. See [[concepts/condition-specific-fitness-correlation-across-carbon-sources]].

## Annotation conflict

UniProt annotates ManX as a "fructose-specific" PTS component. [src: snipe_defense_system] The fitness data **contradict** the UniProt annotation "fructose import across plasma membrane" (GO:0005354, Gene Ontology) for ManX. [src: discoveries] The snipe_defense_system report concludes that ManYZ is a mannose/glucosamine-specific transporter. It notes this fits ManYZ's role as the phage lambda entry receptor. [src: snipe_defense_system] The link is described in [[concepts/phage-resistance-versus-metabolic-cost-trade-off-at-receptor-transporters]].

The annotation_gap_discovery report offers a wider context. Across 14 Fitness Browser organisms and 18 carbon sources, 96 (47.8%) of 201 gapfilled reaction-organism pairs received candidate genes. Keio had 7 annotation gaps, of which 4 were resolved (57.1%). That report found four carbon-source-specific fitness defects. [src: annotation_gap_discovery] The quotes do not tie these numbers to ManXYZ. The snipe_defense_system report lists manX (EIIAB, b1817) with a specific defect on D-mannose and D-glucosamine. [src: snipe_defense_system] See [[concepts/multi-evidence-triangulation-of-metabolic-annotation-gaps]].

## Open Directions

- Compare fitness of the ManXYZ and FruA genes on mannose, glucosamine and fructose in other bacteria with ManXYZ homologs. Only *E. coli* K-12 has ManXYZ among the 48 Fitness Browser organisms, so this would test whether the specificity generalizes.
- Test the UniProt and GO:0005354 annotations against growth data in a larger set of PTS genes. This would show how often fructose labels on mannose-class PTS components are wrong.
- Check operon structure with transcript or genomic-context data. The cofitness values (r=0.705 to 0.851) are indirect evidence.
- Explain the weaker trehalose and sodium chlorite defects, for example with extra conditions or double mutants.
