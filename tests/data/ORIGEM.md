# Origem dos dados de teste (todas as pastas)

Cada pasta tem a origem conferida pelo hash do arquivo (git blob) contra o repositório de onde veio, em 17/12/2026.
As pastas `programas/` e `fonons/` têm o seu próprio ORIGEM.md, arquivo por arquivo.

| Pasta | Arquivos | Origem | Licença |
|---|---|---|---|
| vasp_Si_bands | vasprun.xml, KPOINTS | pymatgen, `test-files/io/vasp/outputs/vasprun_Si_bands.xml.gz` (descompactado) e `test-files/io/vasp/inputs/KPOINTS_Si_bands` | MIT |
| vasp_Fe2O3_ldau | vasprun.xml | pymatgen, `test-files/io/vasp/outputs/vasprun.magmom_ldau.xml.gz` (descompactado) | MIT |
| qe_Si | aiida.out, data-file-schema.xml | aiida-quantumespresso (github.com/aiidateam/aiida-quantumespresso), `tests/parsers/fixtures/pw/default_xml_211101/` | MIT |
| siesta_SrTiO3 | RUN.out, SrTiO3.* | sisl-files (github.com/zerothi/sisl-files), `tests/siesta/SrTiO3/polarized/` e `non-collinear/` | MPL-2.0 |
| programas/qe_projwfc | aiida.out (projwfc.x), data-file-schema.xml | aiida-quantumespresso, `tests/parsers/fixtures/projwfc/{nonpolarised,spinpolarised,noncollinear}/` | MIT |
| siesta_Bi2Se3 | Bi2Se3.bands | sisl-files, `tests/siesta/Bi2Se3_3layer/` | MPL-2.0 |
| orca | dvb_sp.out | cclib (github.com/cclib/cclib), `data/ORCA/basicORCA5.0/dvb_sp.out` | BSD-3-Clause |
| castep_MgH2_Fe | mgh2_Fe.bands, .castep, .cell | cálculo do autor (CASTEP, MgH₂ com Fe substitucional), do TCC: B. H. D. Macedo, *Influência de defeitos substitucionais nas propriedades estruturais, eletrônicas, termodinâmicas e de armazenamento do hidreto MgH₂: uma abordagem ab initio*, Engenharia Física, UNILA, 2025, https://dspace.unila.edu.br/handle/123456789/9251 (`macedo2025tcc`) | GPL-3.0 (este repositório) |
| bader_MgH2_Fe | CHGCAR | cálculo do autor (densidade do MgH₂:Fe, mesmo trabalho: B. H. D. Macedo, TCC (Engenharia Física, UNILA, 2025), https://dspace.unila.edu.br/handle/123456789/9251, `macedo2025tcc`) | GPL-3.0 (este repositório) |
| estruturas | *.cif, *.vasp | estruturas de teste geradas com pymatgen (cabeçalho "generated using pymatgen"): redes de Bravais com parâmetros escolhidos para cobrir os casos do caminho k de Setyawan e Curtarolo, e cristais conhecidos (Si, NaCl, ZnO, TiO₂ rutilo, Mg, In, Bi₂Se₃) | GPL-3.0 (este repositório) |

Confirmado pelo autor (17/12/2026): todos os dados de MgH₂ (MgH2, MgH2_*) são dele, do TCC citado acima.
