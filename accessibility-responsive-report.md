# Relatório de responsividade e acessibilidade do cabeçalho

**Projeto:** Reinar Marketing  
**Data do teste:** 15 de dezembro de 2026  
**Escopo:** cabeçalho, logo, menu mobile e seletor de idiomas nas 98 páginas públicas.

O cabeçalho ficou estável em desktop, portrait mobile e landscape mobile. As bandeiras foram reduzidas no desktop para 14×10 px. No mobile, elas permanecem em 20×14 px e os botões mantêm uma área vertical de toque de 48 px.

## Matriz de telas testadas

| Tela | Estado verificado | Resultado |
|---|---|---|
| 1440×900 | Desktop, menu completo, logo, bandeiras e CTA | Aprovado; bandeiras visualmente proporcionais em 14×10 px |
| 667×375 | Landscape mobile | Aprovado; logo e botão do menu permanecem alinhados |
| 568×320 | Landscape mobile compacto | Aprovado; cabeçalho sem quebra visual |
| 375×667 | Mobile portrait | Aprovado; logo e botão do menu dentro da área útil |
| 320×568 | Mobile compacto | Aprovado; breakpoint específico evita overflow do seletor expandido |

Em telas de até 360 px, o seletor usa quatro opções de 56 px com 6 px de distância. O conjunto ocupa aproximadamente 242 px. A área interna disponível do menu em uma tela de 320 px é de aproximadamente 272 px. O seletor cabe sem rolagem horizontal.

Em landscape mobile, a largura interna é maior que a do modo portrait compacto. O conjunto padrão de 308 px cabe nas larguras testadas de 568 px e 667 px.

## Testes de acessibilidade no cabeçalho

### Contraste

Os contrastes foram calculados com a fórmula de luminância relativa da WCAG 2.2. O critério de contraste mínimo usado é o 1.4.3. [1]

| Elemento | Cores | Contraste | Resultado AA |
|---|---|---:|---|
| Links de navegação | `#536078` sobre `#ffffff` | 6,34:1 | Passa |
| Link ativo e azul principal | `#0443cf` sobre `#ffffff` | 7,75:1 | Passa |
| Logo e texto escuro | `#152039` sobre `#ffffff` | 16,18:1 | Passa |
| Texto do CTA | `#ffffff` sobre `#152039` | 16,18:1 | Passa |
| Coral sobre branco | `#ff6341` sobre `#ffffff` | 2,95:1 | Atenção |
| Coral sobre navy | `#ff6341` sobre `#152039` | 5,48:1 | Passa |

O coral sobre branco é usado principalmente como detalhe visual, linha decorativa e destaque de eyebrow. Se o texto coral for tratado como texto informativo normal, deve ser escurecido para atingir 4,5:1. Os nomes dos idiomas continuam em texto e não dependem apenas da cor das bandeiras.

### Tamanho de toque

- O botão do menu mobile tem 48×48 px.
- Cada idioma tem altura mínima de 48 px no mobile.
- Cada idioma tem altura mínima de 32 px no desktop.
- O tamanho desktop supera o mínimo de 24×24 px previsto para Target Size (Minimum) da WCAG 2.2. [2]
- O tamanho mobile supera o mínimo de 24×24 px e se aproxima da recomendação prática de 44 px para interfaces touch.
- O foco visível foi reforçado com contorno de 3 px e deslocamento de 3 px em links e botão do menu. [3]

### Semântica e identificação

As bandeiras são SVG inline com `aria-hidden="true"` e não substituem os nomes textuais `PT-BR`, `EN`, `ES` e `DE`. Cada opção permanece um link independente. A solução funciona sem biblioteca externa, imagem remota ou dependência de fonte de ícones.

## Carregamento em conexões móveis lentas

As bandeiras não são carregadas via CDN. Cada página contém quatro SVGs inline, portanto o seletor não cria requisições DNS, TLS, HTTP ou HTTP/2 adicionais.

O conjunto dos quatro SVGs ocupa aproximadamente 1.479 bytes antes da compressão. Esse peso faz parte do HTML inicial e pode ser reduzido por gzip ou Brotli no servidor. Em uma conexão móvel lenta, eliminar quatro requisições externas é mais relevante do que o pequeno acréscimo no HTML.

A auditoria encontrou 98/98 páginas com SVG inline, zero referências a FlagCDN, Twemoji, CDNJS ou unpkg para bandeiras e zero emoji Unicode no seletor. As rotas principais continuaram respondendo com HTTP 200.

O carregamento das fontes Google continua sendo uma dependência externa separada. Ela não é necessária para desenhar as bandeiras e não participa do carregamento dos SVGs.

## Ajustes aplicados

- Bandeiras desktop reduzidas de 18×12 px para 14×10 px.
- Bandeiras mobile mantidas em 20×14 px para leitura e reconhecimento em telas touch.
- Alvos desktop definidos com altura mínima de 32 px.
- Alvos mobile definidos com altura mínima de 48 px.
- `flex-shrink: 0`, `max-width`, `max-height` e `white-space` usados para evitar estiramento e quebra.
- Breakpoint de até 360 px mantido para celulares compactos.
- Foco visível adicionado ao menu e aos links.

## Referências

[1]: https://www.w3.org/TR/WCAG22/#contrast-minimum "WCAG 2.2 — 1.4.3 Contrast (Minimum)"
[2]: https://www.w3.org/TR/WCAG22/#target-size-minimum "WCAG 2.2 — 2.5.8 Target Size (Minimum)"
[3]: https://www.w3.org/TR/WCAG22/#focus-visible "WCAG 2.2 — 2.4.7 Focus Visible"
