# Checkpoint de responsividade, usabilidade, SEO, GEO e BTA — Reinar

**Data:** 15 de dezembro de 2026  
**Projeto:** `/home/ubuntu/reinar`  
**Stack:** HTML estático, CSS puro, JavaScript vanilla  
**Cobertura:** 103 páginas, 4 idiomas e 309 verificações renderizadas

## Parecer executivo

O site apresenta uma base visual consistente e uma estrutura técnica estável para continuar a evolução. As 103 páginas responderam com HTTP 200, possuem título, descrição, canonical, robots, JSON-LD e um único H1. A navegação raiz passou a incluir a página Equipe Reinar, e as páginas de equipe já oferecem imagens, cargos e entidades `Person` ligadas à organização.

O teste renderizado não encontrou imagens quebradas, ausência de `alt`, erros de JavaScript da página ou links de rede falhos. Não houve overflow em desktop ou mobile de 390 px. Foi encontrado um overflow horizontal de 21 pixels em `contato.html` no viewport de 320 px, causado por elementos de grid que não aceitavam encolhimento. A correção foi aplicada com `min-width: 0` no grid e no formulário. A medição direcionada depois da correção deixou apenas 1 pixel de arredondamento no documento, sem elemento de conteúdo fora da viewport.

Os maiores riscos atuais não são visuais. Eles estão na operação de aquisição: os cinco formulários continuam com `mailto:`, o `dataLayer` P0 ainda não está carregado nas páginas reais, não existe endpoint de captação conectado e a estrutura de Schema ainda está concentrada em `WebPage`/`CollectionPage`. Por isso, o site está navegável e indexável em nível básico, mas a jornada “ser encontrada, entendida, escolhida, diagnosticada e relacionada” ainda não é mensurável de ponta a ponta.

Não foi executado Lighthouse, PageSpeed Insights ou coleta de Core Web Vitals de campo neste checkpoint. Portanto, LCP, INP e CLS devem ser classificados como não medidos, e não como aprovados.

## Inventário medido

| Item | Resultado | Leitura |
|---|---:|---|
| Páginas HTML | 103 | Cobertura total do inventário atual. |
| Páginas com `title` | 103 | Base técnica presente. |
| Páginas com `meta description` | 103 | Base técnica presente. |
| Páginas com canonical | 103 | Base técnica presente. |
| Páginas com robots | 103 | Base técnica presente. |
| Páginas com um H1 | 103 | Nenhuma ausência ou duplicidade detectada. |
| Páginas com JSON-LD | 103 | Presença ampla, qualidade ainda desigual. |
| Hreflang | 100 | Os três documentos legais da raiz não possuem alternates. |
| URLs no sitemap | 103 | Coincide com o manifesto de rotas. |
| Rotas no manifesto | 103 | Coincide com o sitemap. |
| Links internos ausentes | 0 | Nenhum alvo interno quebrado foi detectado no script estático. |
| Respostas HTTP renderizadas | 309/309 em 200 | Todas as rotas testadas responderam corretamente. |
| Imagens quebradas | 0 | Nenhuma imagem falhou no navegador. |
| Imagens sem `alt` | 0 | Cobertura atual adequada no HTML renderizado. |
| Overflow desktop 1366 px | 0 páginas | Sem problema estrutural detectado. |
| Overflow mobile 390 px | 0 páginas | Sem problema estrutural detectado. |
| Overflow compacto 320 px | 1 antes da correção | `contato.html`; corrigido com `min-width: 0`. |

## Resultado do teste renderizado

O teste percorreu cada rota em três larguras: 1366 × 768, 390 × 844 e 320 × 700. Foram avaliados status HTTP, overflow horizontal, imagens quebradas, `alt`, erros de console, erros de página, requisições falhas, formulários, camada de dados e alvos interativos.

### Desktop

As 103 páginas responderam com status 200. Não houve overflow, imagem quebrada, ausência de `alt`, erro de página ou requisição falha. Foram registradas mensagens de console em 77 páginas. A causa predominante foi uma resposta HTTP 400 de recurso externo durante a renderização; isso não interrompeu o carregamento da página. Existe também uma ocorrência isolada de recurso 404 no conjunto de testes, que deve ser investigada antes do próximo release.

