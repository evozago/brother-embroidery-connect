---
name: matriz-de-bordado
description: Cria matrizes de bordado (.pes) para a Brother BP1530L no padrão da bordadeira — roupa infantil, ponto cheio de borda a borda com base de volume, sem amontoar pontos nos cruzamentos, avesso fino. Use sempre que pedirem bordado, matriz, .pes, nome/letreiro, flor, laço, aplique, conserto de rasgado/mancha ou posição no bastidor.
---

# Matriz de bordado — padrão da casa

Quem pede é bordadeira, **sem conhecimento técnico**. Fale em português simples, direto,
questione o que estiver estranho e seja proativo (sugira o que melhora o resultado).

## 1. Como trabalhar (sempre nesta ordem)

1. **Imagem primeiro, .pes depois.** Mostre uma prévia (de preferência desenhada em cima da
   foto da peça/bastidor que ela mandar) e só gere o .pes depois que ela aprovar.
   Quando houver dúvida de estilo, mostre 2 a 6 opções lado a lado.
2. **Confira medidas antes de bordar:** diga largura × altura em cm, tempo aproximado,
   número de cores e a ordem das linhas.
3. **Desconfie do ditado por voz:** "25 minutos" quase sempre é **25 mm**; "12 minutos" = 12 mm.
   Na dúvida, siga com mm e avise.
4. Antes de entregar, rode **`scripts/conferir_furos.py`** no .pes (ver item 4) e olhe a prévia
   aumentada procurando buraco, ponto solto ou parte desconectada.
5. Entregue: .pes + imagem de prévia + ordem das cores + passo a passo na máquina.
6. Quando ela disser que já está bordando, **não mexa mais no arquivo** que ela recebeu.

## 2. A máquina — Brother Innov-is BP1530L

- Bastidores: **26 × 16 cm** (extragrande), **18 × 13 cm** (grande), 10 × 10 cm, 2 × 6 cm.
- O bastidor encaixa do **lado esquerdo** da máquina; na tela o desenho do 18×13 e do 26×16
  aparece **em pé**. Se a foto dela mostra o bastidor deitado, gire o desenho e diga quanto
  mover com as setas (mm para direita/esquerda e para cima/baixo).
- A máquina **centraliza** o desenho sozinha. Ajuste fino: tela de configurações de bordado →
  setas de mover.
- **Tecla de teste** (quadradinho tracejado, manual pág. 33 e 44): leva a agulha aos cantos e ao
  centro do **retângulo** do desenho — não percorre o formato. Se ela precisar ver o formato
  no tecido, ofereça um **contorno de alinhavo** (pontos de ~5 mm) como 1ª cor.
- **Tecla de ponto inicial**: alinha um canto do desenho com uma marca feita no tecido.
- Corte de ponto saltado automático (ligado). Para texto miúdo o manual indica agulha 75/11
  ponta bola.
- Formato do arquivo: **PES versão 6**, origem no canto (0,0), comandos (corte/salto) na posição
  da agulha, **nome de linha sem acento** (acento embaralha as cores dentro do .pes).

## 3. Material — roupa infantil

Algodão, linho, tule, jeans, toalha. A roupa é lavada muito e encosta na pele:
- Nada de ponto longo que engancha: **ponto cheio até ~6,5 mm** (7 mm no máximo); acima disso
  dividir a parte ou usar preenchimento.
- **Avesso fino e macio**: não empilhar camadas sem necessidade (ver item 4).
- Entretela: algodão/jeans → de rasgar; **tule/organza → solúvel tipo tecido** por baixo e
  **plástico solúvel por cima**; toalha → plástico solúvel por cima.
- Agulha 75/11 em tecido fino, **90 em jeans**. Tule e peças delicadas: velocidade baixa
  (350–400 ppm) e trava mais aberta (1,4 mm) para não picotar.
- Renda solta (FSL): 2 camadas de entretela solúvel tipo tecido, mesma linha em cima e na
  bobina, **tudo emendado numa peça só** (nada de bolinha/pétala solta — desmancha ao lavar).

## 4. Pontos — regras que não podem falhar

**Ponto cheio (cetim)**
- Cada ponto vai **de uma borda à outra**; nunca espetar no meio do traço.
- Densidade: uma passada a cada **0,40 mm** (ida e volta = 0,2 mm entre linhas) — fecha sem
  aparecer tecido e sem engrossar o avesso. Compensação de puxada 0,12–0,15 mm.
