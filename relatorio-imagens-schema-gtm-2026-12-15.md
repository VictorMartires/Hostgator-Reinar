# Relatório técnico: imagens da equipe, Schema.org e `generate_lead`

**Projeto:** Reinar Marketing  
**Data:** 15 de dezembro de 2026  
**Escopo:** desempenho das imagens da equipe, grafo institucional, páginas de solução, GTM, GA4 e QA de captação

## Parecer executivo

A maior oportunidade de desempenho nas imagens da equipe está nos retratos PNG de Haidi Reinar e Neemias Steinle. Os arquivos originais tinham aproximadamente 504 KB e 488 KB. Foram geradas versões WebP responsivas entre 14 KB e 39 KB, mantendo os PNGs como fallback. A redução é suficiente para justificar o uso de `<picture>`, `srcset` e `sizes` nos cards de equipe.

O modelo de JSON-LD entregue usa um grafo único por página de solução. Ele relaciona a mesma entidade institucional da Reinar a `WebSite`, `WebPage`, `BreadcrumbList` e `Service`. O `Service` recebe `provider`, `serviceType`, `areaServed`, `audience`, `serviceOutput` e `availableChannel`. Os valores de serviço devem ser substituídos por conteúdo que exista na página visível.

O fluxo de `generate_lead` deve ser aprovado somente quando o endpoint aceitar o formulário, devolver `lead_id`, impedir duplicidade por `Idempotency-Key` e publicar no `dataLayer` um evento sem nome, e-mail, telefone, empresa ou texto livre. O GTM transforma esse evento em uma tag de evento GA4. A conversão só deve ser ativada depois da validação no GTM Preview e no GA4 DebugView.

## Artefatos entregues

- [Código HTML responsivo dos retratos](./templates/team-portraits-picture.html)
- [Grafo institucional e Service completo](./templates/institutional-service-graph-complete.html)
- [Configuração detalhada do GTM e GA4](./gtm-generate-lead-setup.md)
- [Plano anterior de QA do GA4 DebugView](./qa-leads-ga4-debugview.md)
- [Checkpoint geral de responsividade, SEO, GEO e BTA](./site-checkpoint-cx-ux-seo-geo-bta-2026-12-15.md)

## 1. Otimização das imagens da equipe

### Arquivos originais

| Imagem | Formato original | Dimensão original | Peso aproximado |
|---|---|---:|---:|
| Haidi Reinar | PNG | 900 × 777 | 504 KB |
| Neemias Steinle | PNG | 790 × 790 | 488 KB |

### Versões WebP geradas

| Imagem | Versão | Dimensão | Peso aproximado |
|---|---|---:|---:|
| Haidi Reinar | `haidi-reinar-480.webp` | 480 × 414 | 14 KB |
| Haidi Reinar | `haidi-reinar-720.webp` | 720 × 622 | 26 KB |
| Haidi Reinar | `haidi-reinar-900.webp` | 900 × 777 | 38 KB |
| Neemias Steinle | `neemias-steinle-480.webp` | 480 × 480 | 14 KB |
| Neemias Steinle | `neemias-steinle-720.webp` | 720 × 720 | 27 KB |
| Neemias Steinle | `neemias-steinle-900.webp` | 900 × 900 | 39 KB |

Os arquivos foram gerados com fallback para os PNGs originais. A versão de 900 pixels de Neemias mantém o limite da imagem original sem depender de uma ampliação real para o navegador.

### Implementação HTML

O snippet usa uma fonte WebP responsiva e um `<img>` de fallback. O navegador escolhe a largura adequada de acordo com o espaço indicado em `sizes`. Os retratos ficam com `loading="lazy"` porque aparecem abaixo do hero. A imagem principal da equipe pode continuar usando `fetchpriority="high"` quando for o maior elemento acima da dobra.