O detector de alvos apontou links de navegação com altura visual de 32 pixels em desktop. A regra de 44 × 44 pixels deve ser aplicada aos controles de toque em mobile. Para desktop, essa medição é uma recomendação de ergonomia, não um bloqueio de usabilidade com mouse.

### Mobile de 390 pixels

As 103 páginas responderam com status 200. Não houve overflow, imagem quebrada ou erro de página. As 12 mensagens de console foram respostas 400 de recurso externo. O menu mobile e o seletor de idiomas não produziram alvos abaixo do limite definido pelo teste.

### Celular compacto de 320 pixels

As 103 páginas responderam com status 200. `contato.html` apresentou `scrollWidth` de 341 pixels antes da correção. A causa foi a largura mínima automática de itens dentro do grid `.split`, que fazia o formulário e o card lateral excederem a área útil.

Foi adicionada a correção:

```css
.split > * {
  min-width: 0;
}

.contact-form,
.contact-form label {
  min-width: 0;
}
```

Após a correção, o iframe do mapa ficou com 288 pixels de largura e os elementos do formulário passaram a respeitar o container. Restou apenas 1 pixel de arredondamento no `scrollWidth`, sem elemento de conteúdo real excedendo a viewport. O teste deve ser repetido em uma execução completa antes de considerar o item encerrado.

## CX, UX e UI

### Pontos positivos

A identidade visual é consistente entre hero, cards, botões, cabeçalho, rodapé e páginas institucionais. A narrativa visual apresenta o caminho “aparecer, entender e escolher”, o que cria uma sequência coerente entre descoberta e ação.

O site possui skip link, foco visível, navegação mobile, seletor de idiomas, imagens com texto alternativo e CTA recorrente. A página de equipe agora apresenta a liderança com contexto textual e imagens reais. A página Dúvidas possui imagem no hero e perguntas visíveis associadas ao conteúdo semântico.

### Pontos a melhorar

O menu raiz agora contém “Equipe Reinar”, mas a execução renderizada usada no checkpoint foi iniciada antes dessa alteração. O próximo teste deve confirmar o link nos menus de todas as versões.

Os documentos legais ainda não têm `hreflang`. Isso não prejudica o layout, mas quebra a uniformidade da arquitetura multilíngue e deve ser tratado como P1 técnico.

Há 37 títulos com menos de 30 caracteres. Isso não significa automaticamente erro, mas indica oportunidade de melhorar contexto semântico, diferenciação entre páginas e desempenho de snippets. A maior parte das descrições tem entre 39 e 150 caracteres e não apresentou excesso no teste simples.

A associação de imagens e textos está boa, mas as fotos individuais da equipe ainda são PNGs de aproximadamente 488–504 KB. A conversão para WebP ou AVIF e o uso de `srcset` podem reduzir o custo de carregamento sem mudar o design.

## SEO técnico

### Situação atual

O sitemap, o manifesto de rotas e os arquivos HTML estão alinhados em 103 rotas. Não foram encontrados links internos ausentes no teste estático. Todas as páginas têm canonical e um H1.

Os três documentos legais da raiz são a principal lacuna de `hreflang`. Os títulos traduzidos também precisam de uma revisão editorial, especialmente páginas alemãs e algumas páginas de serviço com títulos curtos.

### Prioridades

1. Corrigir `hreflang` ou retirar essas páginas legais do conjunto multilíngue de forma intencional, mantendo a decisão documentada.
2. Revisar títulos por idioma com foco em intenção, serviço e localização quando a localização fizer parte da busca.
3. Validar reciprocidade dos alternates e canonical localizada nas quatro versões.
4. Adicionar `BreadcrumbList` sistemático às páginas internas.
5. Consolidar o grafo `Organization`/`LocalBusiness`/`WebSite`/`WebPage` nas páginas reais, não somente nos modelos.

## GEO e Schema.org

