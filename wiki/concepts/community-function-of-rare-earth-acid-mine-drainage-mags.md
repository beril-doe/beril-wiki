---
type: "Concept"
description: "Taxonomy and stress-response gene content of metagenome-assembled genomes from REE-impacted acid mine drainage and their lack of methylotrophy markers."
sources: ["summaries/gene_copy_number_variation__REPORT.md", "summaries/lanthanide_methylotrophy_atlas__REPORT.md", "summaries/oak_ridge_cultivation_gap__REPORT.md"]
---
# Community function of rare-earth acid mine drainage MAGs

The 37 metagenome-assembled genomes (MAGs) from rare-earth-element acid mine drainage (REE-AMD) water are taxonomically diverse. Acidophilic, metal-tolerant lineages lead the community. Their gene content shows a high prevalence of stress-response products, and few of them carry methylotrophy markers. The evidence comes from one report, on a small, single-bioproject, descriptive-only collection. [src: lanthanide_methylotrophy_atlas]

## Literature Context

Two candidate papers describe acid mine drainage (AMD) microbiology, and both bear on the stress-response theme of this page. [PMID 25764459](https://pubmed.ncbi.nlm.nih.gov/25764459/) reports metagenomes from a low-temperature (6-10°C) AMD stream biofilm at pH 2.5-2.7 in the Kristineberg mine, northern Sweden. The community had low diversity and was dominated by organisms similar to Acidithiobacillus ferrivorans. Its metagenomes carried genes predicted to encode pH homeostasis and metal resistance, together with cold-adaptation functions. They also indicated a primarily autotrophic lifestyle driven by the oxidation of ferrous iron and inorganic sulfur compounds, plus nitrogen fixation capacity. These are predictions from metagenome sequence, not measured activities.

[PMID 24801164](https://pubmed.ncbi.nlm.nih.gov/24801164/) took a functional metagenomic approach to the Tinto River, a natural AMD environment, and screened for arsenic resistance. Thirteen functionally active genes were identified. They fell into transport, stress response, DNA damage repair, phospholipid biosynthesis, amino acid biosynthesis and RNA-modifying enzymes. Most (11) encoded proteins not previously linked to heavy-metal resistance, or hypothetical or unknown proteins. The ClpB chaperone and the RNA-modifying enzymes increased cell survival under heat shock, acid pH and UV radiation. These assays were done in Escherichia coli, so they show what the genes can do in a heterologous host. They do not show that the same functions confer resistance within the native AMD community.

The corpus's REE-AMD MAG characterization is consistent with this picture in a qualitative way. The hub reports that the 37 MAGs are led by acidophilic, metal-tolerant lineages such as Acidocella, Acidiphilium, Thiomonas and Metallibacterium. It also reports widespread DNA-repair genes (RecN in 33 MAGs, RadA in 32), acid-resistance genes (FtsH zinc metalloprotease in 31) and MerR-family regulators (30). This agrees with the Kristineberg finding that AMD metagenomes encode pH-homeostasis and metal-resistance functions [PMID 25764459](https://pubmed.ncbi.nlm.nih.gov/25764459/). It also agrees with the Tinto River finding that stress-response and DNA-repair categories feature among genes tied to resistance phenotypes [PMID 24801164](https://pubmed.ncbi.nlm.nih.gov/24801164/). The corpus infers function only from gene presence, which is the same limit as in the Kristineberg predictions.

The corpus's central claims about methylotrophy have no counterpart in these candidates. Neither paper examines xoxF, lanmodulin or REE-driven methanol oxidation. The reported scarcity of methylotrophy markers (xoxF in only 4/37 MAGs, and 0/37 for bakta-validated lanmodulin and xoxJ) is therefore novel relative to these two papers. It can be neither supported nor contradicted by them. The same applies to the uncharacterised f__REEB76 clade. The corpus evidence also remains descriptive, from a single bioproject with n=37, and the two literature papers come from different sites, with different metal chemistry and a different temperature regime. Any comparison should be read as thematic rather than quantitative.

## Taxonomy

The MAGs come from samples tagged "rare earth elements-acid mine drainage (REEs-AMD) contaminated river water" (BioSamples SAMN16745347-..., MIMAG.water.6.0 package). They are taxonomically diverse and not dominated by canonical methylotrophs. [src: lanthanide_methylotrophy_atlas]

Acidophilic and metal-tolerant lineages lead the community. These are Acidocella, Acidiphilium, Thiomonas and Metallibacterium. Other members are several Burkholderiaceae_A/_B genera (Limnohabitans, Rhodoferax_A, Trinickia and others), Chitinophagaceae, Acidimicrobiia, Chloroflexota and Cyanobacteriota. [src: lanthanide_methylotrophy_atlas]

The set also includes the previously uncharacterised clade f__REEB76 / g__REEB76, which was discovered from these samples and named accordingly. The report proposes studying its phylogenomic placement, predicted metabolism and any xoxF or lanmodulin presence. [src: lanthanide_methylotrophy_atlas]

## Stress-response gene content

The report reads the functional signature as a textbook acid-mine-drainage stress profile. Counts below are the number of the 37 MAGs in which each bakta product appears. [src: lanthanide_methylotrophy_atlas]

| Category | Bakta product | MAGs (of 37) |
|---|---|---|
| DNA repair | RecN | 33 [src: lanthanide_methylotrophy_atlas] |
| DNA repair | RadA | 32 [src: lanthanide_methylotrophy_atlas] |
| DNA repair | RecO | 31 [src: lanthanide_methylotrophy_atlas] |
| DNA repair | RecA | 28 [src: lanthanide_methylotrophy_atlas] |
| DNA repair | RadC | 24 [src: lanthanide_methylotrophy_atlas] |
| Acid resistance | FtsH zinc metalloprotease | 31 [src: lanthanide_methylotrophy_atlas] |
| Acid resistance | proton-translocating NAD(P)+ transhydrogenase | 27 [src: lanthanide_methylotrophy_atlas] |
| Heavy-metal response | MerR-family regulators | 30 [src: lanthanide_methylotrophy_atlas] |
| Oxidative stress | thioredoxin reductase | 25 [src: lanthanide_methylotrophy_atlas] |
| Oxidative stress | glutathione peroxidase | 24 [src: lanthanide_methylotrophy_atlas] |

## Lack of methylotrophy markers

Only 4/37 REE-AMD MAGs carry any xoxF. None of the 37 carries bakta-validated lanmodulin. None carries bakta-validated xoxJ. [src: lanthanide_methylotrophy_atlas]

The report concludes that in real REE-rich acidic mine drainage the dominant biology is acid-stress and metal-resistance defense, not methanol oxidation. Methylotrophs are present but rare. This complicates the narrative that REE-impacted environments are full of REE-utilising microbes. The report calls the profile consistent with a hostile, carbon-poor, low-pH water that selects for chemolithotrophic acidophiles. [src: lanthanide_methylotrophy_atlas] See [[concepts/environmental-association-of-lanthanide-dependent-methanol-oxidation-genes]] and [[summaries/lanthanide_methylotrophy_atlas__REPORT]].

## Caveats

The anchor is small (n=37), comes from a single bioproject and is descriptive only. Inferential claims about REE-impacted environments need a larger and more independent collection. [src: lanthanide_methylotrophy_atlas]

Fragmented MAGs can split a paralog family across contigs, which inflates multi-copy counts, or merge paralogs, which deflates them. Contig artifacts enter per-cluster-per-genome metrics linearly. [src: gene_copy_number_variation] The report on cultured-versus-MAG comparisons attributes much of the functional asymmetry to genome-size disparity rather than specific functional selection. It says this is driven substantially by MAG taxonomic composition. [src: oak_ridge_cultivation_gap] See [[concepts/genome-size-and-taxonomic-composition-confounding-of-cultured-versus-mag-functional-comparisons]].

## Open Directions

- Assemble a larger, independent set of REE-impacted metagenomes, to test whether the stress-dominated, methylotroph-poor profile holds beyond one bioproject.
- Place f__REEB76 phylogenomically and predict its metabolism. Search it for xoxF and lanmodulin.
- Compare the stress-gene prevalences with non-REE acid mine drainage and other MAG sets, controlling for genome size and taxonomy, to see whether the profile is specific to REE.