```html
<figure class="team-portrait">
  <picture>
    <source
      type="image/webp"
      srcset="
        /assets/team/haidi-reinar-480.webp 480w,
        /assets/team/haidi-reinar-720.webp 720w,
        /assets/team/haidi-reinar-900.webp 900w
      "
      sizes="(max-width: 680px) calc(100vw - 32px), 420px"
    >
    <img
      src="/assets/team/haidi-reinar.png"
      alt="Retrato de Haidi Reinar, CEO e Diretora Executiva da Reinar Marketing"
      width="900"
      height="777"
      loading="lazy"
      decoding="async"
    >
  </picture>
  <figcaption>Haidi Reinar — CEO e Diretora Executiva da Reinar Marketing.</figcaption>
</figure>
```

Para Neemias, trocar o nome do arquivo, o `alt`, a dimensão e a legenda:

```html
<figure class="team-portrait">
  <picture>
    <source
      type="image/webp"
      srcset="
        /assets/team/neemias-steinle-480.webp 480w,
        /assets/team/neemias-steinle-720.webp 720w,
        /assets/team/neemias-steinle-900.webp 900w
      "
      sizes="(max-width: 680px) calc(100vw - 32px), 420px"
    >
    <img
      src="/assets/team/neemias-steinle.png"
      alt="Retrato de Neemias Steinle, COO e Diretor de Operações da Reinar Marketing"
      width="790"
      height="790"
      loading="lazy"
      decoding="async"
    >
  </picture>
  <figcaption>Neemias Steinle — COO e Diretor de Operações da Reinar Marketing.</figcaption>
</figure>
```

O `alt` descreve a pessoa, o cargo e a relação com a empresa. Ele não deve repetir palavras-chave sem necessidade. A legenda amplia o contexto textual para usuários e sistemas de busca.

### Regras de carregamento

A foto geral da equipe no hero deve manter `width`, `height` e `decoding="async"`. Se for identificada como LCP, pode usar `fetchpriority="high"`. Os retratos individuais devem permanecer lazy. Não fazer preload dos seis arquivos, pois isso competiria com CSS, fontes e conteúdo inicial.

A medição final deve usar PageSpeed Insights e Lighthouse mobile. O checkpoint atual não mediu Core Web Vitals de campo. As metas de referência são LCP de até 2,5 segundos, INP de até 200 milissegundos e CLS de até 0,1.

## 2. Grafo institucional unificado

O modelo completo está em [institutional-service-graph-complete.html](./templates/institutional-service-graph-complete.html). Ele deve ser inserido no HTML inicial da página, não criado apenas depois de uma interação por JavaScript.

Os IDs estáveis são:

```text
https://reinarmarketing.com.br/#organization
https://reinarmarketing.com.br/#website
{{ CANONICAL_URL }}#webpage
{{ CANONICAL_URL }}#breadcrumb
{{ CANONICAL_URL }}#service
```

A relação semântica é:

```text
Organization / LocalBusiness
  ├── publisher → WebSite
  ├── provider → Service
  └── about → WebPage

WebPage
  ├── mainEntity → Service
  └── breadcrumb → BreadcrumbList
```

### Trecho institucional

```json
{
  "@type": ["Organization", "LocalBusiness"],
  "@id": "https://reinarmarketing.com.br/#organization",
  "name": "Reinar Marketing",
  "url": "https://reinarmarketing.com.br/",
  "logo": "https://reinarmarketing.com.br/assets/logo-reinar-marketing.webp",
  "image": [
    "https://reinarmarketing.com.br/assets/team/equipe-reinar.jpg",
    "https://reinarmarketing.com.br/assets/hero-production.jpg"
  ],
  "email": "contato@reinarmarketing.com.br",
  "telephone": "+55 47 99722-6971",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Rua Vinte Oito de Agosto, 887, Sala 1",
    "addressLocality": "Guaramirim",
    "addressRegion": "SC",
    "postalCode": "89270-000",
    "addressCountry": "BR"
  },
  "areaServed": {
    "@type": "Country",
    "name": "Brasil"
  },
  "sameAs": [
    "https://www.facebook.com/people/Reinar-Marketing/100083967930378",
    "https://br.linkedin.com/company/reinarmarketing",
    "https://www.youtube.com/watch?v=xpxrqKEG_c0",
    "https://www.tiktok.com/@reinarmarketing"
  ]
}
```

