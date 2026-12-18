# Bibliotecas, fontes e dados de terceiros embutidos

O BrUMaRe (página, programa para Windows e macOS e `brumare-gui`) roda a mesma interface sem internet. Para isso, as
dependências ficam aqui. Cada uma mantém a sua licença; os textos estão em `licencas/`.

| Arquivo | O que é | Licença |
|---|---|---|
| `plotly.min.js` | Plotly.js 2.27.0 (gráficos) | MIT (`licencas/plotly-LICENSE.txt`) |
| `jszip.min.js` | JSZip 3.10.1 (arquivos .zip) | MIT ou GPLv3 (`licencas/jszip-LICENSE.md`) |
| `mathjax/` | MathJax 3.2.2 (fórmulas do tutorial) | Apache-2.0 (`licencas/mathjax-LICENSE.txt`) |
| `brumare-moyo.js` | moyo (sucessor do spglib) compilado para WebAssembly — simetria e grupo espacial | MIT ou Apache-2.0 (`licencas/moyo-LICENSE-MIT.txt`, `moyo-LICENSE-APACHE.txt`) |
| `brumare-jxl.js` | codificador JPEG XL: o `jxl_enc.wasm` embutido é **idêntico byte a byte** (SHA-256) ao do pacote npm `@jsquash/jxl` 1.3.0, que compila o libjxl (derivado do Squoosh). Formato: ISO/IEC 18181-1:2022 e 18181-2:2021; descrição técnica: Sneyers et al., arXiv:2506.05987 (2025) | libjxl: BSD-3-Clause + concessão de patentes (`licencas/libjxl-LICENSE.txt`, `libjxl-PATENTS.txt`); jSquash: Apache-2.0 (`licencas/jsquash-LICENSE.txt`) |
| `fonts/SpaceGrotesk.*` | Space Grotesk | SIL OFL 1.1 (`licencas/SpaceGrotesk-OFL.txt`) |
| `fonts/JetBrainsMono.*` | JetBrains Mono | SIL OFL 1.1 (`licencas/JetBrainsMono-OFL.txt`) |
| `fonts/IBMPlexSans-*` | IBM Plex Sans | SIL OFL 1.1 (`licencas/OFL-IBMPlexSans.txt`) |
| `fonts/BricolageGrotesque-wght.woff2` | Bricolage Grotesque | SIL OFL 1.1 (`licencas/OFL-BricolageGrotesque.txt`) |

Dados de terceiros dentro do código (fatos científicos ou tabelas públicas, sempre citados):

| Dado | Onde | Fonte |
|---|---|---|
| Cores dos elementos nas estruturas | `VESTA_COL` (index.html), `VESTA_COLORS` (brumare.py) | esquema "VESTA" do pymatgen, `vis/ElementColorSchemes.yaml` (MIT, `licencas/pymatgen-LICENSE.txt`), derivado do VESTA (Momma e Izumi, 2011) |
| Pontos especiais e caminhos k | `kpath`, `special_points` e a página | Setyawan e Curtarolo (2010), citado no .bib |
| Raios covalentes | `COV` | Cordero et al. (2008) |
| PBE → G0W0 | `correcao_gap` | Morales-García, Valero e Illas (2017) |
| Fator da matriz dinâmica do VASP (15,633302 THz) | `VASP_THZ` | o mesmo do phonopy (Togo e Tanaka, 2015) |

`tools/montar_app.py` copia a página para `brumare_app/web/` e troca os endereços das CDNs por estes arquivos.
