# Histórico de versões

## 3.20.1 — dezembro de 2026
- **Texto da energia de Fermi no menu "Editar gráfico":** tamanho, fonte, cor própria, ocultar e voltar à posição automática ficam agora junto das demais edições do gráfico (antes estavam só no painel lateral). Arrastar o texto no gráfico continua valendo e o valor nunca muda.
- **Enviar ao CapivaTeX:** o campo "Nome da figura" (e o exemplo cinza) já vêm com o tipo e os elementos do cálculo, como `fig-dos-Mg-H-Fe`.

## 3.20.0 — dezembro de 2026
- **Leitura de pasta:** conferida com a pasta de cada um dos 21 programas (botão **Escolher pasta** na tela inicial e arrastar a pasta). O BrUMaRe escolhe sozinho os arquivos de cada programa e ignora o resto. No CASTEP, o `seed-out.cell` deixou de aparecer como um cálculo separado e vazio.
- **Tela inicial:** quadro novo com os 21 programas aceitos e os formatos de cada um, separados em sólidos, moléculas e densidade eletrônica, e uma dica para usar a pasta.
- **Nome da figura com os elementos:** ao baixar ou enviar ao CapivaTeX, o nome já vem como `fig-dos-Mg-H-Fe` (tipo + elementos, na ordem da fórmula).
- **Texto da energia de Fermi:** além de tamanho e posição, agora tem fonte própria (no Python, `--fonte-ef`). O valor nunca muda.
- **Artigo:** novo `docs/artigo/artigo-brumare.tex` (apresentação do software, em inglês, duas colunas) com as figuras exportadas pelo padrão de artigo.

## 3.10.3 — dezembro de 2026
- **Padrão para artigo (2 figuras por linha):** o gráfico já vem em 800 × 800, com moldura grossa, texto em negrito, legenda dentro (20), números dos eixos grandes (22) e títulos dos eixos (24). Testado reduzido a duas figuras lado a lado. O botão "Padrão para artigo" aplica de novo e "Restaurar tudo" volta a ele.
- **Texto em negrito** (títulos, números e legenda) também na imagem exportada (PNG, JPG, WEBP, JXL e SVG).
- **Números dos eixos x e y com tamanhos separados.**
- **Texto da energia de Fermi com tamanho próprio e posição livre:** arraste-o no gráfico; só o texto se move, o valor continua vindo dos dados. Há um botão para voltar à posição automática.
- No Python: `--tam-numeros-x`, `--tam-numeros-y`, `--tam-ef`, `--pos-ef X,Y`, `--negrito` e `--artigo` (8 × 8 pol., moldura grossa, negrito e números grandes; as proporções de cada figura do Python continuam as de cada tipo).

## 3.10.2 — dezembro de 2026
- **Novo ajuste de eixos ("Eixos: escala e valores"):** janela de energia só da DOS/PDOS (por exemplo −2 a 6 eV, sem mexer nas bandas), espaço entre os valores da energia e da DOS, mínimo e máximo do eixo da DOS e tamanho dos números dos eixos. Campo vazio é automático e um botão volta tudo ao automático.
- **Valores do eixo da DOS em Bandas + DOS:** nova opção para mostrar os números nesse eixo, que antes ficava sem valores.
- No Python: `--dos-emin`, `--dos-emax`, `--passo-e`, `--passo-dos`, `--dos-ymin`, `--dos-ymax`, `--tam-numeros` e `--numeros-dos`, com o mesmo efeito.
- **Edição estilo Origin:** no editor do gráfico, *Moldura e marcas* (espessura da moldura, comprimento, espessura e direção das marcas, moldura aberta, tamanho do título dos eixos) e *Textos no gráfico*: ＋ Texto, arraste no gráfico e dê dois cliques para escrever, com cor, tamanho e posição em %, e atalho para "↑ spin up" e "↓ spin down". Cada aba guarda os seus textos. No Python: `--moldura`, `--moldura-aberta`, `--marca-comp`, `--marca-larg`, `--marcas-fora`, `--tam-titulo-eixos` e `--texto 'X,Y,TEXTO,TAM,COR'`.

## 3.10.1 — dezembro de 2026
- **Janela "Enviar ao CapivaTeX" sem cortes:** os campos e o trecho de código agora cabem na largura da janela (computador e celular), a janela fica centralizada e rola na vertical quando a tela é baixa.
- **Lembra o último projeto:** o projeto do CapivaTeX escolhido ou usado no último envio já vem selecionado na próxima vez (se ele ainda estiver aberto no CapivaTeX).
- O botão "Cancelar" dessa janela agora é traduzido.

## 3.10.0 — dezembro de 2026
- **Cores iguais às da estrutura 3D (VESTA) em bandas, DOS, PDOS e bandas projetadas.** Cada elemento usa a cor que ele tem na estrutura 3D; os orbitais s, p, d e f são tons dessa cor (do mais claro, s, ao mais escuro, f), as camadas n e as componentes m (px, py, pz, dxy…) abrem uma gama dentro do tom do orbital, e t₂g/e_g também. A mesma regra vale na web e no Python (`cor_elemento`, `cor_orbital`), e um teste compara as duas.
- **Envio ao CapivaTeX em pastas separadas:** a figura vai para `brumare/figure/` e o `.tex` para `brumare/tex/`, e o `.tex` lê a imagem de `brumare/figure/` (CapivaTeX 1.16 ou mais novo; com um CapivaTeX instalado mais antigo, o BrUMaRe mantém o caminho antigo). Arquivo com o mesmo nome enviado de novo substitui o anterior.
- Documentação atualizada: tutorial nos 6 idiomas (e os PDFs), README e Guia interativo com as cores dos orbitais, as opções de rótulo dos eixos e as pastas do envio ao CapivaTeX.