A auditoria estática encontrou 91 `WebPage`, 5 `CollectionPage` e 1 `AdvertisingAgency`. Os tipos `Organization`, `Service` e `FAQPage` ainda não estão distribuídos em todas as páginas onde são relevantes.

A página Equipe recebeu uma estrutura mais rica com `CollectionPage`, `Organization` e dois nós `Person`, ligados por `worksFor`. A página Dúvidas recebeu `FAQPage` com as seis perguntas visíveis. Essas duas implementações são referências para a expansão.

### Próxima arquitetura recomendada

A Home e as páginas institucionais devem compartilhar IDs estáveis:

```text
https://reinarmarketing.com.br/#organization
https://reinarmarketing.com.br/#website
URL-canônica#webpage
URL-canônica#breadcrumb
```

Cada página de solução deve acrescentar:

```text
URL-canônica#service
```

O `Service` deve apontar para o mesmo `Organization` por `provider`. O `FAQPage` deve existir somente quando as perguntas e respostas estiverem visíveis. Reviews devem ser marcados somente quando forem reais, específicos, autorizados e publicados no conteúdo. Não usar `AggregateRating` para tentar gerar estrelas autodeclaradas para a própria Reinar.

## BTA e CRO

A jornada atual tem boa intenção de conteúdo, mas ainda não forma uma máquina operacional de captação.

| Ponto | Situação | Impacto |
|---|---|---|
| CTA de contato | Presente em várias páginas | Há caminho de ação, mas falta medição. |
| WhatsApp | Presente em 103 páginas | Canal direto disponível. |
| Diagnóstico | Interface existente | O fluxo atual altera DOM e não envia lead. |
| Formulários | 5 | Todos ainda usam `mailto:`. |
| Endpoint | Não conectado | Não há confirmação operacional nem `lead_id`. |
| Página de obrigado | Não confirmada como fluxo real | Falta estado de conclusão mensurável. |
| GTM/GA4 | Não carregados nas páginas reais | `generate_lead` ainda não aparece na operação publicada. |
| UTMs | Especificadas em documentação | Captura e persistência ainda precisam ser integradas. |
| Consentimento | Previsto no modelo | Falta conectar ao fluxo real de tags. |

### Ordem BTA recomendada

**P0:** substituir `mailto:` pelo endpoint real, bloquear duplicidade, devolver `lead_id`, criar página de obrigado e carregar o módulo `reinar-data-layer.js` junto ao GTM.

**P1:** instrumentar CTA, WhatsApp, diagnóstico, seleção de idioma, interesse em serviço e profundidade de rolagem. Persistir first touch e last touch conforme consentimento.

**P2:** conectar estados comerciais do CRM com `qualify_lead`, `working_lead` e `close_convert_lead`, usando integração server-side sem enviar PII ao GA4.

## Acessibilidade e usabilidade

O checkpoint confirmou `alt` presente nas imagens renderizadas, foco visível no CSS e skip link. O menu mobile tem área de interação ampliada para os idiomas. Os formulários, porém, devem ser revisitados quando o endpoint for integrado para garantir mensagens de erro associadas aos campos, estado de envio, reenvio e leitura por tecnologia assistiva.

Recomenda-se executar uma auditoria WCAG com teclado e leitor de tela nas páginas Home, Serviços, Dúvidas, Equipe e Contato. O teste estático não mede contraste real, ordem de foco, nome acessível em todos os controles ou comportamento com zoom de 200%.

## Desempenho e imagens

O teste atual não mediu LCP, INP ou CLS em condições de campo. A presença de `width` e `height` nas imagens da equipe reduz risco de layout shift, mas a confirmação depende de medição real.

As ações técnicas recomendadas são:

- converter retratos PNG para WebP ou AVIF;
- gerar versões de 480, 720 e 900 pixels;
- usar `srcset` e `sizes` nos retratos;
- manter a foto principal do hero prioritária;
- manter retratos abaixo da dobra com `loading="lazy"`;
- reduzir imagens de fundo quando não forem essenciais para compreensão;
- medir a página Equipe e Contato no PageSpeed Insights;
- acompanhar dados de campo no Search Console quando houver volume suficiente.

