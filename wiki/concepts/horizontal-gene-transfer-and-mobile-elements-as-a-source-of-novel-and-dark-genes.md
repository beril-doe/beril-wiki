---
type: "Concept"
description: "Whether novel, singleton and unannotated (dark) genes derive from mobile elements and horizontally acquired defense modules, using proxies such as composite COG categories, GC deviation, mobile-element proximity and dark islands; stops at proxy evidence, not proof of transfer."
sources: ["summaries/alphafold_msa_annotation__REPORT.md", "summaries/amr_pangenome_atlas__REPORT.md", "summaries/amr_strain_variation__REPORT.md", "summaries/cog_analysis__REPORT.md", "summaries/costly_dispensable_genes__REPORT.md", "summaries/discoveries.md", "summaries/ecotype_functional_differentiation__REPORT.md", "summaries/functional_dark_matter__REPORT.md", "summaries/gc_ecotype_ecology__REPORT.md", "summaries/gene_copy_number_variation__REPORT.md", "summaries/module_conservation__REPORT.md", "summaries/pgp_pangenome_ecology__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/phb_granule_ecology__REPORT.md", "summaries/plant_microbiome_ecotypes__REPORT.md", "summaries/snipe_defense_system__REPORT.md", "summaries/truly_dark_genes__REPORT.md"]
---
# Horizontal gene transfer and mobile elements as a source of novel and dark genes

This page covers horizontal gene transfer and mobile elements as a source of novel and dark genes. The evidence is proxy-based: composite COG (clusters of orthologous groups) categories, GC deviation, mobile-element proximity and dark islands. It does not prove transfer, and several reports say so themselves. [src: truly_dark_genes, plant_microbiome_ecotypes]

## Literature Context