## 3.9.0 — dezembro de 2026
- Novas opções **Sem rótulo do eixo de energia** e **Sem rótulo do eixo da DOS**, ao lado de "Sem título", no painel de edição da figura (web e programa instalado). Valem para DOS, PDOS, bandas e bandas + DOS; "Restaurar tudo" as desmarca.
- Na linha de comando: `--sem-rotulo-e` e `--sem-rotulo-dos`, com o mesmo efeito nas figuras do Python.

## 3.8.4 — dezembro de 2026
- Manuais atualizados: README e tutorial (português, inglês, espanhol, francês, italiano e latim) com as linhas de macOS e Linux, a seção **Atualização do programa** (indicador verde/vermelho/amarelo, pop-up, verificação a cada 30 minutos, SHA-256, plano B sem a API) e o nome correto do arquivo do Linux; o texto "quatro formas de usar" virou "formas de usar".
- Guia interativo com o novo tópico **Atualização do programa**.
- Os PDFs do tutorial nos 6 idiomas foram refeitos com esse texto.

## 3.8.3 — dezembro de 2026
- Corrigido no macOS: o programa instalado não conseguia consultar o GitHub (o Python empacotado vem sem certificados de segurança e a conexão HTTPS era recusada), então o indicador ficava amarelo "não consegui verificar" e a atualização por dentro do programa não funcionava. Agora o BrUMaRe usa os certificados do sistema (ou o certifi, se existir) na verificação e no download da atualização.

## 3.8.2 — dezembro de 2026
- Verificação de atualização corrigida: quando a consulta ao GitHub falhava (limite de consultas por IP, rede bloqueada), o indicador mostrava "atualizado" mesmo havendo versão nova. Agora há um plano B que lê a última versão pelo próprio site do GitHub (sem limite de consultas) e, se tudo falhar, o indicador fica **amarelo** ("não consegui verificar · tentar de novo") com o motivo ao passar o mouse.
- Verificação automática ao abrir, **a cada 30 minutos** e ao voltar para a janela; o botão ↻ confere na hora e abre o pop-up se houver versão nova.

## 3.8.1 — dezembro de 2026
- Reconstrução do 3.8.0 sem mudanças no programa (corrigiu a publicação).

## 3.8.0 — dezembro de 2026
- Indicador de versão **sempre visível**, fixo embaixo ao lado do botão "Editar e exportar" (igual ao do CapivaTeX): verde com "v3.8.0 · atualizado" ou vermelho com a versão nova e **baixar e instalar**; o botão ↻ confere de novo. Na web mostra só a versão.
- Pop-up ao abrir o programa instalado quando a versão não é a mais nova, com a versão instalada e a nova. "Agora não" some por 7 dias, mas o indicador de baixo continua vermelho. O cartão do 3.7.0 foi retirado.

## 3.7.0 — dezembro de 2026
- Aviso de nova versão redesenhado: aparece **só quando existe versão nova**, em vermelho, logo abaixo do botão "Editar e exportar" (que sobe para abrir espaço), com **Baixar e instalar**, **Ver novidades** e **Agora não**. Quando o programa está atualizado não aparece nada. O botão "Verificar atualização" do topo foi retirado.

## 3.6.0 — dezembro de 2026
- Atualização pelo próprio programa (Windows e macOS instalados): ao abrir, o BrUMaRe consulta o último Release no GitHub (uma requisição, sem enviar dados seus). Se houver versão nova, mostra um aviso com **Baixar e instalar**, **Ver novidades** e **Agora não** (vale por 7 dias). O instalador é baixado só de github.com/brunohdmacedo/brumare, conferido com o SHA-256 publicado no Release e aberto (Windows: instalação silenciosa que fecha e reabre o programa; macOS: abre o .dmg). No Linux e na versão portátil o aviso leva à página de download. Botão "Verificar atualização" no topo.
- Menu do topo no programa instalado: todos os itens do site aparecem e os links da internet abrem no navegador do sistema (antes ficavam escondidos ou abriam dentro da janela). O item **CapivaTeX** abre o CapivaTeX instalado (Windows, macOS ou Linux) e, se não estiver instalado, abre o site.
- Menu do topo sem "Laboratório", que passou para a página inicial do site.

## 3.5.4 — dezembro de 2026
- Uma só logo: a atual (polvo plano com a linha de Fermi) agora está em todo lugar, inclusive nos PDFs (capa do tutorial em 6 idiomas, teoria completa, manual), no README, nos ícones do Windows, macOS e Linux e na imagem de compartilhamento (`brumare-og.png`). As versões antigas (polvo-robô e as ondas) foram removidas e `tools/logo_png.py` passou a gerar todos os PNG/ICO a partir dos SVG de `assets/`.

## 3.5.3 — dezembro de 2026
- Enviar ao CapivaTeX: a janela agora mostra um trecho de LaTeX pronto para colar (`figure` com `\includegraphics{figuras/brumare/nome.png}`, `\caption`, `\label` e observação/fonte), com campos editáveis de **título da figura** e **observação / fonte** e o botão "Copiar o trecho". O trecho não depende do comando `\brumare`, então a figura aparece no PDF mesmo sem a definição no preâmbulo (o comando curto continua como alternativa).
- Enviar ao CapivaTeX: a janela pede também a **largura** e manda, junto com o PNG, o arquivo `figuras/brumare/nome.tex` com o ambiente `figure` pronto (título, fonte, largura, rótulo); no CapivaTeX 1.10.1 ou mais novo, `\brumare{nome}` usa esse arquivo, e o aplicativo antigo continua recebendo só o PNG.
- Edição da legenda: ao desmarcar uma curva no menu de edição, ela some do gráfico e da legenda da figura (e da figura exportada ou enviada), mas continua na lista do menu para ser marcada de novo. Antes ficava na legenda, apagada.
- Tutorial (seção 17.1, 6 idiomas) e textos da interface (6 idiomas) atualizados.