## Matriz de prioridades

| Pilar | Item | Impacto | Esforço | Prioridade | Critério de aceite |
|---|---|---|---|---|---|
| BTA | Endpoint real no lugar dos 5 `mailto:` | Alto | Alto | P0 | Formulário retorna `lead_id`, envia uma vez e redireciona. |
| BTA | GTM + GA4 `generate_lead` | Alto | Médio | P0 | Evento aparece no Preview e no DebugView sem PII. |
| BTA | Página de obrigado | Alto | Baixo | P0 | Sucesso e erro têm estados diferentes e mensuráveis. |
| SEO | Grafo institucional nas páginas reais | Alto | Médio | P1 | IDs estáveis e referências por `@id` em todas as páginas-chave. |
| GEO | `Service` nas 12 soluções | Alto | Médio | P1 | Conteúdo marcado existe visivelmente em cada landing page. |
| GEO | `FAQPage` nas páginas com FAQs | Médio | Baixo | P1 | Perguntas e respostas coincidem com o HTML. |
| SEO | `hreflang` dos documentos legais | Médio | Baixo | P1 | Alternates válidos, recíprocos ou decisão explícita de não localizar. |
| Performance | WebP/AVIF + `srcset` da equipe | Médio | Médio | P1 | Redução de peso sem perda visual relevante. |
| UX | Revisão WCAG com teclado e leitor de tela | Alto | Médio | P1 | Sem bloqueios de foco, nome acessível ou contraste crítico. |
| SEO | Títulos curtos em 37 páginas | Médio | Médio | P1 | Cada título descreve intenção e idioma da rota. |
| Performance | PageSpeed e Core Web Vitals | Alto | Médio | P1 | LCP, INP e CLS medidos em laboratório e campo. |
| CRO | Eventos de microconversão | Médio | Médio | P2 | CTA, WhatsApp, diagnóstico e idioma aparecem nos relatórios. |
| GEO | Conteúdo editorial com autores e entidades | Médio | Médio | P2 | Artigos têm autoria, data, entidade e respostas diretas. |

## Critérios de aceite do checkpoint

O checkpoint de responsividade está aprovado para continuidade quando:

- todas as 103 rotas respondem com 200;
- não existem imagens quebradas ou `img` sem `alt`;
- não há overflow real em 1366, 390 e 320 pixels;
- o menu Equipe Reinar aparece na versão raiz e os menus traduzidos mantêm seus equivalentes;
- o Schema dos pontos principais passa por validação sintática;
- os formulários permanecem classificados como não operacionais até o endpoint real ser conectado;
- Core Web Vitals permanecem explicitamente como não medidos até executar Lighthouse/PageSpeed e dados de campo.

## Artefatos de evidência

- [Auditoria estática em JSON](./qa-static-audit-2026-12-15.json)
- [Auditoria renderizada em JSON](./qa-rendered-audit-2026-12-15.json)
- [Captura de Contato em 320 px](./qa-contato-320.png)
- [Especificação de Schema e rastreamento](./tracking-schema-spec.md)
- [Configuração GTM de `generate_lead`](./gtm-generate-lead-setup.md)
- [Plano de QA do GA4 DebugView](./qa-leads-ga4-debugview.md)

## Conclusão

A base do site está responsiva nas larguras testadas e não apresenta falhas generalizadas de carregamento ou navegação. A próxima melhoria de maior impacto não é uma mudança estética ampla. É a conexão entre conteúdo, formulário, endpoint, consentimento, GTM, GA4 e CRM. Essa integração transforma a boa experiência visual em uma jornada mensurável, com capacidade de identificar o que trouxe a pessoa, qual serviço despertou interesse, onde o diagnóstico foi concluído e quais contatos avançaram.

### Fontes de referência

- [Google Images — práticas recomendadas](https://developers.google.com/search/docs/appearance/google-images)
- [Google Local Business structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business)
- [Google Business Profile — ranking local](https://support.google.com/business/answer/7091)
- [Web Vitals](https://web.dev/articles/vitals)