The one candidate paper is a genome-mining study of 16 bacterial isolates from hypersaline, desert and petroleum-contaminated soils in Iran. It identified 229 biosynthetic gene clusters (BGCs), and 56.8% of them showed no significant similarity to known clusters [PMID 41578173](https://pubmed.ncbi.nlm.nih.gov/41578173/). The same work reported six novel, high-quality prophages that are largely uncharacterized in public databases. These prophages carried a putative bacteriocin cluster (UviB), which the authors read as a direct role in host fitness [PMID 41578173](https://pubmed.ncbi.nlm.nih.gov/41578173/). The genomes also held diverse defense systems, including abundant CRISPR-Cas arrays. The prophages encoded anti-CRISPR proteins, and BGCs, prophages and defense systems co-localized into genomic islands [PMID 41578173](https://pubmed.ncbi.nlm.nih.gov/41578173/). The paper is an abstract-level genome-mining survey. It does not test horizontal transfer directly, and it does not examine dark genes or COG categories.

The findings are loosely consistent with the hub's proxy-based reading, and the match is partial. The hub reports that novel and singleton genes are enriched for COG L (mobile elements) and V (defense mechanisms). It also reports that truly dark genes sit near mobile elements, forming "dark islands", and it hypothesizes that some islands are prophage remnants and others recently acquired metabolic cassettes. The candidate study shows that prophages, defense systems and secondary-metabolism clusters can cluster together in islands in extremophile genomes [PMID 41578173](https://pubmed.ncbi.nlm.nih.gov/41578173/). That is an analogy to the hub's "mobile defense islands" idea, which rests on the composite LV assignments (mobile plus defense) with 76% consistency. The paper does not analyze COG composite assignments. It therefore neither supports nor undermines the hub's claim that composite codes are not annotation artifacts.

The paper's finding that many clusters and prophages are uncharacterized is compatible with the hub's concern that mobile-associated content is poorly annotated. The hub notes, for example, that costly+dispensable genes have SEED coverage of 50.8% and KEGG coverage of 20.0%. It is only a hypothesis that such island-borne, poorly characterized content contributes to dark-gene neighbourhoods, because the abstract identifies no dark genes. The paper's prophage-encoded bacteriocin cluster fits the hub's suggestion that mobile-element proximity relates to transferred genes with community-relevant functions such as bacteriocins [PMID 41578173](https://pubmed.ncbi.nlm.nih.gov/41578173/). It does so as a single example from 16 isolates, not a test.

Overall, the candidate extends the hub's context by suggesting that defense-metabolic islands exist in extremophiles. It does not contradict the hub's claims, and it does not resolve the hub's tension between strong L and V enrichment and the small mobile tier (6.5% of dark-gene OGs, 1.9% of dark genes). The hub's own conclusions remain proxy evidence, and none of them proves transfer. See also [[concepts/reannotation-lag-versus-genuinely-unannotatable-dark-genes]].

## Mobile-element and defense enrichment among novel genes

Across bacterial pangenomes, novel and singleton genes are enriched for mobile-element and defense functions in every species tested. Novel/singleton genes show +10.88% enrichment for COG L (mobile elements) with 100% consistency across species, which the report calls the strongest signal. They also show +2.83% enrichment for COG V (defense mechanisms) with 100% consistency. The report reads the L result as suggesting that most genomic novelty comes from mobile elements, and it asserts that HGT (horizontal gene transfer) is the primary innovation mechanism. [src: cog_analysis, discoveries] It also interprets novel genes as recent acquisitions for ecological adaptation. [src: discoveries] It links this to Koonin & Wolf (2008) and Treangen & Rocha (2011). [src: cog_analysis] These are interpretations of an enrichment measure. The enrichment itself does not show transfer.

Composite COG assignments give a weaker signal. In the report's usage, LV means mobile plus defense. LV shows +0.34% enrichment and 76% consistency. The report says composite assignments are not annotation artifacts, should not be filtered out as noise, and suggest functional modules such as mobile defense islands. [src: cog_analysis]

## Defense islands as horizontally acquired modules

Defense genes carry accessory and singleton signatures consistent with mobile carriage. Accessory-enriched defense systems had singleton fractions 1.5–1.8× above the 37.9 % background baseline, which the report reads as consistent with active transfer through mobile genetic elements. [src: phage_defense_arsenal] For SNIPE, 86.7% of genes are accessory or singleton, consistent with mobile defense island carriage. [src: snipe_defense_system] Defense category V differentiates gene-content ecotypes in 11/12 species, which the report relates to defense islands co-localized with mobile genetic elements. [src: ecotype_functional_differentiation] See [[concepts/defense-system-co-occurrence-syndromes-and-defense-islands]].

## Dark genes and costly genes

Truly dark genes carry several proxy signatures of recent acquisition, and the report concludes they are novel biology rather than annotation lag. [src: truly_dark_genes]

- **GC deviation.** Deviation from the host genome mean is higher in truly dark genes than in annotation-lag genes (mean |ΔGC| = 0.047 vs 0.038, d = 0.247, p = 1.3e-43). [src: truly_dark_genes, discoveries] Strong deviation (|z| > 2) affects 9.2% of truly dark genes versus 4.0% of annotation-lag genes. [src: truly_dark_genes]
- **Mobile-element proximity.** 12.0% of truly dark genes lie within 2 genes of a transposase, integrase or phage protein. [src: truly_dark_genes, discoveries] Among 4,394 truly dark genes in ICA (independent component analysis) organisms, 12.0% are within 2 genes of a mobile element. [src: truly_dark_genes]
- **Dark islands.** In the same 4,394 genes, 41% of neighbors are also hypothetical. [src: truly_dark_genes, discoveries] The report suggests dark genes concentrate in recently acquired genomic islands. [src: discoveries]
- **Interpretation.** The report treats shorter sequences, accessory enrichment, higher GC deviation, mobile-element proximity and narrow taxonomic breadth as convergent evidence for recently acquired, rapidly evolving genes. [src: truly_dark_genes] It says the structural properties are consistent with recent HGT outpacing annotation databases. [src: discoveries] It also cites Daubin et al. (2003) [src: truly_dark_genes] and notes that transferred genes often encode community-relevant functions. [src: truly_dark_genes]

Costly but dispensable genes show a similar pattern. 24.2% are singletons found in only 1 genome, and no costly+conserved genes are singletons. The report cautions that this contrast is partly structural, because core genes cannot be singletons by definition. Orphan genes lacking an ortholog group make up 44.5% of costly+dispensable genes versus 13.1% of costly+conserved genes. SEED annotation coverage is 50.8% versus 74.9%, and KEGG coverage is 20.0% versus 42.7%. The report concludes these genes are almost exclusively mobile-element debris and suggests HGT-mediated genome expansion as the primary source of costly non-conserved genes. [src: costly_dispensable_genes] See [[concepts/mobile-element-origin-of-costly-non-conserved-genes]].

Dark-gene ortholog groups (OGs) do not concentrate in the "mobile" tier. Of 11,774 root OGs, "mobile" is 6.5%, set against kingdom 55.9%, class 11.0%, family 10.5%, genus 6.9%, phylum 4.8%, order 3.9% and species 0.5%. At gene level (57,011 dark genes including 19,014 Fitness Browser-only fallback assignments), "mobile" is 1.9%, against kingdom 51.4%, species 29.8%, genus 6.2%, class 4.0%, family 3.5%, phylum 1.9% and order 1.3%. The report detects mobile elements by phylogenetic patchiness, meaning presence in distant phyla but few species per phylum. [src: functional_dark_matter] This criterion identifies few dark genes as mobile, so it limits the mobile-origin reading above.

## Accessory status and single genes

Accessory or singleton status serves as a transfer proxy elsewhere. Accessory/singleton genes carry more hypothetical proteins independent of MSA (multiple sequence alignment) depth, which the report tentatively attributes to horizontal transfer, rapid evolution and narrow distribution. [src: alphafold_msa_annotation] The known mobile AMR (antimicrobial resistance) elements blaTEM, tet(C) and ant(2'')-Ia are 0% core. [src: amr_pangenome_atlas] The report hypothesizes that accessory module families may be horizontally transferred functional units or niche-specific operons. [src: module_conservation] The report suggests pqqD occasionally spreads horizontally as a standalone gene, with 55.5% core versus 63–81% for other PGP (plant growth promoting) genes and a singleton fraction of 27.5%. [src: pgp_pangenome_ecology] The phaC accessory rate is 60.1% in phylogenetically discordant species versus 32.3%, which the report reads as pangenome-scale evidence for ongoing transfer. [src: phb_granule_ecology]

## Tensions

- Environmental organisms in the Fitness Browser appear to carry well-integrated intrinsic AMR genes rather than recently acquired mobile elements. [src: amr_pangenome_atlas] The AMR strain-variation report suggests putatively acquired AMR genes are more often inherited clonally within lineages than acquired randomly by HGT. [src: amr_strain_variation] Both limit the claim that accessory status implies transfer.
- The plant microbiome analysis found strong transposase co-occurrence but lower-than-baseline singleton enrichment, which the report says shows the limits of proxy approaches. [src: plant_microbiome_ecotypes]

## Caveats on proxies

- GC deviation is an imperfect HGT indicator. It can also reflect gene-specific composition biases, such as in membrane proteins, or amelioration over time. [src: truly_dark_genes]
- The GC ecotype report analyzed genome-level GC only, so GC₃, gene-body versus intergenic GC and mobile elements might amplify or contradict the genome-mean signal. [src: gc_ecotype_ecology]
- The plant microbiome analysis uses transposase/integrase singletons and MGnify mobilome aggregates as proxies rather than direct mobile-element annotations. [src: plant_microbiome_ecotypes]
- The phaC work proposes a gene tree instead of the core/accessory proxy. [src: phb_granule_ecology]
- The gene copy number report proposes splitting COG L clusters into IS-element loci versus true DNA repair loci (recA, mutL, uvr*) to test whether the L signal is transposase-driven, using bakta_amr or genomad_mobile_elements cross-references if available. [src: gene_copy_number_variation]

## Dark islands

The report defines dark islands as contiguous hypothetical regions. It hypothesizes that some are prophage remnants and others recently acquired metabolic cassettes. It also hypothesizes recently acquired genomic islands consistent with HGT signatures, phage-derived regions supported by integrase/phage protein proximity, and species-specific neighborhoods that arose after the last common ancestor shared with well-studied organisms. [src: truly_dark_genes] These are hypotheses and have not been tested.

## Open Directions

- Replace the transposase/integrase and MGnify proxies with direct GeNomad mobile-element annotations once they are available, and re-test the plant microbiome result.
- Split COG L clusters into IS-element loci and true DNA repair loci, to test whether the L signal is transposase-driven.
- Build a phaC gene tree and compare it with the species tree to find incongruent branches directly, then apply the same approach to other core/accessory-based transfer calls.
- Test dark islands for prophage content and metabolic-cassette content, to separate the competing hypotheses.
- Check whether GC deviation survives controls for membrane-protein composition and amelioration.