## 3.5.2 — dezembro de 2026
- "Enviar ao CapivaTeX" em cada figura: nos cartões de figura (Δρ) como botão laranja ao lado de PNG, SVG e JPG; nos demais gráficos como ícone na barra de ferramentas do gráfico (passe o mouse sobre ele). O nome da figura já vem sugerido (da aba ou do cartão) e a janela lista os projetos abertos no CapivaTeX, instalado ou na web. O nome sugerido na aba atual usa a aba (por exemplo `fig-bands`).
- Tutorial (seção 17.1, nos 6 idiomas): passo a passo do envio de figuras ao CapivaTeX com `\brumare{nome}`, onde cada coisa funciona e o que fazer quando o CapivaTeX não está aberto.
- Figuras de Δρ (e das demais abas com cartão de figura): os botões "PNG (alta resolução)", "SVG (vetorial)" e "JPG" ficavam quase apagados (texto claro sobre fundo claro). Agora têm o laranja do programa, ícone de download e realce ao passar o mouse, nos temas claro e escuro.

## 3.5.1 — dezembro de 2026
- Integração automática com o CapivaTeX instalado: "Enviar ao CapivaTeX" procura o aplicativo aberto (servidor local em 127.0.0.1, portas 47831 a 47835) e grava a figura em `figuras/brumare/` do projeto; `\brumare{nome}` no texto a mostra, sem baixar nem arrastar. Funciona no BrUMaRe instalado e na versão web, e junto com o CapivaTeX web (mesmo site). Sem nenhum dos dois aberto, o botão continua baixando o PNG. Requer o CapivaTeX 1.10.0.

## 3.5.0 — dezembro de 2026
- Foto do autor: vem junto do programa (`assets/autor.png`) e aparece na aba Sobre e no painel da conta, sem depender da internet; se faltar, usa a foto do GitHub e por último as iniciais.
- Edição separada do menu: os controles de edição dos gráficos, das figuras e da exportação ficam num painel flutuante à direita ("Editar e exportar"), com o nome da aba em destaque. O menu lateral mostra "Controles da aba" com o nome da aba atual.
- Botões de download (figuras, dados .dat/.txt/.csv/.bib, zip) em destaque, com o degradê das cores do sistema e ícone de download.
- Integração com o CapivaTeX: botão "Enviar ao CapivaTeX". Escolha o projeto, dê um nome à figura (por exemplo `fig-dos`) e ela vai para `figuras/brumare/` do projeto; no texto, `\brumare{fig-dos}` mostra a figura no lugar da citação. Funciona na versão web (mesmo site do CapivaTeX); no programa instalado, o botão baixa o PNG para arrastar ao editor.

## 3.4.8 — dezembro de 2026
- PyPI: as imagens do README (logo e capturas de tela) usam endereços absolutos e aparecem na página do projeto; antes os caminhos relativos mostravam imagens quebradas. O logo é uma só imagem, e os links para `docs/`, `vendor/` e `tests/` apontam para o GitHub.

## 3.4.7 — dezembro de 2026
- Aba Sobre: o bloco "Baixar a versão" (Windows portátil e instalador, macOS, Linux e Python/PyPI, com os links da versão e o comando `pip install`) aparece antes do histórico de versões, em seis idiomas.
- Linha de comando: `brumare --log` mostra os mesmos links de download antes do histórico.

## 3.4.6 — dezembro de 2026
- Linux nativo: programa para Linux (x86_64) em `BrUMaRe-<versão>-Linux-x86_64.tar.gz`, com `instalar.sh` (sem sudo), atalho no menu e os comandos `brumare-gui` e `brumare`. A janela abre em Chrome, Chromium, Edge ou Brave em modo aplicativo; sem nenhum deles usa o pywebview e, por último, o navegador padrão. Novo workflow `linux.yml` e job `linux` em "Publicar versão".
- Builds do Windows, macOS e Python voltam a funcionar: os scripts de `tools/` (montar_app.py, log_build.py e outros) tinham sido apagados do repositório e foram restaurados.
- Conflitos de merge que sobraram em brumare.py, pyproject.toml, CITATION.cff, brumare.bib, brumare.iss e README foram removidos.
- Instalação no Python 3.10: o moyopy (simetria) só é exigido no Python 3.11 ou mais novo; no 3.10 a simetria fica indisponível, o resto funciona.
- Testes: a saída do Node é lida como UTF-8, o que corrige 2 falhas no Windows (Γ e ↑ lidos como cp1252).

## 3.4.5 — dezembro de 2026
- Edição de gráficos nos Controles: o editor de título, eixos, fonte, fundo, grade, legenda e tabela de curvas agora fica integrado ao painel ⚙ Controles para todas as abas de bandas e DOS (Bandas, DOS e PDOS, Bandas + DOS, Bandas com peso e Bandas projetadas), com o botão ✎ Editar gráfico como atalho direto.
- Bandas com peso e projetadas: opção de juntar todas as projeções em um único gráfico (em Controles e na barra rápida acima do gráfico), com ordenação por peso total, controle de opacidade, espessura/traço/cor individuais por curva e curva editável "bandas de fundo"; no Python, novas opções --fat-layout {paineis,unico,ambos}, --fat-opacidade e --sem-bandas-fundo.
- Publicação web direta do repositório via GitHub Pages (.github/workflows/pages.yml) em brunohdmacedo.tech/brumare/, sem duplicação no repositório do site pessoal.


## 3.4.4 — dezembro de 2026
- Bandas: spin ↑ em laranja e spin ↓ em roxo, as cores da logo e do site (web, Python, Windows, macOS e Linux).
- Quantum ESPRESSO: lê a saída do projwfc.x na pasta do cálculo e passa a ter PDOS (elemento, camada, orbital m, átomo) e bandas com peso e projetadas, como o CASTEP e o VASP. Funciona com e sem spin e com spinores (página e Python). Conferido: a soma dos pesos de cada estado é o |ψ|² que o próprio projwfc.x escreve. Novos testes em tests/test_qe_projwfc.py, com arquivos do aiida-quantumespresso.
- Todos os dados de MgH₂ (castep_MgH2_Fe, bader_MgH2_Fe, exemplos e figuras mgh2_*) citam o TCC do autor (UNILA, 2025).
- Guia e README: quais programas têm bandas com peso e projetadas (CASTEP, VASP e Quantum ESPRESSO) e por que os outros não têm.

