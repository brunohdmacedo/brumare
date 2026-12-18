# BrUMaRe — instruções para agentes de IA (Antigravity, Claude Code, Codex, Cursor)

Leia este arquivo inteiro antes de qualquer tarefa. Ele vale para todo o repositório.

Autor: Bruno H. D. Macedo (PPGFISA/UNILA, ORCID 0000-0002-8152-0950). Site: https://brunohdmacedo.tech
Repositórios: github.com/brunohdmacedo/brumare (programa) e github.com/brunohdmacedo/brunohdmacedo.github.io (site).
Responda em português do Brasil.

## Regras fixas
1. A autoria é sempre do Bruno. **Nunca invente dados**, números, citações, DOIs ou capacidades do programa:
   todo número de artigo, README ou Guia sai de um arquivo do repositório, de um teste ou de uma execução feita aqui.
2. Mantenha a frase latina do rodapé e o agradecimento
   "Agradecimento a Benedet, R. O. — sem ela, isso nunca teria acontecido."
3. Web, Python CLI, Python GUI, Windows .exe e macOS .app são o **mesmo sistema**: qualquer mudança vale para todos
   (`index.html` em JavaScript e `brumare.py` em Python; os testes comparam os dois rodando o JavaScript no Node).
4. Toda versão nova entra no histórico, nesta ordem:
   `CHANGELOG.md` → `python tools/versao.py X.Y.Z` → `python tools/log_build.py` → `python tools/montar_app.py`
   → `python -m pytest -q` → `bash tools/copiar_para_site.sh <pasta do site>`.
5. Toda mudança no site entra em `_fontes/log.txt` do site (título sublinhado com traços do mesmo tamanho; itens com
   [design] [desempenho] [acessibilidade] [conteudo] [dados] [infra] [brumare]); depois `python tools/montar_site.py`.
6. Prefira sempre o caminho mais simples e barato; não refaça o que já existe.
7. Mantenha as funções de salvar figuras (PNG, JPG, JXL, WEBP, SVG, zip) e dados (.dat, resumo .txt, .bib).
8. Textos novos da interface entram em `i18n/dict_5.tsv` (pt ¦ en ¦ es ¦ fr ¦ it ¦ la) e `python tools/i18n_build.py`.
9. Arquivo de teste novo só com origem e licença em `tests/data/.../ORIGEM.md`. Componente ou tabela de terceiros novo:
   licença em `vendor/licencas/` e linha em `vendor/LEIAME.md`. Antes de cada versão, rode os scripts de auditoria em
   `../../fora-github/brumare-auditorias/tools-auditoria/` (ver `../../fora-github/brumare-auditorias/AUDITORIA-PLAGIO.md`) e não copie código de outros programas.

## Estado em 17/12/2026 — versão 3.4.4
- Lê 21 programas de estrutura eletrônica — periódicos: CASTEP, VASP, SIESTA, Quantum ESPRESSO, CP2K, ABINIT,
  FHI-aims, Elk, exciting, OpenMX, DFTB+, CRYSTAL, WIEN2k, GPAW, Wannier90; moléculas: ORCA, Gaussian, NWChem, Psi4,
  xtb, Molden — e fônons/vibrações de CASTEP (.phonon), phonopy (band.yaml, mesh.yaml), Quantum ESPRESSO (matdyn .freq/.phdos),
  VASP (vasprun.xml com IBRION 5–8), SIESTA (vibra), ABINIT (anaddb) e das moléculas (Gaussian, ORCA, NWChem, Psi4, xtb vibspectrum).
- Registro comum (autovalores em Ha, k, pesos, E_F e ocupações escritos pelo programa, rede em Å, átomos, projeções).
  Regra central: **o E_F nunca é recalculado**. Gaps: efetivo E_{N+1}−E_N, direto mínimo, da matriz E_CBM−E_VBM
  (bandas com >20% no dopante = níveis de defeito), e correção opcional (tesoura ou PBE→G0W0, Morales-García 2017).
- Abas: Bandas, DOS e PDOS, Bandas + DOS, Bandas projetadas, Estrutura 3D e densidade (Bader/Voronoi), Δρ: números,
  Δρ: figuras, Zona de Brillouin, Fônons, Defeito e termodinâmica, Comparação, Análise, Guia (interativo, um tópico por
  análise/programa/função; botão "?" abre o tópico da aba atual), Sobre; Análise local só no programa instalado.
- Fônons (3.2.0): dispersão, DOS, modos imaginários, ZPE, F/S/Cv/E(T) harmônicos (iguais ao thermal_properties.yaml
  do phonopy), espectros IV/Raman em Γ. Funções: `ler_fonons`, `fon_termo`, `fon_espectro`, `fon_modos_imag`,
  `fonon_report`, `tipo_fonon`, leitores `ler_*_vib`, `ler_qe_freq`, `ler_vasp_dynmat`, `ler_siesta_vibra`, `ler_anaddb` (Python); bloco `/* <fonons> */` e `/* <fonons-ui> */` no index.html.
- Testes: `python -m pytest -q` (153 passando em 17/12/2026). CI em Linux, Windows e macOS.
- Auditoria completa: `../../fora-github/brumare-auditorias/AUDITORIA-3.1.md` (física, software, interface; o que falta).
- Nuvem opcional: AES-256-GCM no navegador, PBKDF2-SHA-256 (310 000 iterações); faltam os IDs OAuth do Bruno em
  `const NUVEM = {google: '', microsoft: ''}` no index.html.

