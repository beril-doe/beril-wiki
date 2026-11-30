---
type: "Concept"
description: "Whether completeness of tryptophan (and tyrosine) biosynthesis predicts carriage of the auxin-synthesis gene ipdC, including soil-versus-non-soil stratification and confounding by general metabolic capacity."
sources: ["summaries/discoveries.md", "summaries/metabolic_capability_dependency__REPORT.md", "summaries/pathway_capability_dependency__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md"]
---
# Aromatic amino acid biosynthesis and auxin pathway gene coupling

Across 11,272 species, complete tryptophan biosynthesis predicts carriage of the auxin-synthesis gene ipdC, but the signal is probably not specific to aromatic amino acids. A tyrosine negative control gave a similar effect, and the soil stratum shows a reversal that the report itself calls hypothesis-generating. The evidence comes from one project (pgp_pangenome_ecology), restated in the discoveries digest. [src: pgp_pangenome_ecology, discoveries]

## Literature Context

The candidate papers establish that ipdC encodes indole-3-pyruvate decarboxylase, the key step of the tryptophan-dependent indole-3-pyruvate (IPyA) route to indole-3-acetic acid (IAA). In Azospirillum, ipdC is crucial to overall IAA biosynthesis, although a tryptophan-independent pathway also exists [PMID 10978548](https://pubmed.ncbi.nlm.nih.gov/10978548/). In *Bacillus thuringiensis* RZ2MS9, knocking out ipdC with CRISPR-Cas9 cut IAA synthesis in the presence of tryptophan by 57% and reduced maize growth promotion. This is a single-strain result [PMID 36242861](https://pubmed.ncbi.nlm.nih.gov/36242861/). Tryptophan-dependent IAA synthesis is also not confined to ipdC. A genomic analysis of about 7282 prokaryotic genomes found that 82.2% were potentially capable of synthesizing IAA from tryptophan or intermediates. Many genomes carried several pathways at once, and rhizobacteria mainly used the indole-3-acetamide and tryptamine routes [PMID 30974826](https://pubmed.ncbi.nlm.nih.gov/30974826/). *Variovorax* makes IAA from indole-3-acetonitrile rather than tryptophan [PMID 29884755](https://pubmed.ncbi.nlm.nih.gov/29884755/). These pathway-level findings mean that ipdC carriage is only one route to IAA.

The regulatory literature links ipdC to aromatic amino acids. In *Enterobacter cloacae* UW5, TyrR directly induces ipdC. Expression rises in response to tryptophan, phenylalanine and tyrosine [PMID 18757531](https://pubmed.ncbi.nlm.nih.gov/18757531/). Later work showed that TyrR binds the akr-ipdC intergenic region. ipdC induction was strongest with phenylalanine and weaker with tryptophan and tyrosine [PMID 25811953](https://pubmed.ncbi.nlm.nih.gov/25811953/). That work was done in *E. cloacae* UW5 only. Rhizosphere tryptophan supply also matters. In a cucumber system, *Bacillus amyloliquefaciens* SQR9 colonization increased root tryptophan secretion three- to fourfold, and that tryptophan was sufficient to raise bacterial IAA production [PMID 26808445](https://pubmed.ncbi.nlm.nih.gov/26808445/). In *Azospirillum brasilense*, an ipdC mutant had a reduced growth rate and altered physiology, and the authors suggest IAA protects against indole-derivative stress [PMID 40130845](https://pubmed.ncbi.nlm.nih.gov/40130845/).

The corpus's overall trp–ipdC association (OR = 2.81) is consistent with the tryptophan-dependence of the IPyA pathway [PMID 36242861](https://pubmed.ncbi.nlm.nih.gov/36242861/). Its tyrosine result (OR = 3.62), which failed as a negative control, is also consistent with TyrR regulation by all three aromatic amino acids [PMID 18757531](https://pubmed.ncbi.nlm.nih.gov/18757531/). It does not extend the TyrR finding itself. TyrR was not measured and regulation was not tested across species. TyrR is documented directly only in *E. cloacae* UW5 [PMID 25811953](https://pubmed.ncbi.nlm.nih.gov/25811953/). The survey result is a species-level association that fits that mechanism. The hub also names general metabolic capacity as an untested confound, so the TyrR reading stays a hypothesis.

The soil reversal (OR = 0.30, p = 0.02, few ipdC-positive species) is hypothesis-generating. The root-exudate explanation is plausible given that colonizing bacteria can raise root tryptophan secretion [PMID 26808445](https://pubmed.ncbi.nlm.nih.gov/26808445/). That evidence comes from one cucumber–Bacillus system and does not test the survey pattern. The candidate papers contain no survey-scale soil-stratified test of this coupling, so the reversal is novel relative to them. The 214 ipdC-positive species also reflect annotation-based detection, and ipdC-independent routes [PMID 30974826](https://pubmed.ncbi.nlm.nih.gov/30974826/) could blur the signal.

## Overall association

Species with complete tryptophan biosynthesis (GapMind score ≥ 0.9) carried ipdC at 2.5%, against 0.9% in incomplete species (Fisher OR = 2.81, p = 6.3e-10). OR means odds ratio. In Model 1, a logistic model with tryptophan only, the OR was 2.81 (95% CI 1.97–4.01, p = 1.4e-08, n = 11,272). Model 2 added a soil covariate and kept the positive effect (OR_trp = 2.87, p = 7.0e-09). A phylum-plus-soil Model 3 failed. ipdC is rare (214 species, 1.9%), and this caused quasi-complete separation. The conclusions therefore rest on Models 1 and 2. [src: pgp_pangenome_ecology]

## Soil versus non-soil stratification

The positive coupling is confined to non-soil species. In non-soil species (n = 10,233) the association holds strongly (OR = 3.56, p = 7.7e-13). In soil/rhizosphere species (n = 1,039) it reverses (OR = 0.30, p = 0.02), so tryptophan-complete soil species are less likely to carry ipdC. The report concludes that autonomous tryptophan biosynthesis does not predict ipdC prevalence within soil species. [src: pgp_pangenome_ecology]

The report's explanation is a hypothesis. Soil plant-growth-promoting bacteria (PGPB) may take tryptophan from root exudates. That would relax selection to keep their own biosynthesis, while ipdC is retained to make auxin (IAA) from plant-supplied substrate. [src: pgp_pangenome_ecology, discoveries] The report calls this consistent with soil PGPB obtaining aromatic amino acids from exudates instead of making them de novo. [src: pgp_pangenome_ecology] Compare [[concepts/black-queen-dynamics-in-amino-acid-biosynthesis]].

Two limits apply to the reversal. Only 214/11,272 species (1.9%) carry ipdC, which limits power in the stratified analysis. The report says the reversal (OR = 0.30, p = 0.02) is hypothesis-generating, not conclusive. [src: pgp_pangenome_ecology]

## Tyrosine control and a proposed mechanism

The tyrosine pathway was meant as a negative control. It also predicted ipdC at a similar effect size (OR = 3.62, p = 2.3e-11), so the control failed. The report reads this as mechanistically interpretable. It says ipdC in Enterobacter cloacae and related species is regulated by TyrR, a transcription factor activated by tryptophan, phenylalanine and tyrosine (Ryu & Patten 2008, PMID 18757531). On this view, species with complete aromatic pathways are more likely to keep the full TyrR circuit, and so ipdC. The report adds that species without complete pathways are unlikely to make IAA even when ipdC is present. [src: pgp_pangenome_ecology] This mechanism is proposed, not tested. See [[entities/tyrosine-biosynthesis]].

## Confounding by general metabolic capacity

The tryptophan and tyrosine completeness scores are both proxies for overall metabolic pathway completeness. Isolating a specific biochemical coupling would need control for genome size or total pathway count. The report says a better test would control for overall genome completeness (size, COG coverage) to separate the aromatic-pathway effect from general metabolic capacity. COG means clusters of orthologous groups. It proposes regressing ipdC presence on tryptophan completeness while controlling for genome-wide pathway completeness or genome size. [src: pgp_pangenome_ecology]

Other reports show why this confound is plausible. Tryptophan biosynthesis was among the most heterogeneous pathways across species (heterogeneity 0.51). [src: metabolic_capability_dependency] Amino acid biosynthesis routes are also the pathways most dependent on accessory genes in a core-only versus all-genes GapMind comparison. The report concludes that for a substantial fraction of bacteria, amino acid pathway completeness depends on accessory pangenome genes. [src: pathway_capability_dependency] See [[entities/gapmind]] and [[concepts/genome-sampling-depth-genome-size-and-phylogeny-as-confounders-of-gene-content-and-pangenome-associations]].

## Open Directions

- Refit the tryptophan→ipdC model with genome size and total complete-pathway count as covariates. This would show whether the OR of 2.81 survives control for general metabolic capacity.
- Repeat that test with tyrosine and phenylalanine completeness entered together. This would show whether the tyrosine result is shared signal or independent signal.
- Use a rare-event method such as Firth penalized regression, or a phylogenetically aware model, to rescue the phylum-plus-soil model. This would separate soil effects from clade effects.
- Define soil membership with finer habitat labels, and test the reversal in rhizosphere-only species. This would check whether the OR = 0.30 result is robust or a power artifact.
- Test whether TyrR is present in species that carry ipdC. This would check the proposed regulatory mechanism directly.