## 3.4.3 — dezembro de 2026
- Bandas: spin ↑ em preto e spin ↓ em laranja (o laranja da logo e do site; no tema escuro, branco e laranja-claro), para os dois spins se destacarem.
- DOS e PDOS: opção de preencher a área sob cada curva com a mesma cor da linha, com 40 % de opacidade (painel na página; --preencher no Python). Começa desligada.
- Nova aba "Bandas com peso", ao lado das bandas: cada banda vira uma faixa cuja espessura é proporcional ao peso da projeção (elemento, orbital ou átomo), grossa onde a contribuição é maior e fina onde é menor. No Python, as figuras *_fatbands já usam a espessura da linha.
- Painéis flutuantes: Controles, Conta/Contato e o editor do gráfico (agora flutuante, com o botão "✎ Editar gráfico") têm um X para fechar; Esc fecha todos.
- Citações: o TCC do autor (handle do DSpace da UNILA) como origem dos dados do CASTEP do MgH₂:Fe; JPEG XL (ISO/IEC 18181-1:2022, Sneyers et al. 2025, libjxl) no .bib e no Citar quando a figura sai em .jxl. O codificador embutido foi conferido: é o do @jsquash/jxl 1.3.0.
- Auditoria interna: o código Bader não tem nada em comum com o pybader, e as cargas diferem 0,0008 e em média (docs/AUDITORIA-PLAGIO.md, seção 6). Cores t2g/eg trocadas pelas da paleta do site.

## 3.4.2 — dezembro de 2026
- Auditoria de originalidade e origem (docs/AUDITORIA-PLAGIO.md): código, texto e visual comparados com sumo, pymatgen, ASE, PyProcar, cclib, seekpath e phonopy. Nada copiado; coincidências só de uma linha (argparse, matplotlib) e as tabelas publicadas de Setyawan e Curtarolo. Texto sem nenhum trecho em comum com o sumo. Ferramentas em tools/auditoria/.

- Cores dos elementos nas estruturas agora vêm do esquema "VESTA" do pymatgen (109 elementos, MIT, com crédito); as da 3.4.0 tinham 20 diferenças.
- Licenças que faltavam em vendor/licencas (moyo, libjxl, jSquash, pymatgen) e vendor/LEIAME.md reescrito com todos os componentes e tabelas de terceiros.
- tests/data/ORIGEM.md com a origem de todas as pastas de teste, conferida pelo hash dos arquivos.
- README: licença GPL-3.0-or-later explicada (o texto antigo sugeria escolher uma) e nova seção "Trabalhos relacionados e inspiração"; raios covalentes citados (Cordero et al., 2008).

## 3.4.1 — dezembro de 2026
- Cores da logo e do site nas figuras (web, Python, Windows e macOS): bandas com spin ↑ em verde e spin ↓ em roxo (tracejado); DOS e PDOS com vermelho, roxo, laranja, verde e azul (orbitais s, p, d, f em vermelho, roxo, laranja e verde); a DOS total continua em preto.
- Todas as figuras de estrutura (3D e projeções 2D, na página e no Python) usam as cores dos elementos do VESTA.

## 3.4.0 — dezembro de 2026
- Novo visual das figuras de bandas, DOS, PDOS e bandas projetadas, no estilo do Origin (web, Python, Windows e macOS): moldura mais grossa, marcas para dentro nos quatro lados com marcas secundárias, legenda com moldura preta, bandas em preto (spin ↓ em vermelho tracejado) e paleta de cores puras (vermelho, azul, verde, magenta, oliva, azul-marinho…) no lugar da paleta anterior. O preenchimento sob as curvas da DOS agora começa desligado (continua no painel).
- Estrutura 3D: átomos como esferas sombreadas, com brilho e volume, nas cores do VESTA, e ligações como cilindros de duas cores (metade de cada átomo); sem ligações metal–metal, como no VESTA. Vale para a aba Estrutura 3D e densidade, a Comparação e as duas abas de Δρ. O nome do átomo continua aparecendo ao passar o mouse.
- Nenhum número mudou; as funções de salvar figuras e dados são as mesmas.

## 3.3.0 — dezembro de 2026
- Fônons e vibrações de outros programas, na aba Fônons da página e no Python, igual em todas as versões (web, linha de comando, janela do Python, Windows e macOS):
  · Quantum ESPRESSO: matdyn `.freq` (caminho) e a DOS `.phdos`/`matdyn.dos`; com a saída do pw.x na pasta, os pontos do caminho ganham nome. Sem malha, a termodinâmica sai da DOS escrita pelo programa.
  · VASP: `vasprun.xml` com IBRION = 5–8 (frequências em Γ da célula ou supercélula, com o fator do phonopy).
  · SIESTA: o vibra (`SystemLabel.bands` com o `.vectors`, ou só o `.vectors`).
  · ABINIT: a saída do anaddb, com a separação LO-TO em Γ.
  · Moléculas: frequências e intensidades IV (e Raman no Gaussian e no ORCA) das saídas do Gaussian, ORCA, NWChem e Psi4, e o `vibspectrum` do xtb/Turbomole. A termodinâmica mostrada é a vibracional, por mol de moléculas; a saída também continua aberta nas abas eletrônicas.
