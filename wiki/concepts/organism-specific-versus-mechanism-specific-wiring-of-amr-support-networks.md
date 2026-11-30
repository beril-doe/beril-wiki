---
type: "Concept"
description: "Whether AMR cofitness partners are shaped more by the host organism's regulatory wiring or by the resistance mechanism, including module membership and compensation hypotheses."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_environmental_resistome__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/discoveries.md", "summaries/module_conservation__REPORT.md"]
---
# Organism-specific versus mechanism-specific wiring of AMR support networks

AMR (antimicrobial resistance) cofitness partners appear to follow the host organism's wiring more than the resistance mechanism. [src: amr_cofitness_networks, discoveries] The evidence is one analysis of cofitness support networks with a significant statistic. Its explanations are interpretations: the report says its literature support holds only if co-regulation is correct, and it calls its result consistent with compensation. [src: amr_cofitness_networks] See [[summaries/amr_cofitness_networks__REPORT]] for the source report.

## Organism versus mechanism

Support-network overlap is higher between different mechanisms in one organism than between the same mechanism in different organisms. Different AMR mechanisms in the same organism have mean GO (Gene Ontology) Jaccard 0.375, read as sharing 38% of cofitness GO terms. The same mechanism across organisms has mean GO Jaccard 0.207, read as 21% shared. [src: amr_cofitness_networks] An MWU (Mann-Whitney U) test on the difference gives p = 4.3×10⁻¹³. [src: amr_cofitness_networks, discoveries]

The report concludes that the organism's regulatory landscape shapes the AMR support network far more than the type of resistance mechanism. Its example: an efflux pump in Pseudomonas shares more cofitness partners with a beta-lactamase in the same Pseudomonas than with an efflux pump in Shewanella. It treats this as a genuine structural property of genome organization, not an artifact of enrichment categories. It also regards the result as robust to the dispensability confound, because each organism seems to have its own characteristic set of dispensable or co-varying genes. [src: amr_cofitness_networks]

As a null result, module size does not differ between efflux and enzymatic mechanisms (both 48, MWU p = 0.91). [src: amr_cofitness_networks] Related work on [[concepts/functional-composition-of-antimicrobial-resistance-cofitness-support-networks]] covers what the partners are.

Resistance islands bear on module membership. One report detects 1,517 islands in 54% of species, mean phi = 0.827, and concludes that AMR genes are often co-inherited as multi-gene modules. [src: amr_strain_variation] See [[concepts/resistance-islands-and-co-occurrence-of-amr-genes]].

## Compensation and regulation hypotheses

The report ties the organism-specific pattern to earlier puzzles. Mechanism predicts conservation (metal 44% accessory versus efflux 13%) but not fitness cost. It attributes cost to the organism's gene content and growth context, and conservation to the mechanism's acquisition history. [src: amr_cofitness_networks] A separate report explains the conservation pattern by ecology: efflux genes are core because they serve host-associated organisms constitutively, and metal resistance is accessory because it varies with environmental metal exposure. [src: amr_environmental_resistome] See [[concepts/intrinsic-versus-acquired-resistance-gene-conservation]] and [[concepts/fitness-cost-of-antimicrobial-resistance-genes]]. A pan-bacterial report claims novelty in showing the mechanism-specific intrinsic–acquired conservation dichotomy (OR=0.49). [src: amr_pangenome_atlas]

Two literature frames are offered, both interpretive:
- Martinez & Rojo (2011) reviewed the link between metabolism and intrinsic resistance, noting that global metabolic regulators modulate antibiotic susceptibility. [src: amr_cofitness_networks] The report says this supports its findings only if the co-regulation interpretation is correct. [src: amr_cofitness_networks]
- Olivares Pacheco et al. (2017) showed efflux pump costs in P. aeruginosa are metabolic (PMF drain) and compensated by metabolic rewiring. [src: amr_cofitness_networks] Eckartt et al. (2024, Nature) identified compensatory mutations targeting the same functional pathway as the resistance mutation. [src: amr_cofitness_networks] The report finds organism-specific networks consistent with compensation integrating AMR genes into whatever programs the organism already has. [src: amr_cofitness_networks]

The fitness-cost report hypothesizes that uniform mechanism costs (~0.086 fitness units relative to background) mean only AMR genes whose cost was minimized by compensatory evolution persist. It notes the RB-TnSeq (random barcode transposon sequencing) organisms are lab-adapted with long evolutionary time to compensate. It also proposes that horizontal transfer may preferentially capture genes already cost-optimized in the donor, or that recipients compensate rapidly. [src: amr_fitness_cost]

A module-conservation report separately finds that family breadth does not predict conservation (rho=-0.01). It suggests that conservation is a property of individual genes, not of a module's cross-organism scope. [src: module_conservation] This is a different measure from AMR cofitness overlap, so it is context rather than a test of the organism-specific result.

## Tensions

- The compensation account is a hypothesis, and the RB-TnSeq organisms are lab-adapted strains with extensive evolutionary time to compensate. [src: amr_fitness_cost]

## Open Directions

- Test the co-regulation versus compensation interpretations by comparing cofitness partners under conditions where the pump is and is not expressed.
- Repeat the Jaccard comparison with organisms matched for phylogeny and gene count, to check the dispensability confound directly.
- Test whether resistance-island members share partners within an organism more than non-island AMR genes.
- Compare partner sharing for core versus accessory AMR genes, to test whether acquisition history shapes integration.