### Trecho WebSite e WebPage

```json
{
  "@type": "WebSite",
  "@id": "https://reinarmarketing.com.br/#website",
  "url": "https://reinarmarketing.com.br/",
  "name": "Reinar Marketing",
  "publisher": {
    "@id": "https://reinarmarketing.com.br/#organization"
  },
  "inLanguage": "pt-BR"
}
```

```json
{
  "@type": "WebPage",
  "@id": "https://reinarmarketing.com.br/lp-seo-google-ia.html#webpage",
  "url": "https://reinarmarketing.com.br/lp-seo-google-ia.html",
  "name": "SEO e GEO para empresas | Reinar Marketing",
  "description": "Organize sua presença para ser encontrado no Google e compreendido por mecanismos de IA.",
  "isPartOf": {
    "@id": "https://reinarmarketing.com.br/#website"
  },
  "about": {
    "@id": "https://reinarmarketing.com.br/lp-seo-google-ia.html#service"
  },
  "breadcrumb": {
    "@id": "https://reinarmarketing.com.br/lp-seo-google-ia.html#breadcrumb"
  },
  "inLanguage": "pt-BR",
  "mainEntity": {
    "@id": "https://reinarmarketing.com.br/lp-seo-google-ia.html#service"
  }
}
```

## 3. Schema de Service para páginas de solução

Cada uma das 12 páginas deve usar seu próprio `@id` de serviço. O conteúdo deve estar visível no HTML e ser equivalente ao JSON-LD.

```json
{
  "@type": "Service",
  "@id": "https://reinarmarketing.com.br/lp-seo-google-ia.html#service",
  "name": "SEO e GEO para empresas",
  "url": "https://reinarmarketing.com.br/lp-seo-google-ia.html",
  "description": "Organização técnica, editorial e semântica para aumentar a clareza da empresa em buscadores e mecanismos generativos.",
  "serviceType": "SEO e GEO",
  "provider": {
    "@id": "https://reinarmarketing.com.br/#organization"
  },
  "areaServed": {
    "@type": "Country",
    "name": "Brasil"
  },
  "audience": {
    "@type": "BusinessAudience",
    "audienceType": "Empresas que precisam ampliar sua presença em buscas"
  },
  "serviceOutput": {
    "@type": "Thing",
    "name": "Plano de presença orgânica e generativa"
  },
  "availableChannel": {
    "@type": "ServiceChannel",
    "serviceUrl": "https://reinarmarketing.com.br/lp-seo-google-ia.html",
    "servicePhone": {
      "@type": "ContactPoint",
      "contactType": "sales",
      "telephone": "+55 47 99722-6971"
    }
  }
}
```

Os valores devem ser adaptados às 12 soluções. Não copiar a mesma descrição para todas as páginas. O `serviceType`, o público, o entregável e as respostas diretas devem refletir cada solução.

### BreadcrumbList

```json
{
  "@type": "BreadcrumbList",
  "@id": "https://reinarmarketing.com.br/lp-seo-google-ia.html#breadcrumb",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Início",
      "item": "https://reinarmarketing.com.br/"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Serviços",
      "item": "https://reinarmarketing.com.br/servicos.html"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "SEO e GEO para empresas",
      "item": "https://reinarmarketing.com.br/lp-seo-google-ia.html"
    }
  ]
}
```

## 4. Evento `generate_lead`

### Contrato do frontend

O frontend publica o evento somente depois que o endpoint aceitar o lead:

```javascript
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: 'generate_lead',
  form_name: 'diagnostico_reinar',
  lead_id: response.lead_id,
  page_path: window.location.pathname,
  page_type: 'diagnostic',
  language: document.documentElement.lang || 'pt-BR',
  service_name: 'seo_geo',
  primary_need: 'seo',
  company_stage: 'growth'
});
```

O evento não deve carregar:

```text
name
email
phone
telephone
company
message
CPF
CNPJ
texto livre
```