- Nomes dos pontos especiais em redes cúbicas (sc, fcc, bcc) em qualquer base primitiva (por exemplo a do Quantum ESPRESSO), quando o programa não escreve os rótulos.
- Conferido com os números que os próprios programas escrevem: energia de ponto zero do Gaussian (0,177131 Ha), do ORCA (0,17649693 Eh) e do xtb (0,161236859 Eh), e entropia e Cv vibracionais do Gaussian a 298,15 K. A página e o Python leem os mesmos números (testes em tests/test_fonons.py; arquivos e licenças em tests/data/fonons/ORIGEM.md).
- Linha de comando: uma saída de molécula ou um vasprun.xml com frequências gera a análise eletrônica e, na subpasta fonons/, a de vibrações; uma pasta só de fônons (por exemplo .freq + .phdos + saída do pw.x) vai direto para os fônons. A janela do programa instalado (Análise local) aceita esses arquivos, e o autoteste do Windows e do macOS confere o módulo de fônons.
- Guia e README: tópico Fônons com os arquivos e os comandos de cada programa.

## 3.2.0 — dezembro de 2026
- Fônons: nova aba Fônons (web, Python, Windows e macOS) que lê o .phonon do CASTEP e o band.yaml/mesh.yaml do phonopy. Mostra a dispersão de fônons e a DOS de fônons, avisa sobre modos imaginários e calcula a termodinâmica harmônica (energia de ponto zero, F, S, Cv e E em função de T, por mol de células). Quando o CASTEP escreveu as intensidades, mostra também os espectros IV e Raman em Γ.
- Os números da termodinâmica são iguais aos do thermal_properties.yaml do phonopy para o mesmo mesh.yaml, e a página e o Python dão os mesmos valores (testes novos em tests/test_fonons.py, com arquivos reais do Euphonic, do PDielec e do exemplo de NaCl do phonopy; origem em tests/data/fonons/ORIGEM.md).
- Linha de comando: `brumare seed.phonon` ou `brumare --fonons band.yaml,mesh.yaml`, com --fon-unidade (cm-1, THz, meV), --fon-sigma, --fon-fwhm, --fon-tol e --fon-tmax. Salva figuras, .dat (dispersão, DOS, F/S/Cv/E, IV, Raman), o resumo .txt e o .bib (Refson et al. 2006 ou Togo e Tanaka 2015, e Baroni et al. 2001).
- Guia: tópico Fônons (de quais arquivos, passo a passo no CASTEP e no phonopy, como interpretar os modos imaginários, a ZPE e a correção de ΔH, e os cuidados da aproximação harmônica); phonopy na lista de programas.
- AGENTS.md: instruções e estado do projeto para continuar o trabalho no Antigravity (lido desde a versão 1.20.5) e em outros editores com IA (Codex, Cursor)..
- Artigo para o JOSS (paper/paper.md) atualizado para a 3.2.0.

## 3.1.0 — dezembro de 2026
- Guia interativo no lugar da aba Teoria: um tópico para cada análise (Bandas, DOS e PDOS, Bandas + DOS, Bandas projetadas, Estrutura 3D e densidade, Δρ, Zona de Brillouin, Defeito e termodinâmica, Comparação, Análise, Análise local), para os 21 programas e para as funções (salvar figuras e dados, editor, citar, nuvem, linha de comando). Cada análise diz de quais arquivos precisa, o passo a passo (com caixas para marcar), como interpretar as saídas e os cuidados de física; tem busca e botão para abrir a aba. A teoria com as equações continua no Guia, em "Teoria e equações", e cada tópico leva à seção certa.
- Botão "?" na barra de abas: abre o Guia no assunto da aba em que se está.
- Cuidados de física escritos no Guia: gap de Kohn–Sham (LDA/GGA) subestimado; DOS do caminho não representa o cristal; massa efetiva só ao longo do caminho; energia de formação só para defeitos neutros, sem correção de tamanho finito; ΔH e T_d sem energia de ponto zero; Bader com densidade de valência; Δρ depende da referência; HOMO–LUMO não é o gap fundamental.
- As duas abas de diferença de densidade agora se chamam "Δρ: números" e "Δρ: figuras".
- Com dados abertos, a abertura da página fica compacta e a página rola até as abas (os resultados aparecem sem rolar, também no celular).
- Barra de gaps quebra em linhas no celular; o seletor de idioma mostra o nome inteiro (no celular, só a sigla).
- Tutorial: a seção "Programas suportados" lista os 21 programas com arquivos e como gerar (antes dizia só CASTEP, VASP e SIESTA); numeração das seções corrigida nos 6 idiomas (sem 12b e 18b).
- pyproject: Python 3.9 ou mais novo (o mesmo testado no CI) e palavras-chave com os 21 programas.
- Auditoria completa do programa em docs/AUDITORIA-3.1.md (física, software, interface e publicação).
- Nada muda nos cálculos nem nas funções de salvar figuras e dados.

## 3.0.7 — dezembro de 2026
- Aplicativo próprio para macOS: BrUMaRe.app para Macs com Apple Silicon (M1, M2, M3...), num .dmg com atalho para Aplicativos, a linha de comando (brumare-cli) e instruções. Gerado e testado num Mac pelo GitHub Actions (autoteste do app e análise real com a linha de comando) e publicado no Release junto com o Windows e o Python. Para montar num Mac: bash packaging/macos/montar_mac.sh.
- No macOS, a janela usa primeiro o motor do próprio sistema (WebKit, o do Safari); Chrome ou Edge em modo aplicativo ficam como reserva.
- README: instalação no Mac e a foto do autor, que agora vem do GitHub.
- Primeira abertura: no Windows, "Mais informações → Executar assim mesmo" no SmartScreen; no macOS, se aparecer "está danificado", `xattr -cr /Applications/BrUMaRe.app` (no LEIA-ME do .dmg, nas notas do Release e no site).

