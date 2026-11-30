---
type: "Concept"
description: "Whether plant-associated genomes cluster in core-phylogeny subclades within species and segregate by plant host, including the genome-ID linkage failure and limited tree coverage."
sources: ["summaries/ecotype_functional_differentiation__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md"]
---
# Within-species subclade segregation of plant association and host specialization

This page asks whether plant-associated genomes cluster in core-phylogeny subclades within a species, and whether those subclades follow plant host. The main evidence is the plant_microbiome_ecotypes report. It finds weak support: 5 of 17 testable species (29%), concentrated in Xanthomonas and Pseudomonas. Coverage is a hard limit, because 47 of 65 candidate species have no tree data. [src: plant_microbiome_ecotypes]

## Literature Context

The candidate papers give indirect context for the hub's question: whether host specialization tracks core phylogeny or is carried by accessory material. A comparative genomics study of 151 plant-associated bacteria found no common genetic basis for beneficial effects. Each of five beneficial groups shared specific gene sets, and the study reported putative host-specificity genes, mostly transcription factors, enzymes, transporters and chemotaxis regulators [PMID 30047115](https://pubmed.ncbi.nlm.nih.gov/30047115/). In *Fusarium oxysporum*, host-specific pathogenicity is determined by supernumerary chromosomes. These can transfer horizontally between lineages, which explains why the pathogenicity is polyphyletic while the core genome stays conserved [PMID 29153400](https://pubmed.ncbi.nlm.nih.gov/29153400/). In lagriamide-producing *Burkholderia* symbionts of Lagriinae beetles, the authors found no host-symbiont co-diversification and no monophyly of the symbionts. They inferred a single ancestral acquisition of the gene cluster followed by at least four independent symbiont acquisitions [PMID 39441990](https://pubmed.ncbi.nlm.nih.gov/39441990/). A clade of plant-associated relatives in that study kept large genomes and secondarily lost the cluster. Population genomics of *Macrophomina* (463 isolates) found that strawberry-pathogenic isolates fell in a single lineage. It also found associations between soybean isolation and specific population clusters, so specialization can occur within one species that has both specialist and generalist populations [PMID 40555251](https://pubmed.ncbi.nlm.nih.gov/40555251/). An *Alternaria linariae* genome from a single strain reported 221 candidate effector genes and some unique effectors. The authors suggest these may help the fungus colonize tomato, but this is a hypothesis for further investigation, not an established link to host specificity [PMID 40624476](https://pubmed.ncbi.nlm.nih.gov/40624476/).

The corpus finding is that 5 of 17 testable species show plant-association subclade clustering. Two Xanthomonas species also segregate by host: *X. campestris* with Brassica and *X. vasicola* with *Zea mays*. This is consistent with the picture above. Host-related traits can be structured within a species, as in *Macrophomina*, but accessory or horizontally mobile elements are a plausible driver, as in *Fusarium* and the *Burkholderia* symbionts. The corpus's weak, genus-concentrated support, and its interpretation that accessory cassettes stratify onto core subclades in Xanthomonas, fit this mixed pattern. None of these papers tests the same subclade-by-host question in bacterial pangenomes. The broader corpus result is therefore best described as extending the literature, not confirming it directly. The 151-genome study used cross-species comparisons, not within-species subclade tests. The fungal and symbiont examples are different kingdoms or lifestyles, so they are analogies only.

