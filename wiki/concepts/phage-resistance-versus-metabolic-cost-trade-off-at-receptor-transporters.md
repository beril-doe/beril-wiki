---
type: "Concept"
description: "Whether loss of a phage-entry transporter buys resistance at a metabolic price, and whether a defense system that acts at the pore can avoid that price; stops at the ManYZ/lambda example."
sources: ["summaries/costly_dispensable_genes__REPORT.md", "summaries/discoveries.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Phage resistance versus metabolic cost trade-off at receptor transporters

Losing a phage-entry transporter can buy resistance at a metabolic price. The evidence centres on the ManYZ mannose transporter and phage lambda in Escherichia coli. It comes from published knockout studies and Fitness Browser data, plus one report's interpretation that the SNIPE defense system avoids the cost. The SNIPE resolution is an interpretation in the report, not a direct measurement. [src: snipe_defense_system] See [[entities/manxyz-mannose-phosphotransferase-system]], [[entities/bacteriophage-lambda]] and [[entities/snipe]].

## The cost of losing the receptor

Knocking out ManYZ gives strong phage resistance and a metabolic price. The knockout studies are published work, not data from the KBase Data Lakehouse. In Escherichia coli (Keio collection, BW25113; Burmeister et al. 2021, PMID 34032565), manY (EIIC, JW1807) knockouts give zero phage lambda growth after 24h, with loss of mannose transport and a partial glucose transport defect. manZ (EIID, JW1808) knockouts reduce phage growth by 5 orders of magnitude, with the same metabolic cost as manY. [src: snipe_defense_system]

Fitness Browser data (168 experiments, E. coli K-12 Keio collection) show ManXYZ knockouts have severe defects on D-mannose (fit = -3.93) and D-glucosamine (fit = -2.75). [src: discoveries] The report reads this as showing ManYZ is mannose/glucosamine-specific, consistent with its role as the lambda entry receptor. [src: snipe_defense_system] See also [[concepts/substrate-specificity-of-the-mannose-pts-manxyz-from-genome-wide-fitness]].

The trade-off also shapes populations. In coevolution experiments, man mutants sweep to >95% frequency under phage pressure. They decline sharply when phages evolve alternative injection mechanisms (Burmeister et al. 2021). [src: snipe_defense_system] Across 188 E. coli strains, Lambdavirus 411_P1 infects only 1/188 (0.5%), versus 43.4% for Myoviridae. The report calls this consistent with widespread ManYZ receptor loss. [src: discoveries] That is a consistency argument, not a test of the cause.

## Can a pore-acting defense avoid the cost?

The snipe_defense_system report concludes that SNIPE resolves the trade-off by giving phage defense without sacrificing transporter function. It states that SNIPE constitutively localizes to the inner membrane and cleaves phage DNA passing through the ManYZ pore (Saxton et al. 2026). SNIPE therefore acts at the adsorption/injection step, where phage success is determined. [src: snipe_defense_system] SNIPE targets ManYZ because lambda uses this mannose transporter for DNA injection, and it is not a general sugar transporter. [src: discoveries]

On this account, SNIPE-bearing strains keep full transporter function and gain the resistance of man knockouts without the metabolic cost. The report also reads the co-occurrence of SNIPE and the mannose transporter in one organism as consistent with SNIPE defending ManYZ pores that offer a phage entry route. This co-occurrence is supporting context, not a measurement of cost avoidance. [src: snipe_defense_system]

A separate report reads costly, non-conserved genes as horizontal-gene-transfer debris, including defense systems that impose metabolic costs on their host. [src: costly_dispensable_genes] That framing implies defense systems may carry their own cost, which the ManYZ argument does not weigh. [src: costly_dispensable_genes, snipe_defense_system] For the broader context, see [[concepts/adsorption-receptors-versus-defense-systems-as-determinants-of-phage-host-range]].

## Open Directions

- Measure growth on D-mannose and D-glucosamine in matched SNIPE-bearing and SNIPE-free strains. This would test directly whether SNIPE leaves transporter function intact.
- Compare the fitness cost of carrying SNIPE with the cost of man knockouts in one genetic background. This would put a number on the claimed absence of cost.
- Screen genomes for SNIPE alongside ManXYZ presence or loss. This would test whether the co-occurrence holds beyond the cited organism.
- Test whether phages that evolve alternative injection mechanisms escape SNIPE as well as man mutants. This would show whether the resolution is durable.