## 3.0.6 — dezembro de 2026
- A página aparece antes das bibliotecas de gráficos (3,5 MB): Plotly e JSZip carregam com "defer" e, se o CDN falhar, vendor/reserva.js usa o segundo CDN ou as cópias de vendor/ (também abrindo o index.html direto do disco). Com o CDN fora do ar, no teste de celular do Lighthouse, a primeira pintura caiu de 17,0 s para 6,6 s.
- Fontes JetBrains Mono e Space Grotesk em WOFF2 só com os caracteres usados: 187 KB → 59 KB e 137 KB → 40 KB.
- Acessibilidade: contraste do tema claro dentro do WCAG AA (ciano, âmbar, botão ⚙ Controles, rodapé); links no meio do texto sublinhados; a área de arrastar arquivos tem o nome acessível igual ao texto que aparece.
- Site: a cópia do BrUMaRe leva as fontes e a reserva local do Plotly/JSZip (fim dos erros 404 em /brumare/vendor/).

## 3.0.5 — dezembro de 2026
- Foto do autor igual à do GitHub na aba Sobre (página, programa local e executável) e no painel 👤, com nome e vínculo; sem internet, ficam as iniciais.

## 3.0.4 — dezembro de 2026
- Menu igual no site brunohdmacedo.tech e no BrUMaRe (página, tutoriais e programa local): Início, Sobre, Pesquisa, Laboratório, BrUMaRe, Tutorial, Trajetória, Produção, GitHub e Contato, cada página com sua cor e seu ícone.
- BrUMaRe no menu com as cores do logo (Br, UM, a, Re), nos temas escuro e claro.
- Menu definido num só lugar (tools/menu.py, cópia em site/tools/menu_comum.py).

## 3.0.3 — dezembro de 2026
- Controles (Dados, janela, projeção…) num painel flutuante aberto pelo botão "⚙ Controles": a tela fica para os resultados.
- Botão 👤 ao lado da troca de tema abre um painel flutuante com visualizações, acessos e downloads (contadores públicos e downloads das versões no GitHub), o contato por e-mail e "Salvar na nuvem".
- Salvar na nuvem: os gráficos desenhados e um resumo vão para o Google Drive ou o OneDrive do usuário depois do login, cifrados no próprio computador com AES-256-GCM (chave PBKDF2-SHA-256 de uma senha só do usuário); também dá para salvar o arquivo cifrado no computador e abri-lo de volta.
- Contato: formulário que abre o e-mail do usuário já preenchido.

## 3.0.2 — dezembro de 2026
- Todos os programas da lista da 3.0.1: OpenMX (.out, .BANDDAT1/2, .DOS.Tetrahedron/.Gaussian), DFTB+ (band.out, detailed.out, geo_end.gen, dp_dos), CRYSTAL (saídas do SCF e do properties, BAND.DAT, DOSS.DAT, fort.25), WIEN2k (.struct, .scf, .energy, .spaghetti_ene, .klist_band, .dos1ev), GPAW (.gpw em tar e .gpw2/ULM, lidos sem o GPAW instalado, também na página), Wannier90 (.win, _band.dat, _band.kpt, .eig, -dos.dat, .wout), NWChem, Psi4 e xtb (moléculas).
- DOS do programa: a DOS que o próprio programa escreve (ABINIT _DOS, FHI-aims KS_DOS_total, Elk/exciting TDOS.OUT, OpenMX, DFTB+, CRYSTAL, Wannier90) aparece como curva tracejada ao lado da DOS do BrUMaRe, sem reescala; a linha de comando grava dos_programa.dat.
- Rótulos do caminho escritos pelo programa também no OpenMX (Band.kpath), no CRYSTAL (BAND) e no Wannier90 (kpoint_path).
- PDOS do WIEN2k (.dos*ev) e spin do OpenMX, WIEN2k, GPAW, NWChem e Psi4; spinores do OpenMX (NC) e do WIEN2k (energyso).
- Moléculas com números diferentes de orbitais nos dois spins (ex.: NWPW só com os ocupados) sem erro: o gap fica indefinido quando faltam os vazios.
- Citação (.bib) com OpenMX, DFTB+, CRYSTAL, WIEN2k, GPAW, Wannier90, NWChem, Psi4 e xtb.
- Testes com arquivos reais de todos os novos programas, conferindo valores com as saídas (gap do xtb, VBM do CRYSTAL, fort.25 contra DOSS.DAT) e a página contra o Python (136 testes).

## 3.0.1 — dezembro de 2026
- Novos programas: CP2K (.bs, .pdos, .out), ABINIT (.abo, um cálculo por dataset), FHI-aims (band*.out, control.in, geometry.in, saída e PDOS), Elk e exciting (EIGVAL.OUT, bandstructure.dat, PDOS_S*_A*.OUT, INFO.OUT, input.xml), Gaussian (.log, .fchk) e Molden.
- Um cálculo por pasta: a página e a linha de comando (brumare pasta/) reconhecem os arquivos pelo nome e pelo conteúdo.
- Rótulos de alta simetria escritos pelo próprio programa (CP2K, FHI-aims, exciting) no lugar dos automáticos.
- E_F sempre o do programa: FHI-aims soma o μ às bandas (que vêm como E − μ); Elk/exciting somam o EFERMI.OUT; ABINIT usa o do SCF no dataset de bandas.
- Spin colinear do Elk/exciting separado em up e down; spin–órbita (ocupação 1 por banda) contado certo nos gaps.
- Citação (.bib) com CP2K, ABINIT, FHI-aims, exciting, Elk, Gaussian e Molden.
- Testes com arquivos reais dos próprios programas e de bibliotecas abertas (tests/data/programas), conferindo os gaps com os das saídas e a página contra o Python (110 testes).

## 2.0.3 — dezembro de 2026
- Correção: o programa para computador não abria a janela no Windows (travava no WebView2 via pythonnet, sem erro).
- Janela nova: o Edge (Windows) ou o Chrome/Chromium (Linux) em modo aplicativo, sem barra de endereço; pywebview fica de reserva e o navegador padrão por último.
- Tudo local: páginas, bibliotecas e análise em Python servidas em 127.0.0.1, com chave de acesso; nenhum pedido à internet, nem a foto da aba Sobre.
- Versão de computador com cara de programa: selo "programa local · sem internet", menu só com BrUMaRe e Tutorial; links da internet abrem no navegador do sistema.
- Análise local: resultados ao lado dos arquivos (nunca na pasta do programa); janelas de abrir e salvar do próprio sistema.
- Windows portátil: na primeira vez oferece criar atalhos (ou `BrUMaRe.exe --atalhos`); o .zip portátil é o download recomendado.
- `--teste-janela` e `--motor auto|app|webview`; o GitHub testa a janela de verdade antes de publicar. Registro mais completo em brumare.log.

