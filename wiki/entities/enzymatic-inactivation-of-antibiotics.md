---
type: "Gene_Or_Pathway"
description: "AMR mechanism class including beta-lactamases, the most evenly distributed across environments."
sources: ["summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/gene_function_ecological_agora__REPORT.md"]
aliases: ["beta-lactamases", "bla"]
---
# Enzymatic inactivation of antibiotics

Enzymatic inactivation of antibiotics is an antimicrobial resistance (AMR) mechanism class that includes beta-lactamases (gene family bla). One report describes it as the most uniformly distributed AMR mechanism across environments. [src: amr_environmental_resistome] For beta-lactamases specifically, another report finds them mostly core and nearly neutral for fitness in the Fitness Browser (FB) cross-reference, and a third finds genus-level gains far more frequent than ancient gains. [src: amr_pangenome_atlas, gene_function_ecological_agora] The evidence comes from four separate projects.

## Key facts

- The assembled resistome holds 26,220 enzymatic-inactivation gene clusters. [src: amr_environmental_resistome]
- The report describes the class, including beta-lactamases, as the most uniformly distributed mechanism: present in all environments, dominant in none. [src: amr_environmental_resistome]
- bla is among the top AMR gene families, with 6,115 hits. [src: amr_pangenome_atlas]

## Distribution across environments

Enzymatic-inactivation fractions of AMR are 28.2% in clinical, 24.1% in human gut, 44.1% in host-associated, 34.3% in soil, 41.2% in aquatic and 33.6% in other environmental species. Bacterial species still differ by environment, but the effect is small (Kruskal-Wallis H=266.0, p=2.0×10⁻⁵⁵, η²=0.019). [src: amr_environmental_resistome] See [[concepts/environment-dependent-resistance-mechanism-composition]] and [[entities/kruskal-wallis-test-with-eta-squared-effect-size]].

## Conservation

The atlas census assigns 15,755 hits (19.0%) to enzymatic inactivation, of which 28.2% are core. It assigns 12,824 hits (15.4%) to beta-lactamase, of which 54.9% are core. The report calls beta-lactamases intrinsic resistance genes in the chromosomal backbone, with enrichment p=7.7e-74 versus baseline. Known mobile elements blaTEM, tet(C) and ant(2'')-Ia are instead 0% core, fully accessory or singleton. [src: amr_pangenome_atlas]

A separate conservation analysis in the amr_fitness_cost report finds enzymatic inactivation genes 16% accessory, so overwhelmingly core. [src: amr_fitness_cost] The two reports give their core and accessory fractions separately, and this page does not reconcile them. See [[concepts/intrinsic-versus-acquired-resistance-gene-conservation]].

## Fitness effects

Beta-lactamases in the Fitness Browser cross-reference are nearly neutral, with median fitness -0.001. [src: amr_pangenome_atlas] Narrow-spectrum enzymatic inactivation genes flip fitness only under their matching antibiotic. Beta-lactam resistance genes show a 50% flip rate among 105 pairs across 10 organisms, which the report considers consistent with many tests using non-carbenicillin beta-lactams. The report proposes, as an explanation, that its modest transposon-based cost estimate reflects many Fitness Browser AMR genes being acquired determinants such as beta-lactamases and acetyltransferases, not costly target modifications. [src: amr_fitness_cost] See [[concepts/fitness-cost-of-antimicrobial-resistance-genes]] and [[concepts/antibiotic-dependent-fitness-flip-of-resistance-genes]].

## Horizontal transfer signal

The gene_function_ecological_agora project committed to adding documented cross-phylum β-lactamase families from the CARD bla group, alongside class-I CRISPR-Cas Pfam systems, as known horizontal gene transfer (HGT) positive controls. It cites Bonomo (2017) for cross-phylum spread of TEM, CTX-M, NDM and OXA-48. [src: gene_function_ecological_agora]

In the GTDB KO atlas, pos_betalac has 139,000 gains. Of these, 44.2% are recent (genus-level), 32.7% older_recent, 10.7% mid, 7.5% older and 4.9% ancient (phylum or above). The recent-to-ancient ratio is 44.2 / 4.9 = 9.0, which the atlas lists as 9.0× for β-lactamase. [src: gene_function_ecological_agora]

Other diagnostics:
- At family rank in the UniRef50 relative-threshold diagnostic, pos_betalac has median consumer z −6.37, Δ vs neg_ribosomal +0.62, and one-sided MW p 5×10⁻⁸. [src: gene_function_ecological_agora]
- The class has median Sankoff/n_present 19.0, above housekeeping. [src: gene_function_ecological_agora] See [[entities/sankoff-parsimony]].
- The earlier NB09b set had 110 KOs, median Sankoff/n_present 2.64 and median n_present_leaves 390. [src: gene_function_ecological_agora]

See [[concepts/horizontal-gene-transfer-inference-metrics-and-control-class-calibration]].