### Variáveis no GTM

Criar variáveis de camada de dados versão 2:

| Nome | Chave |
|---|---|
| `DLV - form_name` | `form_name` |
| `DLV - lead_id` | `lead_id` |
| `DLV - page_path` | `page_path` |
| `DLV - page_type` | `page_type` |
| `DLV - language` | `language` |
| `DLV - service_name` | `service_name` |
| `DLV - primary_need` | `primary_need` |
| `DLV - company_stage` | `company_stage` |

### Acionador

Criar um acionador de evento personalizado:

```text
Nome: CE - generate_lead
Evento: generate_lead
Regra: todos os eventos personalizados
```

### Tag GA4

Criar uma tag:

```text
Nome: GA4 - generate_lead
Tipo: Google Analytics: evento do GA4
Nome do evento: generate_lead
Acionador: CE - generate_lead
```

Parâmetros:

| Parâmetro do evento | Variável |
|---|---|
| `form_name` | `{{DLV - form_name}}` |
| `lead_id` | `{{DLV - lead_id}}` |
| `page_path` | `{{DLV - page_path}}` |
| `page_type` | `{{DLV - page_type}}` |
| `language` | `{{DLV - language}}` |
| `service_name` | `{{DLV - service_name}}` |
| `primary_need` | `{{DLV - primary_need}}` |
| `company_stage` | `{{DLV - company_stage}}` |

O evento deve ser marcado como conversão somente depois do QA aprovado.

## 5. Plano de QA do GTM e GA4 DebugView

### Preparação

Usar um endpoint de homologação, uma propriedade GA4 de teste e uma versão de workspace do GTM. O formulário de teste deve aceitar dados fictícios. O endpoint deve retornar:

```json
{
  "ok": true,
  "lead_id": "ld_qa_001",
  "next_url": "/obrigado.html"
}
```

Não testar com dados pessoais reais. Registrar o hostname, a data, o navegador, o idioma e a versão do GTM usada.

### Cenário A — carregamento

1. Abrir o GTM Preview.
2. Acessar a página do formulário.
3. Confirmar `site_context`.
4. Conferir idioma, `page_path`, `page_type` e landing page.
5. Confirmar que não existem dados pessoais no `dataLayer`.

Resultado esperado: o contexto aparece uma vez por carregamento.

### Cenário B — início do formulário

1. Focar o primeiro campo.
2. Verificar `form_start` no Tag Assistant.
3. Remover o foco e voltar ao formulário.
4. Confirmar que o evento não duplica para a mesma interação inicial.

Resultado esperado: `form_start` aparece uma vez por formulário e não dispara conversão.

### Cenário C — envio aceito

1. Preencher o formulário com dados fictícios válidos.
2. Confirmar no Network o POST HTTPS para o endpoint.
3. Confirmar o header `Idempotency-Key`.
4. Confirmar resposta 200 ou 201.
5. Selecionar `generate_lead` no GTM Preview.
6. Confirmar a tag `GA4 - generate_lead` em **Tags Fired**.
7. Conferir `lead_id`, formulário, idioma e categorias controladas.
8. Confirmar o redirecionamento para `/obrigado.html`.
9. Confirmar `thank_you_view` na página de obrigado.

Resultado esperado: exatamente um `generate_lead` por lead aceito.

### Cenário D — erro de validação local

1. Enviar o formulário vazio ou com e-mail inválido.
2. Confirmar que o navegador mantém o usuário no formulário.
3. Confirmar foco no campo inválido.
4. Confirmar que não houve POST.
5. Confirmar que `generate_lead` não foi publicado.

Resultado esperado: nenhum lead e nenhuma conversão.

### Cenário E — erro 422

1. Fazer o endpoint retornar 422.
2. Confirmar mensagem segura no formulário.
3. Confirmar evento `form_error`.
4. Confirmar que a tag `GA4 - generate_lead` não disparou.

Resultado esperado: erro monitorado, sem conversão.

### Cenário F — erro 429, 5xx e timeout

Repetir o envio em três respostas distintas:

```text
429 — rate limit
500/503 — indisponibilidade do servidor
timeout — falha de rede
```

Resultado esperado: o botão volta a ficar disponível, o usuário recebe mensagem compreensível, `form_error` é enviado e `generate_lead` não é enviado.

### Cenário G — idempotência

1. Capturar uma requisição válida.
2. Repetir a mesma requisição com a mesma `Idempotency-Key`.
3. Conferir a resposta do endpoint.
4. Confirmar que o CRM não criou um segundo lead.
5. Confirmar que o GA4 não recebeu dois `generate_lead`.

Resultado esperado: um lead operacional e no máximo um evento de conversão.

### Cenário H — UTMs

Abrir uma janela anônima com:

```text
/diagnostico.html?utm_id=rmk-qa-001&utm_source=google&utm_medium=paid_search&utm_campaign=qa-lead&utm_source_platform=google_ads&utm_content=hero-a
```

Confirmar no `sessionStorage` e no payload do endpoint:

```text
first_touch_source = google
last_touch_source = google
utm_source = google
utm_medium = paid_search
utm_campaign = qa-lead
utm_id = rmk-qa-001
```

Navegar sem UTM e conferir que first touch permanece. Fazer nova entrada com outra campanha e confirmar atualização de last touch.

### Cenário I — GA4 DebugView

1. Abrir a propriedade GA4 de teste.
2. Acessar **Administrador > DebugView**.
3. Manter o Tag Assistant Preview conectado.
4. Executar os cenários de carregamento, início e sucesso.
5. Selecionar `generate_lead` no fluxo de eventos.
6. Conferir todos os parâmetros permitidos.
7. Pesquisar por `@`, `email`, `phone`, `telefone`, `name`, `message` e `company`.
8. Confirmar ausência de PII.
9. Conferir o `lead_id` técnico.
10. Repetir em PT-BR, EN, ES e DE.

O evento deve aparecer em poucos segundos no DebugView. A disponibilidade em relatórios históricos e a conversão podem levar mais tempo para processamento.

### Cenário J — conversão

Depois de todos os cenários anteriores:

1. Abrir **Administrador > Eventos**.
2. Confirmar que `generate_lead` foi recebido.
3. Marcar o evento como conversão.
4. Fazer um novo teste controlado.
5. Confirmar a conversão no relatório depois do processamento.

Não marcar `form_start`, `form_error`, `cta_click` ou `whatsapp_click` como conversão primária.

## Critérios de aceite

A entrega está aprovada quando:

- as versões WebP carregam no navegador moderno;
- o PNG é usado como fallback;
- `srcset` e `sizes` selecionam uma largura apropriada;
- imagens mantêm `width` e `height` coerentes;
- nenhuma foto quebra em desktop, mobile ou 320 px;
- o JSON-LD passa no Schema Markup Validator;
- `Service.provider` aponta para `#organization`;
- `Service` e `WebPage` usam o mesmo URL canônico;
- o conteúdo marcado existe visivelmente na página;
- um envio aceito cria exatamente um `generate_lead`;
- um envio recusado nunca cria `generate_lead`;
- `lead_id` é técnico e não identificável;
- nenhuma PII aparece no `dataLayer`, nos parâmetros GA4 ou na resposta do endpoint;
- a idempotência evita duplicidade;
- o evento aparece no GTM Preview e no GA4 DebugView;
- o fluxo funciona nos quatro idiomas;
- a conversão é ativada somente depois da aprovação do QA.

## Referências oficiais

- [Google Images — práticas recomendadas](https://developers.google.com/search/docs/appearance/google-images)
- [Google Local Business structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business)
- [Google — políticas gerais de dados estruturados](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
- [GA4 — eventos recomendados](https://support.google.com/analytics/answer/9267735?hl=pt-BR)
- [Google Analytics — parâmetros UTM](https://support.google.com/analytics/answer/10917952?hl=pt-BR)
- [Google Tag Manager](https://support.google.com/tagmanager/)
- [Web Vitals](https://web.dev/articles/vitals)