## 2.0.2 — dezembro de 2026
- Correção: no console do Windows (cp1252), o autoteste e o programa para computador paravam ao escrever planos como (1̄10).
- Publicação em um passo: Actions → "Publicar versão" pergunta a versão e publica PyPI, .exe e Release juntos.
- Release no GitHub com instalador, versão portátil (.zip), .whl e .tar.gz, e as notas do CHANGELOG.
- PyPI: versão já publicada é pulada em vez de dar erro 400.

## 2.0.1 — dezembro de 2026
- Caixa "Nível de Fermi em 0 eV" nas abas de bandas e DOS; desmarcada, sem ajuste (`--ef-zero` na linha de comando).
- Todos os gaps no topo das abas de bandas e DOS: efetivo (E_N+1 − E_N), total, direto mínimo, matriz hospedeira (E_CBM − E_VBM), puro e corrigido.
- Gap da matriz hospedeira pelas projeções (bandas com > 20 % no dopante = níveis de defeito), com a lista dos níveis no gap; também na Análise, na Comparação e no resumo.txt.
- Nova aba "Δρ em 2D e 3D": planos marcados ou digitados, ex. (110) e (-110), uma figura grande por plano.
- Abas em quatro grupos: eletrônica | estrutura e densidade | defeito e comparação | Análise, Teoria e Sobre (separadas, no fim).
- Gráfico de deslocamentos ao lado das opções da aba Defeito; opções 3D da Comparação numa coluna própria.
- Análise: coluna de rótulos sem quebra letra a letra; malha do SCF indicada como malha, não como caminho k.
- Visual do site: cores, fontes locais, cabeçalho, topo com bandas animadas; logos anteriores animadas (polvo e M) e descrição em forma de terminal.
- Correção: figuras de Δρ com muitos planos estouravam a pilha do JavaScript.
- Web, programa para computador, .exe e linha de comando na mesma versão.
- Histórico de todas as versões: `brumare --log` (ou `--log 1.3`) e aba Sobre.

## 1.52.00 — dezembro de 2026
Revisão com dados reais de MgH₂ puro e MgH₂:Cu (CASTEP), com foco em rigor físico.
- **Malha do SCF não vira "estrutura de bandas":** um .bands com os k-pontos da malha Monkhorst-Pack (não um caminho) é detectado (Python: `eh_malha`; página: `isMeshK`). As bandas, Bandas + DOS e bandas projetadas não são desenhadas; a DOS, o gap na malha e E_F continuam. Massas efetivas não são calculadas na malha.
- **Gap total com spin:** passa a ser min(CBM) − max(VBM) nas energias absolutas dos dois spins. Antes usava E − E_F de cada spin, o que dava gap negativo quando E_F↑ ≠ E_F↓ (momento de spin fixo; MgH₂:Cu: −0,017 eV → 0,367 eV).
- **Polarização em E_F:** "não definida" quando E_F está no gap dos dois spins (N(E_F) viria só do alargamento σ).
- **Massas efetivas:** valores acima de 5 mₑ são marcados como banda plana (nível localizado do defeito ou banda dobrada da supercélula), não massa de portador livre.
- **Δρ com rigor:** a diferença de densidade só é calculada com a mesma célula (|ΔL|/L ≤ 10⁻³); posições atômicas diferentes (> 0,02 Å fora do sítio do defeito) geram aviso explícito; a mesma densidade dos dois lados é recusada. `--diff-forcar` / "Forçar com células diferentes" calcula mesmo assim, marcado como não recomendado.
- **Separação dos cálculos pelo conteúdo:** uma densidade cujo número de elétrons não bate com o .bands do mesmo nome vira um cálculo separado, com aviso (ex.: a densidade de MgH₂:Cu salva como `mgh2.den_fmt`). Defeito, referência e Δρ são escolhidos pela composição (MgH₂:Cu × MgH₂) e as legendas usam a composição.
- **Referências:** `--gerar-referencias` também escreve `<seed>_densidade` (single point do próprio defeito para gravar a densidade) e fixa `SPIN` no .param (spin do cálculo original no defeito; 0 no hospedeiro).
- Abas Bandas/DOS escolhem por padrão o cálculo com caminho e projeções; a comparação usa ρ(defeito) − ρ(puro) como a aba de Δρ.
- Δρ: duas densidades idênticas (ex.: o .den_fmt e um CHGCAR convertido dele) são recusadas, e a aba lista os cálculos carregados sem densidade (ex.: MgH₂:Cu só com bandas).
- Arquivos carregados depois completam o cálculo de mesmo nome (ex.: `mgh2Cu.den_fmt` num segundo envio vai para `mgh2Cu`, com a estrutura dele) em vez de criar "mgh2Cu (2)" sem estrutura; `seed_CHGCAR` e `seed.CHGCAR` são reconhecidos (página e Python, que também lê CHGCAR sem nome padrão, como a saída do den2vasp); arquivos ignorados aparecem no aviso.
- Δρ bloqueada mostra o botão "Mostrar mesmo assim (prévia)"; figuras forçadas levam a marca "PRÉVIA" (página e Python).
- Comparação: DOS e bandas de cálculos com E_F↑ ≠ E_F↓ num eixo comum aos dois spins (antes cada spin era deslocado pelo seu E_F); malha do SCF fora do painel de bandas.
- Novas traduções (6 idiomas); `tools/densidade_teste.py` (par sintético só para o CI do Windows); 83 testes.

