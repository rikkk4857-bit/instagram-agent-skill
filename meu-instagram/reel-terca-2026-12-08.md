# Reel de terça, 8 de dezembro · PROVA · antes e depois

Publicar: **10:00 em Lisboa (7:00 em Brasília)**. É feriado em Portugal.
Formato: sem rosto. Gravação de ecrã do telemóvel + texto no ecrã.
Voz off opcional (o texto no ecrã sozinho já conta a história).
Gerado com `/ig-reel`. Nada foi publicado.

---

## ⚠️ Antes de gravar: troque pelos seus dados reais

O roteiro usa números de exemplo. **Não publique com eles.** Use um site que
você fez de verdade e meça antes e depois (PageSpeed Insights ou um
cronómetro no telemóvel).

| no roteiro | troque por |
| --- | --- |
| `8 segundos` | quanto o site antigo demorava a abrir |
| `2 segundos` | quanto o site novo demora |
| `clínica` | o tipo de negócio do cliente (restaurante, cabeleireiro...) |
| `outubro` | quando era o site antigo |
| `as fotos`, `5 MB`, `200 KB` | **a única coisa** que mudou de verdade e os números dela |

Se o que mudou não foram as fotos (por exemplo: tirou um vídeo pesado, mudou
de alojamento, refez o site do zero), diga-me e eu reescrevo o meio. Uma só
mudança: se forem três, a transformação deixa de ser credível.

---

## Ganchos (pontuados)

```
  80.8  STRONG  "O teu site demora 8 segundos. O teu cliente não espera 3."
                no ecrã: 8 SEGUNDOS A ABRIR
  63.2  OK      "Um botão escondido custava 40 marcações por mês a esta clínica."
                no ecrã: 1 BOTÃO = 40 MARCAÇÕES
  52.2  OK      "Outubro contra agora. Só mudei o que carrega primeiro."
                no ecrã: OUTUBRO / AGORA
```

Escolhido o primeiro: o número entra logo na 1ª palavra útil, fala direto com
o dono do negócio ("o teu site") e o corte visual antes/depois faz o resto.

> Nota honesta: o `hookscore.py` só reconhece palavras de tensão em inglês,
> por isso pontuei a tradução fiel de cada gancho. Em português a nota sai
> mais baixa por causa do idioma, não do gancho.

---

## Roteiro (voz off ou só legenda)

```
O teu site demora 8 segundos.
O teu cliente não espera 3.
Volta ao Google e marca no vizinho que abriu à primeira.
Este era o site da clínica em outubro.
8 segundos.
Mudei uma coisa.
As fotos.
Cada uma pesava 5 MB,
e agora nenhuma passa dos 200 KB.
Este é hoje.
2 segundos.
Não mexi em mais nada.
Comenta SITE e eu digo-te quantos segundos demora o teu.
```

## O que mostrar em cada parte (beat sheet)

| tempo | fala | no ecrã (imagem) | texto no ecrã |
| --- | --- | --- | --- |
| 0:00 | O teu site demora 8 segundos. | site antigo a carregar no telemóvel, ecrã branco, cronómetro a correr | **8 SEGUNDOS A ABRIR** |
| 0:02 | O teu cliente não espera 3. | cronómetro passa os 3 s, fica vermelho | **O CLIENTE NÃO ESPERA 3** |
| 0:04 | Volta ao Google e marca no vizinho... | dedo a voltar atrás, resultados do Google, toca noutro negócio | **VAI PARA O VIZINHO** |
| 0:08 | Este era o site da clínica em outubro. | gravação do site antigo, scroll lento | **OUTUBRO** |
| 0:11 | 8 segundos. | resultado do PageSpeed / cronómetro parado no 8 | **8,0 s** |
| 0:12 | Mudei uma coisa. | corte seco para o computador | **1 MUDANÇA** |
| 0:13 | As fotos. | pasta com as imagens | **AS FOTOS** |
| 0:14 | Cada uma pesava 5 MB, | tamanho dos ficheiros antigos em destaque | **5 MB CADA** |
| 0:16 | e agora nenhuma passa dos 200 KB. | tamanho dos ficheiros novos | **200 KB** |
| 0:18 | Este é hoje. | corte para o site novo no telemóvel | **HOJE** |
| 0:19 | 2 segundos. | abre logo, cronómetro para no 2 | **2 SEGUNDOS** |
| 0:20 | Não mexi em mais nada. | scroll rápido no site novo, mesmo design | **SÓ ISTO** |
| 0:22 | Comenta SITE e eu digo-te... | site novo parado + seta a apontar para os comentários | **COMENTA "SITE"** |

O último texto repete "segundos" e "demora" do gancho, por isso o vídeo volta
ao início sem costura (loop). Revisões contam como alcance grátis.

### Regras de gravação

- **Texto dentro da zona segura** (vídeo 1080x1920): nada acima de y=230,
  nada abaixo de y=1440, e os 230 px da direita livres. É onde ficam a
  legenda, os botões e o nome do áudio.
- **O texto do gancho aparece no frame 1**, não depois de uma pausa.
- **Legendas queimadas no vídeo** do início ao fim: a maioria vê sem som.
- **Muda a imagem a cada linha.** Nenhum plano parado mais de 4 segundos.
- **Esconda os dados do cliente** (nome, telefone, morada) se ele não
  autorizou aparecer. Ou peça autorização: "posso mostrar o antes e depois
  do teu site?" quase sempre recebe um sim.

---

```
REEL PRONTO
gancho:       #13 Antes e Depois (corte visual) + linha falada, 80.8 STRONG
duração:      25,4 s em 13 beats a 165 ppm (alvo 25 s, nenhum beat acima de 4 s)
no ecrã:      13 cartões, todos com 5 palavras ou menos
humanizador:  0 artefactos (sem travessões, aspas curvas ou caracteres invisíveis)
              painel: 56 REVIEW (ver nota abaixo)
legenda:      próximo passo, /ig-caption
```

> Sobre o 56 REVIEW: das cinco verificações do `detect.py`, três dão 100
> (números concretos, zero vocabulário de IA, zero marcas tipográficas). As
> duas baixas não se aplicam bem aqui: VOICE conta contrações e pronomes
> **em inglês** ("I'm", "you"), por isso fica sempre em 30 num texto em
> português; BURSTINESS mede variação de frases em texto corrido, e um
> roteiro de Reel é curto de propósito. Leia o roteiro em voz alta uma vez:
> esse é o teste que importa.

**Próximo passo:** responda "sim" para eu registar no histórico
(`log.md`, usado depois pelo `/ig-audit`), mande os seus números reais para
eu ajustar, ou diga "legenda" para eu escrever o texto do post.