- Traço mínimo **1,2 mm** (letra fina some no tecido — caso "Pedro Antônio"). Engrossar 0,3 mm.
- Pontos menores que 0,3 mm são descartados (a máquina embola).

**Base (volume)**
- Base **pelas bordas** do traço (ida por um lado, volta pelo outro), escondida sob o cetim.
- Para mais volume: **zigue-zague aberto** de base no sentido do cetim antes de fechar.
- Relevo forte sem EVA: **enchimento** = carreiras no comprimento, 0,5 mm para dentro da borda
  (2 camadas) e por cima cetim fechado de borda a borda (`padded_column` em `scripts/pecas.py`).
- Conserto de rasgado/tecido frágil: base forte = contorno por dentro + grade cruzada a 0,8 mm
  + zigue-zague; no tule, rede de ida e volta a 1,4 mm.

**Cruzamentos e pontos de encontro (o que quebra agulha)**
- **Nunca** fazer várias partes começarem/terminarem no mesmo ponto. Laço com 4 partes se
  encontrando no meio ficou com **143 furos** num círculo de 1,5 mm e **quebrou a agulha**.
- As partes param **~3 mm antes do centro**; o nó/miolo cobre esse espaço, **leve** (sem
  enchimento, cetim a 0,24 mm).
- Flores: pétalas passam **de uma para outra em volta do miolo** (não voltam ao centro); o
  cetim da pétala para um pouco antes da base; o miolo cobre.
- Estrela/pernas: cada perna termina no centro e já sai a próxima, sem empilhar enchimento.
- Viagem da agulha **nunca por cima do que já foi bordado**: corta e pula.
- **Conferir sempre:** `python3 .claude/skills/matriz-de-bordado/scripts/conferir_furos.py arquivo.pes`
  → até ~70 furos (círculo 1,5 mm) OK; 70–90 atenção; >90 refazer.

**Avesso e puxado**
- Não sobrepor preenchimentos inteiros; folhas e flores encostam, não se cobrem por completo.
- Trava (nó) de 3 pontinhos de 0,4 mm no início/fim de cada trecho; corte entre peças distantes.
- Linha de marcação/contorno de referência: **pontos compridos (~4 mm)**, fáceis de desmanchar,
  feita **antes** de tudo (ex.: contorno branco de todas as estrelas primeiro).

## 5. Estilo e preferências

- Cores do enxoval/colete: branco, miolo amarelo ou mostarda, rosa, rosa-clarinho, verde folha,
  azul jeans. Laço rosa com enchimento. Coração tracejado grosso = 3 passadas lado a lado em
  ponto triplo.
- Florzinhas: margarida (12–14 pétalas) e florzinha de 5 pétalas com folhinhas; quando é para
  esconder mancha, **flores soltas, sem hastes**, juntinhas em cima da mancha e espaçadas nas
  beiradas (lúdico, nada de buquê ou galhos).
- Nomes: gerador `lettering.py` (fontes em `fonts/`). Preferida: **Parisienne** com traço
  reforçado; alternativas fáceis de bordar: Norican, Courgette, Dancing Script, Yellowtail.
  Datas na mesma altura que ela pedir (ex.: 0,9 ou 1,3 cm), números sem encostar.
  Exemplo: `python3 lettering.py "Heloísa" --fonte parisienne --largura 60 --altura 15`.
  Nomes compostos em linhas separadas com `\n` quando pedido.
- Estrelas: cada perna em cetim de borda a borda até o centro; em grupo, contorno branco de todas
  primeiro; arranjo solto e girado quando for para colete.

## 6. Ferramentas no repositório

- `lettering.py` — texto → .pes (já segue as regras acima). Teste: `python3 test_lettering.py`.
- `scripts/pecas.py` — peças prontas em mm: `petal`, `daisy`, `flower5`, `leaf`, `disk`,
  `padded_column`, `thick_dashed`, `dashed`, `mask_satin`, `write(camadas, arquivo)` (várias
  cores, PES v6) e `render(arquivo)` (prévia PNG).
- `scripts/conferir_furos.py` — confere pontos sobrecarregados.
- Dependências: `pip install -r requirements-letreiro.txt`.
- Entregas vão em `designs/` (pasta fora do git).
