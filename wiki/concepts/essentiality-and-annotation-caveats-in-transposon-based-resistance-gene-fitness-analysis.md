---
type: "Concept"
description: "Measurement and classification limits (essential-gene censoring, keyword-based AMR identification, polar effects, relative fitness) on inferring resistance gene costs from RB-TnSeq data."
sources: ["summaries/adp1_triple_essentiality__REPORT.md", "summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/conservation_vs_fitness__REPORT.md", "summaries/discoveries.md", "summaries/essential_genome__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/module_conservation__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Essentiality and annotation caveats in transposon-based resistance gene fitness analysis

Inferring what resistance genes cost from transposon fitness data has limits. Missing insertions can hide essential genes, resistance genes are identified partly by keyword, insertions can have polar effects, and fitness is measured relative to the pool average. [src: conservation_vs_fitness, essential_genome, amr_fitness_cost] These limits come mainly from caveats that the report authors state. Two results test them directly: a tier-comparison null result and a knockout comparison in one organism. [src: amr_fitness_cost, adp1_triple_essentiality] See [[concepts/fitness-cost-of-antimicrobial-resistance-genes]] for the cost estimate these limits qualify.

## Literature Context

The candidate papers say little about the measurement limits this page discusses: essential-gene censoring, keyword-based annotation, polar effects and relative fitness. They do bear on the biological question the page addresses, which is whether resistance genes carry a fitness cost. They give a mixed picture, and most of them study acquired resistance in pathogens.

Several papers report that acquired resistance elements carry a cost that is small or context-dependent. Tet(X3) and Tet(X4) tigecycline-resistance genes on conjugative plasmids conferred "a mild fitness cost (relative fitness of >0.704)" [PMID 31133751](https://pubmed.ncbi.nlm.nih.gov/31133751/). IncN plasmids carrying blaIMP-4 in nine carbapenem-resistant E. coli isolates showed minimal fitness cost [PMID 41347505](https://pubmed.ncbi.nlm.nih.gov/41347505/). Carriage of an inactivated or inducible Tn1549 had no cost in enterococci when vancomycin induction was absent. Induced or constitutively resistant strains were impaired, so tight regulation of expression removed the cost [PMID 20833818](https://pubmed.ncbi.nlm.nih.gov/20833818/). The cost of phage-defense integron cassettes varied with genetic context and cassette order [PMID 40338999](https://pubmed.ncbi.nlm.nih.gov/40338999/). In contrast, uptake of the Tn7100 integrative conjugative element reduced fitness in Haemophilus influenzae in head-to-head competition [PMID 35935209](https://pubmed.ncbi.nlm.nih.gov/35935209/). Insertion sequences can lower a plasmid's cost by disrupting a gene that is harmful to the host, in experimental evolution of pB1000 in E. coli [PMID 37097157](https://pubmed.ncbi.nlm.nih.gov/37097157/). Reviews state that mobile element acquisition produces a cost that compensatory mutations can ease [PMID 31492517](https://pubmed.ncbi.nlm.nih.gov/31492517/). They also note that the idea that resistance is usually costly may not be as solid as thought, since resistance can enhance in vivo fitness [PMID 27248008](https://pubmed.ncbi.nlm.nih.gov/27248008/).

Two papers relate more directly to the methods. A genome-wide transposon-sequencing analysis of a rifampicin-resistant rpoB H526Y mutant found that some genes compound the cost of resistance and others mitigate it [PMID 34697460](https://pubmed.ncbi.nlm.nih.gov/34697460/). That is a different design from the corpus's knockouts of resistance genes, but it shows how Tn-seq can resolve cost. A CRISPRi-seq study in H. influenzae refined earlier Tn-seq essentiality calls and found growth-medium-dependent fitness costs [PMID 41171899](https://pubmed.ncbi.nlm.nih.gov/41171899/). This is consistent with the hub's caution that transposon essentiality calls are imperfect. It does not test the 4.6% figure for putatively essential AMR genes.

The corpus's main result is a small positive effect of +0.086, the difference between AMR knockout fitness (−0.024) and non-AMR knockout fitness (~−0.11). It is consistent in direction with the literature on low or regulated costs, and it extends that work to environmental organisms. The literature here is almost all on acquired elements in clinical or host-associated bacteria, so it does not settle the hub's caveat that the 37/48 organisms with AMR genes are mostly environmental strains. The Tn7100 result shows that costs can be real for acquired elements in a pathogen, which fits the hub's warning that recently acquired mobile resistance may differ. Nothing in the candidates addresses keyword-based identification or polar effects, so those caveats remain unresolved and are neither supported nor contradicted by this literature.

## Essential genes are censored

Two reports call their essential-gene definition an upper bound. Genes without transposon insertions may lack them because they are short, in low-complexity or AT-rich sequence, or at scaffold edges, not because they are essential. [src: conservation_vs_fitness, essential_genome] Essential genes are also slightly shorter on average, which the authors take as consistent with some insertion bias. [src: conservation_vs_fitness] Essential genes have no viable mutants and so no fitness profiles. They are therefore absent from co-fitness data in the dark gene study and from independent component analysis (ICA) modules. [src: functional_dark_matter, module_conservation]

For antimicrobial resistance (AMR) genes, about 4.6% were absent from the fitness matrices and treated as putatively essential. If these are the most costly AMR genes, the +0.086 cost estimate is a lower bound. This rate is well below the ~14% background essential rate from a prior analysis, which used a different organism set. The report reads this as consistent with resistance genes being more dispensable, and as arguing against strong right-censoring bias. [src: amr_fitness_cost] The two rates come from different organism sets, so this is an interpretation and not a direct test.

## Fitness is not lethality

In Acinetobacter baylyi ADP1, RB-TnSeq (random barcode transposon sequencing) disagrees systematically with knockout experiments (κ<0 at all thresholds). The report attributes this to RB-TnSeq measuring fitness cost, not lethality. It lists 211 KO-essential genes that TnSeq (transposon sequencing) calls dispensable and 293 TnSeq-essential genes that are KO-dispensable. It explains the first set as partial function surviving in transposon-disrupted genes, and the second set as genes that matter for fitness but are not lethal. It concludes that transposon insertion is not gene deletion. Among KO-essential genes, only 7.9% (18/229) are caught by TnSeq at the optimal threshold. The report says this makes the original study's restriction to TnSeq-dispensable genes (n=478) limiting. [src: adp1_triple_essentiality] This is a single-organism result. See [[concepts/transposon-insertion-fitness-versus-gene-deletion-lethality]].

## Polar effects

Insertions can affect downstream genes. This can confound fitness measurements for AMR genes that sit in operons. [src: amr_fitness_cost] A separate report on uncharacterized genes raises the same concern: some strong phenotypes may reflect polar effects and not the function of the dark gene itself. [src: truly_dark_genes]

## Relative fitness and effect size

RB-TnSeq measures fitness relative to the pool average. The +0.086 AMR effect is therefore a difference between AMR knockout fitness (−0.024) and non-AMR knockout fitness (~−0.11). It is not an absolute selection coefficient. [src: amr_fitness_cost] A related null result, the absence of an AMR network-size–fitness-cost correlation, may reflect too little variance in fitness cost across genes. [src: amr_cofitness_networks]

## Keyword-based AMR identification

The cost analysis identifies AMR genes in two tiers. Tier 1 uses bakta_amr, and Tier 2 expands the set by keyword annotation. 86% of AMR genes are Tier 2 matches, which may include non-AMR genes such as general efflux transporters. The tiers show indistinguishable fitness distributions (Tier 1 N=110, Tier 2 N=691; KS p = 0.17), so the expansion does not appear to dilute or bias the signal. [src: amr_fitness_cost] The cost is also tier-independent between bakta_amr and keyword assignments (p=0.26). [src: discoveries] This null result limits the concern about keyword matching, but it does not show that every keyword match is a true resistance gene. [src: amr_fitness_cost]

The Tier 2 product classifier does not handle fosfomycin or tellurite resistance annotations. About 25 genes therefore sit in the "unknown" mechanism category, and they could be reclassified as enzymatic_inactivation and metal_resistance respectively. [src: amr_fitness_cost]

## Organism coverage

Only 37 of 48 Fitness Browser organisms had AMR genes, and these are predominantly environmental strains. The fitness analysis therefore does not capture the cost of recently acquired mobile resistance in pathogens. Intrinsic resistance predominates in these isolates, so costs in clinical pathogens may differ substantially. [src: amr_pangenome_atlas] A separate report finds that host-associated species carry more AMR genes per genome than terrestrial or aquatic species, under both classification schemes it used (Kruskal-Wallis, p < 0.05). [src: amr_strain_variation]

## Open Directions

- Re-estimate the AMR cost bound by imputing a cost for the ~4.6% of AMR genes absent from fitness matrices. For example, use insertion-density or gene-length models to test whether they are the costliest genes (gap: censoring).
- Compare transposon fitness with clean deletion fitness for a set of AMR genes in one organism, as was done for ADP1 essentiality, to test whether partial-function insertions mask costs.
- Use operon maps to separate AMR genes inside operons from those outside them, then compare their fitness effects to estimate polar-effect bias.
- Manually curate a sample of Tier 2 keyword matches, including efflux transporters, and add fosfomycin and tellurite rules. Then check whether the cost estimate holds on curated genes only.
- Extend fitness measurements to host-associated or clinical isolates, or at least test mobile-element AMR genes separately, to address the environmental-strain bias.
