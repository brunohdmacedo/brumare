# Origem dos arquivos de fônons (testes da versão 3.2.0)

| Arquivo | Origem | Licença |
|---|---|---|
| castep/NaH.phonon | Euphonic (github.com/pace-neutrons/Euphonic, commit 42bb38a), tests_and_analysis/test/data/castep_files/NaH/NaH.phonon | GPL-3.0 |
| castep/Si2-sc-skew-666-grid.phonon | Euphonic, commit 42bb38a, castep_files/Si2-sc-skew/ | GPL-3.0 |
| castep/MgO.phonon | PDielec (github.com/JohnKendrick/PDielec, commit 0911af5), Examples/Castep/MgO/phonon.phonon | MIT |
| castep/Na2SO4.phonon | PDielec, commit 0911af5, Examples/Castep/Na2SO42/phonon.phonon | MIT |
| phonopy_NaCl/FORCE_SETS, BORN, POSCAR-unitcell | phonopy (github.com/phonopy/phonopy, commit 781dcc6), example/NaCl | BSD-3-Clause |
| phonopy_NaCl/band.yaml, mesh.yaml, thermal_properties.yaml | gerados com phonopy 4.13.0 a partir dos arquivos acima: `phonopy-load --band "0 0 0  0.5 0 0  0.5 0.5 0  0 0 0  0.5 0.5 0.5" --band-labels "$\Gamma$ X M $\Gamma$ R" --band-points 41` e `phonopy-load --mesh 12 12 12 -t --tmax 1000 --tstep 10` | — |

O thermal_properties.yaml é a referência do phonopy para a ZPE, F, S e Cv calculadas pelo BrUMaRe a partir do mesh.yaml.

## Versão 3.3.0: outros programas

| Arquivo | Origem | Licença |
|---|---|---|
| moleculas/gaussian16_dvb_raman.out | cclib (github.com/cclib/cclib, commit fdfd710), data/Gaussian/basicGaussian16/dvb_raman.out | BSD-3-Clause |
| moleculas/orca6_dvb_raman.out | cclib, data/ORCA/basicORCA6.0/dvb_raman.out | BSD-3-Clause |
| moleculas/nwchem7_dvb_ir.out | cclib, data/NWChem/basicNWChem7.0/dvb_ir.out | BSD-3-Clause |
| moleculas/psi4_dvb_ir_rhf.out | cclib, data/Psi4/basicPsi4-1.7/dvb_ir_rhf.out | BSD-3-Clause |
| moleculas/xtb_dvb/vibspectrum, xtbtopo.mol | cclib, data/XTB/basicXTB6.6.1/dvb_ir/ | BSD-3-Clause |
| qe_AlAs/alas.freq, alas.phdos, alas.scf.out | Quantum ESPRESSO (github.com/QEF/q-e, commit 61569eb), PHonon/examples/example02/reference | GPL-2.0-or-later |
| vasp/vasprun.xml | pymatgen (github.com/materialsproject/pymatgen, commit 349ab92), test-files/io/vasp/outputs/vasprun.dfpt.phonon.xml.gz (descompactado) | MIT |
| siesta_Hchain/h_chain_vibra.bands, .vectors, .fdf | sisl-files (github.com/zerothi/sisl-files, commit ed8c733), tests/siesta/H_chain/ | MPL-2.0 |
| abinit/trf2_5.abo | ABINIT (github.com/abinit/abinit, commit edbeb66), tests/tutorespfn/Refs/trf2_5.abo (anaddb, AlAs) | GPL-3.0 |

Valores de referência escritos pelos próprios programas: ZPE do Gaussian (0.177131 Hartree/Particle), do ORCA (0.17649693 Eh) e do xtb (0.161236858990 Eh);
S e Cv vibracionais do Gaussian a 298.15 K (tabela "Vibrational", cal/mol-K).