## Visual das figuras (3.4.0) e o que continuar
- Estilo Origin: Python em `style()` (rcParams: moldura 1,6, marcas para dentro nos 4 lados, secundárias,
  legenda com moldura preta, `COLORS`/`ORB_COLORS`) e `_sem_minor_x()` no eixo k; web em `axis()` (mirror
  'allticks', `minor`), `PALETTE`, `ORB_COL`, `M_COL`, `bandDefColor()`; preenchimento da DOS desligado por padrão.
- Cores (3.4.4): spin ↑ laranja #D9691A e ↓ roxo #6A3FE0 (no tema escuro #FF9A3C/#9A6BFF); preenchimento da DOS
  opcional com a cor da linha a 40 % (`chkFill`, `--preencher`, `PREENCHER`); aba "Bandas com peso" (`fatw`, faixas em `figFat`);
  painéis flutuantes com X (`addX`, `.fecharX`, editor em `.flutEd`). paleta da DOS/PDOS
  vermelho #D92D45, roxo #6A3FE0, laranja #D9691A, verde #13A383, azul #2F6FD6 (`COLORS`/`PALETTE`, `SPIN_UP`/`SPIN_DN`,
  `bandDefColor`). Elementos com as cores do VESTA em tudo (`VESTA_COL` → `CPK` na web; `VESTA_COLORS` → `CPKC` no Python).
- Esferas 3D estilo VESTA: só na web, bloco `/* <vesta3d> */` (`vesta3D(data)` converte traços de átomos em
  `mesh3d` iluminado; `VESTA_COL`, `VESTA_LUZ`, `VESTA_NAOMET`). Aplicado em plot3d, cmp3d, dd3d e nas figuras 3D
  de Δρ.
- A fazer, em ordem:
  1. Seletor de tema de figura no painel (Origin / clássico / alto contraste) e as mesmas opções no Python (`--tema`).
  2. Python: estrutura 3D com esferas sombreadas (matplotlib `plot_surface` por átomo ou exportar para o VESTA
     `.vesta`), hoje as figuras de estrutura do Python são 2D (círculos).
  3. Web: raios do VESTA (raio atômico em vez de 0,42 × covalente), controle de tamanho das esferas e das ligações,
     poliedros de coordenação (mesh3d convexo) e eixos a, b, c no canto.
  4. Exportar .opju/.ogw não é possível sem o Origin; manter .dat com cabeçalho e o .csv para importar no Origin.
  5. Conferir as figuras no tema escuro e no celular.

## Bandas com peso e projetadas por programa (3.4.4)
- Têm: CASTEP (.pdos_bin), VASP (vasprun.xml LORBIT 11), Quantum ESPRESSO (saída do projwfc.x: `read_projwfc_out`,
  `parseProjwfc`). Os demais não gravam pesos por banda e k nos arquivos lidos. Para incluir, faltam leitores e arquivos
  reais de teste: Elk (BAND_S*_A*.OUT, tasks 21/22), FHI-aims (bandmlk*.out, `output band_mulliken`), WIEN2k (case.qtl
  com -band), ABINIT (_FATBANDS, pawfatbnd), SIESTA (fat → .EIGFAT ou .bands.WFSX), VASP PROCAR, OpenMX, GPAW.
  Peça ao autor esses arquivos ou busque em repositórios públicos de testes (NOMAD, pymatgen, abinit) antes de escrever.

## Pendências conhecidas (por prioridade)
1. Traduzir o texto do Guia (`GUIA_TOPICOS` no index.html) para en/es/fr/it/la.
2. Defeitos carregados: estado de carga q, E_f(E_F) e correção de tamanho finito (Freysoldt/Kumagai).
3. Usar a ZPE/F_vib dos fônons direto na aba Defeito e termodinâmica (ΔH(T) com H₂, metal e hidreto).
4. Quase-harmônico (F(V,T)); fônons do CRYSTAL (FREQCALC), CP2K (análise vibracional) e Molden [FREQ] — faltam arquivos reais de teste;
   IV do VASP a partir das cargas de Born.
5. Espectros de nível de caroço/EELS do CASTEP (.elnes) — ainda não lidos.
6. Juntar as duas abas de Δρ numa só com subvisões.

## Artigos
- JOSS: movido temporariamente para fora do GitHub em `../../fora-github/brumare-paper-joss/paper/` (`paper.md` + `paper.bib`, 750–1750 palavras; seções obrigatórias do JOSS de 2026).
  Envio só depois de 20/05/2027 (repositório público há mais de 6 meses). Passo a passo em `../../fora-github/brumare-paper-joss/paper/ENVIO-JOSS.md`.
  Se usar outra IA (ex.: Gemini no Antigravity), acrescente ferramenta, versão e uso na seção *AI usage disclosure*.
- Computer Physics Communications: movido para fora do repositório GitHub em `../../fora-github/brumare-paper-cpc-e-extras/cpc/main.tex` (elsarticle, Program Summary).

## Onde está cada coisa
- `index.html` aplicativo web inteiro (também usado pelo programa instalado via `tools/montar_app.py`)
- `brumare.py` motor Python (CLI e GUI); `brumare_gui.py` janela (pywebview)
- `tests/` pytest; `tests/data/` saídas reais com ORIGEM.md
- `tutorial*.html` tutorial em 6 idiomas; `i18n/` dicionários
- `packaging/` Windows e macOS; `.github/workflows/` CI, PyPI, Windows, macOS, PDF do JOSS
- `docs/` teoria, comparação com ferramentas e preâmbulo dos PDFs; artigos e auditorias internos ficam em `../../fora-github/`