## 1.51.00 — dezembro de 2026
- **Diferença de densidade pronta para artigo:** Δρ = ρ(defeito) − ρ(puro) (ou o sentido inverso, `--diff-sign`) em mapas 2D nos planos (110) e (1̄10) que passam pelo defeito e em 3D (isosuperfícies ±iso e os mesmos planos coloridos por Δρ). Mesma escala de cor nos dois planos, contornos geométricos (cheio +, tracejado −), átomos do plano com rótulos da 1.ª camada, eixos em Å com as direções cristalográficas, painel (a)–(d) para artigo.
- Linha de comando: `brumare seed --puro puro.den_fmt` gera tudo em PNG/TIFF a 600 dpi, PDF e SVG, os dados de cada plano (.dat), malhas das isosuperfícies (.obj para Blender/ParaView), cena 3D interativa (.html), Δρ em CHGCAR para o VESTA e uma legenda sugerida em português e inglês. Opções `--diff-planes`, `--diff-lim`, `--diff-iso`, `--diff-box`, `--diff-janela`, `--diff-escala symlog`, `--diff-cmap`, `--diff-rotulos`, `--diff-elev/--diff-azim`, `--diff-dpi`, `--diff-formatos`.
- Site e programa: novo bloco "Figura para artigo (2D + 3D)" na aba de diferença de densidade, com os mesmos planos, escala e contornos, e exportação PNG 4× + SVG. O sentido padrão passa a ser ρ(defeito) − ρ(puro), igual ao Python.
- Cada plano sai em figura própria (2D e 3D) com cores azul–branco–vermelho vivas (padrão `vivo`; também bwr, RdBu, coolwarm), controle de contraste (`--diff-contraste` / menu *Contraste*) e, no site, botões PNG de alta resolução (escala 5), SVG e JPG em cada figura.
- Autoteste do programa instalado verifica as figuras 2D/3D; novo teste automatizado com Δρ conhecido (81 testes).

## 1.50.01 — novembro de 2026
- **Programa para Windows refeito e testado:** compilação em pasta (PyInstaller --onedir) com pythonnet/WebView2; autoteste e análises reais executados no próprio Windows do GitHub antes de gerar o instalador; registro de erros (`brumare.log`) e mensagens na tela; alternativa automática pelo navegador se faltar o WebView2.
- **Aba "Análise local"** (só no programa instalado, Windows, Linux e macOS): motor Python completo direto do disco, lotes de pastas, vários formatos, pastas recentes, "Salvar como" nativo e diagnóstico (`--diagnostico`, `--autoteste`).
- **Identificação pelo conteúdo:** cada cálculo é nomeado pelos átomos da célula (MgH₂:Ni, MgH₂:Cu, Fe₂O₃), com defeito provável em supercélulas; arquivos com o mesmo nome em pastas diferentes nunca se sobrescrevem; títulos automáticos nas figuras.
- **Nova identidade visual:** o polvo dentro da bruma, cada braço uma aplicação do sistema.

## 1.3.0 — novembro de 2026
- **Aba Zona de Brillouin** (site, aplicativo e `--zona-brillouin` na linha de comando): 1.ª zona por construção de Wigner–Seitz, tipo de rede pela forma da zona com tolerância de simetria, pontos e caminhos de Setyawan–Curtarolo, malhas Monkhorst–Pack e entradas prontas para CASTEP, VASP, Quantum ESPRESSO e SIESTA.
- **Simetria e estruturas:** grupo espacial, Wyckoff e células padronizadas pelo moyo (spglib) no site e no Python; leitura de CIF, POSCAR, .cell, XSF, QE e XYZ; biblioteca com 51 materiais da literatura; busca no COD; todas as 14 redes de Bravais (25 casos de Setyawan–Curtarolo), conferidas ponto a ponto contra o pymatgen.
- **Interface modernizada:** abas com ícones, notificações, tela de boas-vindas e atalhos de teclado (tecla ?).
- **PDF de teoria completa** (`docs/teoria/teoria-brumare.pdf`).
- **Bader com refinamento das bordas** (near-grid; Tang, Sanville e Henkelman, 2009): diferença média para o pybader cai de 0,013 para 0,0008 e por átomo. Na linha de comando é o padrão; o navegador mantém a atribuição on-grid, mais rápida.
- **Correção do gap:** tesoura (Δ informado ou gap de referência) e modelo empírico PBE → G₀W₀ (Morales-García, Valero e Illas, 2017), no site, no aplicativo e na linha de comando.
- **Nível de Fermi:** energias originais por padrão, com linha traço-ponto e valor de E_F; a opção E − E_F continua disponível.
- **Quantum ESPRESSO e ORCA:** leitura de `data-file-schema.xml` e de saídas `.out` (moléculas, com gap HOMO–LUMO e cálculos com spin).
- **Formatos de figura:** PNG, JPG, JXL (JPEG XL, sem perdas idêntico ao PNG), WEBP, SVG e "todos" (.zip); `--format` aceita vários e `--qualidade` ajusta JPG/WEBP/JXL.
- **Seis idiomas:** interface, tutorial (página e PDF), portfólio e ajuda `-h` em português, inglês, espanhol, francês, italiano e latim.
- **Testes automatizados** (pytest, 80 testes) e **comparação com pymatgen, sumo, sisl, cclib e pybader** (`tools/comparar_ferramentas.py`), executados por integração contínua.
- Nome oficial **BrUMaRe** (Brillouin-zone Utilities for Materials Research) e nova logo.

## 1.2.0
- Aplicativo de computador (mesma interface do site, offline), instalador para Windows e pacote `pip install brumare`.
- Leitura de VASP e SIESTA; comparação entre cálculos de programas diferentes; citação automática (.bib).

## 1.1.0 e anteriores
- Ferramenta web e script Python para CASTEP: bandas, DOS, PDOS, bandas projetadas, defeitos, termodinâmica e densidade de carga.
