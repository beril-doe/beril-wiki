---
type: "Concept"
description: "Which functional categories (flagella, amino acid biosynthesis, transport, signaling) populate the cofitness partners of AMR genes across organisms, and how network size relates to mechanism and fitness cost; stops at interpretation of causes."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/comprehensive_metal_ecology__REPORT.md", "summaries/discoveries.md", "summaries/metal_cross_resistance__REPORT.md"]
---
# Functional composition of antimicrobial-resistance cofitness support networks

This page covers which functional categories populate the cofitness partners of antimicrobial resistance (AMR) genes across organisms, and how network size relates to mechanism and fitness cost. The evidence comes mainly from one analysis of 801 AMR genes across 28 Fitness Browser organisms. Enrichment of flagellar and amino acid biosynthesis terms is statistically supported, but no term is significantly specific to one AMR mechanism, and network size does not track fitness cost. [src: amr_cofitness_networks, discoveries] See also [[summaries/amr_cofitness_networks__REPORT]].

## Network size and coverage

Most AMR genes have a cofitness neighborhood. Of 801 AMR genes with fitness data, 769 (96%) have at least one extra-operon cofitness partner at |r| > 0.3. Mean support-network size is 233 genes at |r|>0.3, 110 at |r|>0.4 and 71 at |r|>0.5. The report warns that the 233-gene networks include many weak associations, so it asks for confirmation at |r| > 0.4. [src: amr_cofitness_networks]

## Conserved core and second tier

Four broad categories form a conserved core across all mechanisms: transmembrane transport (87–100% of organisms), signal transduction (87–100%), transcription regulation (96–100%) and phosphorelay signaling (91–100%). Flagellar motility (53–61%) and amino acid biosynthesis (30–73%) form a second tier of conservation. Broad terms such as transmembrane transport and membrane appear in nearly all support networks and all genomes. They may therefore mask more specific signals. [src: amr_cofitness_networks]

## Enriched specific categories

Flagellar and amino acid biosynthesis terms are enriched in several organisms at FDR<0.05 (false discovery rate), with mean odds ratios (OR) of about 5. [src: amr_cofitness_networks] The terms are listed below.

- GO:0071973, flagellum-dependent cell motility: 5 organisms, mean OR 4.7 [src: amr_cofitness_networks]
- GO:0044780, flagellum assembly: 5 organisms, mean OR 5.3 [src: amr_cofitness_networks]
- GO:0009288, bacterial-type flagellum: 4 organisms, mean OR 4.9 [src: amr_cofitness_networks]
- GO:0071978, flagellum-dependent swarming: 4 organisms, mean OR 5.0 [src: amr_cofitness_networks]
- GO:0000105, histidine biosynthesis: 3 organisms, mean OR 5.3 [src: amr_cofitness_networks]
- GO:0000162, tryptophan biosynthesis: 3 organisms, mean OR 5.3 [src: amr_cofitness_networks]

The central digest restates the flagellar motility, flagellum assembly, histidine and tryptophan results from the same analysis. [src: discoveries] This is one account of one result, not independent replication. See [[entities/flagellar-motility-genes]] and [[entities/histidine-and-tryptophan-biosynthesis]].

Detection depended on annotation source. Old Fitness Browser SEED annotations gave 0/280 significant tests, and only InterProScan GO (68% coverage) revealed the enrichment. [src: discoveries] A permutation enrichment on old SEED gave 23 significant tests of 250, with membrane/cell wall as the top signal (24%, fold 1.12). The mechanism-specific GO analysis gave 212 significant tests of 9,244, topped by efflux histidine biosynthesis in 6 organisms. [src: amr_cofitness_networks] See [[concepts/annotation-coverage-and-resolution-in-genome-wide-cofitness-analysis]].

## Mechanism differences

Mechanism differences are suggestive only. Efflux genes show the strongest amino acid biosynthesis enrichment, with histidine in 6 organisms and tryptophan in 5. Metal resistance genes show stronger chemotaxis enrichment, in 4 organisms. However, no GO term is significantly mechanism-specific after FDR correction. Histidine biosynthesis gives the only hint, with efflux at 68% versus metal at 30% (p = 0.013 uncorrected, q = 0.18 after FDR). [src: amr_cofitness_networks] See [[concepts/organism-specific-versus-mechanism-specific-wiring-of-amr-support-networks]].

A separate report on metal cross-resistance found metal-specific genes enriched for transporters/efflux and iron/metal-related functions. [src: metal_cross_resistance] That is a different gene set and analysis. The metal ecology report states that its functional-category contrast (Δβ ≈ 0.036) is not reproduced at equivalent resolution in AMR, two-component system (TCS) or ATP-binding cassette (ABC) transporter families. [src: comprehensive_metal_ecology]

## Network size and fitness cost

Network size does not correlate with AMR gene fitness cost (Spearman rho = −0.006, p = 0.87, N = 769). This holds within mechanisms: efflux rho = −0.049, enzymatic rho = +0.038, metal rho = −0.031, all p > 0.4. The size of the co-regulatory neighborhood does not explain the uniform cost of resistance (+0.086 from amr_fitness_cost). The report notes the null may reflect insufficient variance in fitness cost across genes. [src: amr_cofitness_networks] See [[concepts/fitness-cost-of-antimicrobial-resistance-genes]].

## Interpretation and caveats

The report calls this the first pan-bacterial mapping of AMR co-fitness neighborhoods across 28 organisms. It cautions that the flagellar and amino acid enrichment may reflect shared dispensability under lab conditions rather than mechanistic co-regulation. See [[concepts/shared-dispensability-as-a-confound-in-cofitness-enrichment]]. The 28 organisms are lab-adapted, biased toward Pseudomonas and limited in ecological diversity. [src: amr_cofitness_networks] The digest also suggests that co-regulation with motility and biosynthesis reflects competition for the proton motive force as a source of AMR costs. [src: discoveries] That is a proposal, not a measured result. See [[entities/proton-motive-force]].

A related report on AMR fitness cost offers its own hypotheses. It says that only AMR genes whose cost was minimized by compensatory evolution persist. It also says conservation reflects acquisition history rather than cost. Its 25 organisms are lab-adapted, so natural-population costs may be underestimated. [src: amr_fitness_cost]

## Open Directions

- Repeat the enrichment with a null matched for dispensability, such as non-AMR genes with equal fitness-defect breadth. This would test whether flagellar and biosynthesis enrichment exceeds shared dispensability.
- Rerun the mechanism-specific GO tests at |r| > 0.4, with more organisms per mechanism. This would show whether the histidine efflux-versus-metal hint (q = 0.18) survives.
- Test the proton motive force hypothesis directly. Compare fitness cost of AMR genes with and without flagellar partners under conditions that perturb proton motive force.
- Repeat the analysis outside the lab-adapted, Pseudomonas-heavy set, or reweight by clade, to test generality.
- Remove the broadest GO terms, or use finer annotations, to see whether specific signals emerge.