The corpus's genome-ID linkage failure and its tree-coverage limit (18 of 65 species) have no counterpart in these papers, so they are novel, methodological points. The corpus's call for accessory-gene profiling is consistent with the horizontal-transfer emphasis in the *Fusarium* review [PMID 29153400](https://pubmed.ncbi.nlm.nih.gov/29153400/).

## A null result that was a linkage failure

The first pass reported no segregation (0/5 species). The cause was an identifier mismatch. The table phylogenetic_tree_distance_pairs stores bare NCBI accessions (GCA_, GCF_), while genome_environment.csv uses GTDB prefixes (GB_GCA_, RS_GCF_). All 5 species had 0 testable enrichments, because the plant-associated subset dropped to zero. [src: plant_microbiome_ecotypes] See [[concepts/join-key-validity-and-identifier-format-mismatches]].

The fix prepended GB_ to GCA_ accessions and RS_ to GCF_ accessions. It gave 100% overlap (1306/1306 genomes) and recovered 599 plant-associated genomes. The report also judged that the original 5 species, chosen by genome count, were too few for honest conclusions. The early subset included X. euvesicatoria (332 genomes, 169 plant-associated, 3 subclades), S. meliloti (241 genomes, 191, 2 subclades) and P. amygdali (239 genomes, 32, 3 subclades). [src: plant_microbiome_ecotypes]

## Species with segregation

The Phase 2b scan resolved the linkage and ran the 18 species that have tree data. Of these, 17 were testable, and 5 passed Bonferroni-corrected Fisher's exact test. Three of the 5 also satisfy Cochran's rule for chi² and are the most robust: X. vasicola, P. avellanae and X. campestris. [src: plant_microbiome_ecotypes]

- Xanthomonas vasicola: N = 101, 30 plant genomes, best subclade 71% plant, Fisher p = 1.6×10⁻⁴, BH-FDR (Benjamini-Hochberg false discovery rate) q = 0.0013. [src: plant_microbiome_ecotypes]
- Agrobacterium pusense: N = 80, 13 plant genomes, best subclade 100% plant, Fisher p = 4.5×10⁻⁴, BH-FDR q = 0.0026. Small cells restrict testing to Fisher's exact. [src: plant_microbiome_ecotypes]
- Pseudomonas_E avellanae: N = 319, 68 plant genomes, best subclade 31% plant, Fisher p = 7.3×10⁻⁴, BH-FDR q = 0.0031. [src: plant_microbiome_ecotypes]
- X. campestris: Fisher p = 1.0×10⁻³. [src: plant_microbiome_ecotypes]

The pattern is concentrated in Xanthomonas and Pseudomonas, genera known for pathovar-level host specialization, plus Mesorhizobium and Agrobacterium. [src: plant_microbiome_ecotypes]

## Host specialization

Host extraction identified 1,307 species with plant host assignments across 19 testable hosts (at least 10 species each). The most common hosts were rice (Oryza sativa, 286 species), Arabidopsis thaliana (184), wheat (122) and maize (98). [src: plant_microbiome_ecotypes]

Nine species had enough host annotation for a subclade × host test (at least 5 host-annotated genomes, at least 2 hosts, at least 2 subclades). Two passed both within-species and across-species Bonferroni. [src: plant_microbiome_ecotypes]

- X. campestris segregates to Brassica hosts: 46/47 genomes in subclade 2 are on Brassica, p = 2.7×10⁻¹² raw and 3.3×10⁻¹¹ after Bonferroni. [src: plant_microbiome_ecotypes] The H6 subclade × host scan identified this as a canonical pathovar-host segregation. [src: plant_microbiome_ecotypes]
- X. vasicola segregates to Zea mays: 47/52 genomes in subclade 0, p = 1.4×10⁻¹¹ raw and 1.7×10⁻¹⁰ after Bonferroni. [src: plant_microbiome_ecotypes]
- Ralstonia solanacearum passes BH-FDR but not across-species Bonferroni. [src: plant_microbiome_ecotypes]

Xanthomonas is the only dossier genus with both subclade and host segregation. In the genus dossier, Xanthomonas has 12 plant-associated species. Pseudomonas_E has 82, with P. avellanae as its H7-significant species and no H6-significant species–host pair listed. [src: plant_microbiome_ecotypes]

## Interpretation

Plant adaptation is read as mostly accessory-driven. In specific genera, notably Xanthomonas, accessory cassettes have stratified onto core subclades. This fits Melnyk et al. (2019), who found Pseudomonas plant-lifestyle transitions driven by convergent gain or loss of accessory islands, not core phylogeny. The report therefore says strain-level prediction needs accessory genome profiling, not core phylotyping. [src: plant_microbiome_ecotypes] The broader context is in [[concepts/phylogenetic-structure-versus-ecological-adaptation-in-gene-content-patterns]]. Gene-content ecotypes in general may reflect within-species phylogenetic substructure rather than ecology. [src: ecotype_functional_differentiation]

## Limited tree coverage

Only 18 of 65 plant-associated species with at least 20 genomes (28%) have distance data in [[entities/kbase-ke-pangenome]] table phylogenetic_tree_distance_pairs. The other 47 are missing, including Bradyrhizobium japonicum, B. diazoefficiens, Mesorhizobium ciceri, Sinorhizobium medicae, Burkholderia glumae, Methylobacterium extorquens, Streptomyces scabiei, Xylella taiwanensis and Clavibacter michiganensis. The report calls this a database limitation, not a methodology issue, and says it bounds power regardless of method. The true effect across all 65 species cannot be estimated until the GTDB tree is more complete. [src: plant_microbiome_ecotypes]

The current subclade method is core-phylogeny-based. Accessory-gene presence/absence profiling as an alternative subclade definition remains outstanding, as do gene-content trees versus species trees to find incongruences driven by horizontal gene transfer. [src: plant_microbiome_ecotypes]

## Tensions

- The report's text states a null H7 result consistent with Melnyk et al.. [src: plant_microbiome_ecotypes] After the ID fix it reports weak support in 5/17 species. [src: plant_microbiome_ecotypes]
- A related analysis of 108 species found 40 (37%) with isolation-source-associated GC variation after controlling for ANI clusters. [src: gc_ecotype_ecology] That control differs from the core-tree subclade test used here.

## Open Directions

- Rerun the subclade scan for the 47 uncovered species once tree data are populated, to close the coverage gap.
- Define subclades by accessory-gene presence/absence and compare them with core-phylogeny subclades.
- Compare gene-content trees with species trees to find incongruences driven by horizontal gene transfer.
- Add host annotation to more species so more than 9 can be tested for subclade × host segregation.
