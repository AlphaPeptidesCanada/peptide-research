# Alpha Peptides Canada | Computational Peptide Research

Computational peptide research, molecular structure analysis, amino acid sequences and reproducible scientific notebooks published by Alpha Peptides Canada.

## Molecular reference dataset and calculator

This Canadian publisher's computational research library includes a reusable, source-linked molecular reference toolkit. It focuses on defined molecular species rather than commercial batch measurements.

| Reference species | Molecular formula | Calculated average mass (g/mol) |
| --- | --- | ---: |
| BPC-157 | C62H98N16O22 | 1419.556 |
| GHK-Cu (neutral 1:1 reference) | C14H22CuN6O4 | 401.914 |
| TB-500 (N-acetylated fragment) | C38H68N10O14 | 889.018 |

- [Reference dataset (CSV)](peptide-reference-data.csv)
- [Data documentation, methods and citation](REFERENCE-DATA.md)
- [Molecular formula and average mass calculator](Peptide-Molecular-Formula-and-Mass-Calculator.ipynb) · [Open in Google Colab](https://colab.research.google.com/github/AlphaPeptidesCanada/peptide-research/blob/main/Peptide-Molecular-Formula-and-Mass-Calculator.ipynb)
- [Reusable Python calculator](molecular_properties.py) · [Validation tests](test_molecular_properties.py)

The formula-based calculator is not a dosing calculator or a product assay. Blend names do not identify a unique molecule, and the individual reference properties must not be interpreted as mixture-specific experimental findings.

## BPC-157: Molecular Structure and Research

Explore the sequence-derived molecular formula, theoretical molecular mass, amino acid composition and two-dimensional structure of BPC-157 using Python and RDKit.

- [View the research notebook on GitHub](BPC-157-Molecular-Structure-and-Research.ipynb)
- [BPC-157 product information — Alpha Peptides Canada](https://www.alphapeptidescanada.com/peptides/bpc-157) (commercial publisher link)
- [Open the original notebook in Google Colab](https://colab.research.google.com/drive/1Mx7lfA6AEMnVmkbmWv2oV8ybDIDo5fKu)
- [Open the GitHub-hosted notebook in Colab](https://colab.research.google.com/github/AlphaPeptidesCanada/peptide-research/blob/main/BPC-157-Molecular-Structure-and-Research.ipynb)

| Molecular property | Reference value |
| --- | --- |
| Amino acid sequence | GEPPPGKPADDAGLV |
| Residue count | 15 |
| Neutral molecular formula | C62H98N16O22 |
| Average molecular weight | Approximately 1419.5 g/mol |

## Methods and references

The notebook uses RDKit to construct the molecule from its amino acid sequence and calculate molecular descriptors. It discusses analytical interpretation of HPLC and mass spectrometry, and includes references and research limitations.

- [PubChem compound record: CID 9941957](https://pubchem.ncbi.nlm.nih.gov/compound/9941957)
- [RDKit documentation](https://www.rdkit.org/docs/)
- [2025 systematic review of BPC-157 in orthopaedic sports medicine](https://pubmed.ncbi.nlm.nih.gov/40756949/)

## GHK-Cu: Molecular Structure, Copper Coordination and Research

This notebook examines glycyl-L-histidyl-L-lysine (GHK), copper coordination, chemical formula conventions and theoretical molecular masses. It distinguishes computational representations from experimental measurements.

- [View the GHK-Cu research notebook on GitHub](GHK-Cu-Molecular-Structure-and-Research.ipynb)
- [Open the GHK-Cu notebook in Google Colab](https://colab.research.google.com/github/AlphaPeptidesCanada/peptide-research/blob/main/GHK-Cu-Molecular-Structure-and-Research.ipynb)
- [GHK-Cu product information — Alpha Peptides Canada](https://www.alphapeptidescanada.com/peptides/ghk-cu) (commercial publisher link)

## BPC-157 + TB-500 Blend: Molecular Structure and Research

A two-component reference comparison of BPC-157 and the N-acetylated TB-500 fragment (Ac-LKKTETQ), including sequence composition, terminal modification and theoretical molecular masses. The reference fragment is not assumed to identify any commercial batch.

- [View the blend research notebook](BPC-157-TB-500-Blend-Molecular-Analysis.ipynb)
- [BPC-157 + TB-500 Blend product information — Alpha Peptides Canada](https://www.alphapeptidescanada.com/peptides/buy-bpc-157-tb-500-canada) (commercial publisher link)
- [Open in Google Colab](https://colab.research.google.com/github/AlphaPeptidesCanada/peptide-research/blob/main/BPC-157-TB-500-Blend-Molecular-Analysis.ipynb)
- [Published analytical identification of TB-500 fragment](https://pubmed.ncbi.nlm.nih.gov/22962027/)

## GLOW Peptide: GHK-Cu, BPC-157 and TB-500 Molecular Research

A three-component reference comparison emphasizing copper coordination, formula conventions, theoretical molecular masses and elemental copper isotope abundances. No blend-specific experimental results or biological synergy are claimed.

- [View the GLOW research notebook](GLOW-Peptide-Blend-Molecular-Analysis.ipynb)
- [GLOW Peptide product information — Alpha Peptides Canada](https://www.alphapeptidescanada.com/peptides/glow) (commercial publisher link)
- [Open in Google Colab](https://colab.research.google.com/github/AlphaPeptidesCanada/peptide-research/blob/main/GLOW-Peptide-Blend-Molecular-Analysis.ipynb)
- [PubChem: neutral GHK-Cu reference](https://pubchem.ncbi.nlm.nih.gov/compound/165429100)

## Publisher and research scope

Published by [Alpha Peptides Canada](https://www.alphapeptidescanada.com/), a commercial research peptide supplier. These computational educational resources are not original experimental laboratory results, validation of commercial product quality, medical advice or evidence of clinical effectiveness. No independent scientific reviewer is claimed.
