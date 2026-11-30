---
type: "Concept"
description: "How widely dark gene families are distributed across species and phyla, how coarse breadth classes fail to discriminate, and how full-pangenome orthologous-group counts and conservation tiers change prioritization."
sources: ["summaries/adp1_deletion_phenotypes__REPORT.md", "summaries/alphafold_msa_annotation__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/discoveries.md", "summaries/functional_dark_matter__REPORT.md", "summaries/metal_cross_resistance__REPORT.md", "summaries/metal_fitness_atlas__REPORT.md", "summaries/module_conservation__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/snipe_defense_system__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Phylogenetic breadth and pangenome conservation of dark genes

Dark gene families are broadly distributed across bacteria, but a coarse breadth class cannot show this. In the functional_dark_matter report, 99.9% of dark gene clusters fall into one "universal" class. A full-pangenome count across 27,690 species separates them much more finely. More than half of dark ortholog groups (OGs) are kingdom-level. [src: functional_dark_matter] The truly_dark_genes report adds that truly dark genes are less widely conserved than annotation-lag genes. [src: truly_dark_genes] Most evidence comes from one report, with other reports adding context.

## Literature Context

The candidate papers give only indirect context for how widely unannotated genes are distributed. A survey of 532 sequenced genomes (491 bacterial and 41 archaeal strains) extracted 180,879 mini-proteins of no more than 100 amino acids [PMID 19107199](https://pubmed.ncbi.nlm.nih.gov/19107199/). It reports two separate statistics. The majority are species-specific, averaging 58.79% among six representative phyla. Also, 70.03% across all strains are hypothetical proteins. The authors add that a fraction of highly conserved hypothetical proteins may play crucial roles. They do not say how many such proteins there are, and they do not link the hypothetical class to the species-specific class [PMID 19107199](https://pubmed.ncbi.nlm.nih.gov/19107199/). The study covers small proteins only.

A pan-genome study of 34 Lactobacillus paracasei strains found over 4200 ortholog groups in the pan-genome, of which about 1800 make up the conserved core. The variable genome (the variome) consists mainly of hypothetical proteins, phages, plasmids, transposon/conjugative elements and several known functions [PMID 23894338](https://pubmed.ncbi.nlm.nih.gov/23894338/). This is a single species, so it shows that unannotated content can sit in the variable fraction of one pan-genome. It does not show that the pattern holds across the literature. Two further papers show patchy or localized distributions. Bacterial annexin homologues occur in only seventeen bacterial species, with an anomalous phylogenetic distribution that the authors explain by massive gene loss or very divergent evolution. They state that current evidence does not settle the origin of these genes [PMID 24454864](https://pubmed.ncbi.nlm.nih.gov/24454864/). Acidobacterial metagenomic fosmid inserts (17 positive clones) from subdivision 6 shared a syntenic region containing conserved hypothetical proteins. The significance of that region is unknown [PMID 20729323](https://pubmed.ncbi.nlm.nih.gov/20729323/).

Against this background, the corpus findings are partly consistent with the literature and partly an extension of it. The truly_dark_genes comparison fits the picture of narrow distribution. Truly dark genes have a median ortholog breadth of 1 organism versus 4, and a core genome fraction of 43.1% versus 72.7%. This resembles the species-restricted and variable content in [PMID 19107199](https://pubmed.ncbi.nlm.nih.gov/19107199/) and [PMID 23894338](https://pubmed.ncbi.nlm.nih.gov/23894338/). That resemblance is qualitative, because those papers use different populations and methods.

The functional_dark_matter result is the main extension. Over half of dark ortholog groups span multiple phyla, and 55.9% fall in the kingdom tier. Species counts range from 1 to 27,482 across the full pangenome of 27,690 species. Top families such as COG0468, COG0443 and COG0491 are in kingdom-tier true knowledge gaps. These results go beyond the mini-protein survey, which only notes that some conserved hypothetical proteins may matter [PMID 19107199](https://pubmed.ncbi.nlm.nih.gov/19107199/). They quantify broadly conserved dark families at a scale the candidate papers do not reach. They also do not contradict the species-specific dark fraction. The two populations are different, and the candidate papers do not test the corpus's tier scheme, so its tier distribution and prioritization are novel relative to this evidence.

## Why coarse breadth classes fail

The eggNOG breadth class used in NB05's s_pangenome score does not discriminate, because 99.9% of dark gene clusters (30,721 of 30,756) map to "universal" root-level OGs and get identical conservation scores. The report adds that the sparse 48-organism Fitness Browser (FB) sampling, with 37 of 48 organisms Proteobacteria, also fails to separate conservation patterns. [src: functional_dark_matter] See [[entities/eggnog-orthologous-groups]].

A species-count metric counts the pangenome species that share a root OG. In the FB-only analysis it gave 1 to 33 species per OG (median=1, mean=2.2). The report states that mapping 30,756 gene clusters to taxonomy showed species count (1–33) to be finer than the universal/clade-restricted classification. [src: functional_dark_matter]

Replacing the binary breadth term with `min(n_species / 20, 1.0) × 0.5` gave rankings highly correlated with the original (Spearman ρ = 0.982). The top lists still differed: top-50 overlap was 62% and top-100 overlap was 58%. [src: functional_dark_matter]

## Breadth across the full pangenome

The report maps 30,756 dark gene clusters across 27,690 species. NB11b queried the full 27,690-species GTDB r214 pangenome. It exploded eggNOG_OGs annotations across 93.5M gene clusters and matched 11,774 dark gene root OGs. This replaces the FB-only view. Species counts now range from 1 to 27,482 (median 135, mean 2,128), and phylum counts range from 1 to 142. The report states this replaces the earlier 1-to-33 range. [src: functional_dark_matter] The discoveries digest repeats the range and median. [src: discoveries]

Propagating root_og assignments within 48-organism ortholog groups recovered 5,206 more dark genes (9.1%). Together with the full-pangenome query, this raised pangenome conservation coverage from 32,791 (57.5%) to 37,997 (66.6%) dark genes. Separately, 39,532 of 57,011 dark genes (69.3%) have pangenome links through the conservation_vs_fitness project. [src: functional_dark_matter] See [[concepts/linking-fitness-assay-genes-to-pangenome-clusters]].

Dark gene clusters include clade-restricted families (single phylum) and widespread ones (3+ phyla). The report reads broad conservation as likely fundamental and clade-restricted as likely niche-specific. [src: functional_dark_matter]

### Truly dark versus annotation-lag genes

Truly dark genes are narrower and less core than annotation-lag genes, in the truly_dark_genes report. They have orthologs in 29.3% of cases versus 63.7% for annotation-lag genes (OR = 0.236, p < 1e-100). The report puts this as 4.2× less likely to have cross-organism orthologs. Median ortholog breadth is 1 organism for truly dark genes versus 4 for annotation-lag genes (d = −1.072, p < 1e-100). Core genome fraction is 43.1% versus 72.7% (OR = 0.284, p < 1e-100). [src: truly_dark_genes] These figures come from a different report and gene set than the functional_dark_matter OG tiers, so they are not directly comparable to them.

### Taxonomic tiers

The 11,774 root OGs fall into 8 tiers by the narrowest rank containing all member species: kingdom 55.9%, class 11.0%, family 10.5%, genus 6.9%, mobile 6.5%, phylum 4.8%, order 3.9% and species 0.5%. [src: functional_dark_matter] The discoveries digest repeats the 55.9% kingdom-level figure. [src: discoveries] Mobile elements are detected by phylogenetic patchiness, meaning presence in distant phyla but few species per phylum. [src: functional_dark_matter] See [[concepts/horizontal-gene-transfer-and-mobile-elements-as-a-source-of-novel-and-dark-genes]].

At gene level, among 57,011 dark genes including 19,014 FB-only fallback assignments, the tiers are kingdom 51.4%, species 29.8%, genus 6.2%, class 4.0%, family 3.5%, mobile 1.9%, phylum 1.9% and order 1.3%. [src: functional_dark_matter]

The report concludes that over half of dark OGs are pan-bacterial. It reads this as a fundamental limitation in understanding conserved biology, not a minor annotation gap. [src: functional_dark_matter]

The report supplies `data/og_pangenome_distribution.tsv`, with per-OG counts for 11,774 rows. [src: functional_dark_matter]

## Prioritization by conservation and ignorance

The importance score is (tier-adjusted conservation + log₂-scaled species fraction) × an ignorance multiplier. It ranks all 11,774 dark OGs. Hypothesis status is a second axis. Strong testable hypotheses are 6.0%, weak leads 52.5% and true knowledge gaps 41.5% (zero functional evidence). Widespread families are the report's highest-priority unknowns. [src: functional_dark_matter]

Kingdom-level true knowledge gaps rank highest, and species-specific strong hypotheses rank lowest. [src: functional_dark_matter] The top entries are listed below.

- COG0468 is a true knowledge gap in 27,427 species and 142 phyla. [src: functional_dark_matter] Route B ranks it first, with importance 23.9. [src: functional_dark_matter]
- COG0443 is a true knowledge gap in 27,279 species. [src: functional_dark_matter] It is ranked second, with importance 23.9 and 142 phyla. [src: functional_dark_matter]
- COG0172 is a weak lead in 27,431 species. [src: functional_dark_matter]
- COG0491 is ranked third, with importance 23.9, 27,393 species and 142 phyla, and zero evidence across all inference layers. [src: functional_dark_matter]

The discoveries digest names COG0468, COG0443 and COG0491 as present in virtually all sequenced bacterial genomes with zero functional evidence. [src: discoveries]

The report suggests these genes are invisible to Route A because they may be essential under all conditions. That would give them no differential fitness signal. [src: functional_dark_matter] This is a suggestion, not a tested result.

Among the most widespread top-500 clusters (present in 15+ pangenome species), common domains are TauE (sulfonate export, 7 clusters), DUF444 and Cu-oxidase_4 (5 clusters each), EamA (4 clusters, including the #1 candidate), and DUF484/DUF971/DUF934 (3+ clusters each). [src: functional_dark_matter]

## Related conservation patterns in other reports

- Among 2,891 ortholog groups with metal phenotypes, 1,182 are conserved across ≥2 organisms [src: metal_fitness_atlas] and 601 across ≥3 organisms. [src: metal_fitness_atlas]
- General-stress genes are the most pangenome-conserved tier, metal-shared genes are intermediate and metal-specific genes are least conserved. [src: metal_cross_resistance]
- In Acinetobacter baylyi ADP1, the 272 missing dispensable genes are significantly less conserved across Acinetobacter species. [src: adp1_deletion_phenotypes]
- Orphan genes with no ortholog group make up 44.5% of costly+dispensable genes, against 13.1% of costly+conserved genes. [src: costly_dispensable_genes]
- A null result: family breadth does not correlate with conservation (rho=-0.01). The report suggests conservation is a property of individual genes, not of the cross-organism scope of their regulatory module. [src: module_conservation]
- The module_conservation report finds module families are nearly all core regardless of how many organisms they span. [src: module_conservation] The pathway_capability_dependency report cites it as showing that module family breadth does not predict conservation. [src: pathway_capability_dependency]
- The snipe_defense_system survey detected the SNIPE domain DUF4041 in 4,572 gene clusters across 1,696 species spanning 33 bacterial and archaeal phyla. [src: snipe_defense_system]
- The alphafold_msa_annotation census covers 14,768 species clades. [src: alphafold_msa_annotation] Its paradox proteins are core genes present in the majority of genomes in each clade, which the report interprets as strong purifying selection and likely important function. [src: alphafold_msa_annotation]
- That report proposes mapping its 415K bacterial paradox clusters onto the GTDB phylogeny to find the phyla and families with the highest densities of conserved-yet-novel proteins. [src: alphafold_msa_annotation]

## Open Directions

- Map the 415K paradox clusters onto the GTDB phylogeny to find the phyla and families with the most conserved-yet-novel proteins.
- Test whether the top kingdom-level true knowledge gaps (COG0468, COG0443, COG0491) are essential under all conditions, to check the untested suggestion that essentiality hides them from Route A.
- Compare the top-50 and top-100 lists from the species-count ranking and the original ranking, to see which genes drop out.
- Check whether the larger species-tier share by gene than by OG comes from the FB-only fallback assignments, by recounting tiers without those 19,014 genes.
- Intersect the widespread domain families with the metal-conservation tiers, to test whether pangenome breadth tracks fitness pleiotropy.
- Place truly dark genes into the full-pangenome OG tiers, to test whether their lower core fraction matches the kingdom-level share seen for dark OGs.
