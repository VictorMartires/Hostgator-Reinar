# Especificação técnica de Schema, GTM, eventos e captação — Reinar

## Decisões de arquitetura

Usar JSON-LD server-rendered no HTML inicial. Não depender de JavaScript para inserir o Schema. Cada página deve ter um `WebPage` ligado ao mesmo `Organization` por `@id`. As páginas de solução recebem um `Service`; a página Dúvidas recebe `FAQPage` somente quando as perguntas e respostas estão visíveis no DOM.

Usar `dataLayer` como contrato entre o site e o GTM. O site não deve chamar diretamente APIs do GA4, Meta ou LinkedIn. O endpoint de captação recebe dados funcionais do formulário e devolve um `lead_id` não identificável. O GTM recebe eventos de sucesso com esse identificador, sem receber e-mail, telefone ou texto livre.

A taxonomia do site pode usar eventos próprios para a jornada. Para o relatório nativo de aquisição de leads do GA4, mapear o sucesso do formulário para o evento recomendado `generate_lead`. Os estados posteriores do CRM podem usar `qualify_lead`, `working_lead` e `close_convert_lead` fora do navegador, via Measurement Protocol ou integração CRM autorizada.

## 1. Grafo institucional

Colocar o seguinte JSON-LD na Home e, preferencialmente, em todas as páginas por meio de um bloco comum. Manter os mesmos `@id`, nome, URL, logo e contatos em todos os idiomas.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": ["Organization", "LocalBusiness"],
      "@id": "https://reinarmarketing.com.br/#organization",
      "name": "Reinar Marketing",
      "url": "https://reinarmarketing.com.br/",
      "logo": "https://reinarmarketing.com.br/assets/logo-reinar-marketing.webp",
      "image": "https://reinarmarketing.com.br/assets/hero-production.jpg",
      "description": "Agência de marketing que conecta estratégia, SEO, GEO, criação e tecnologia para empresas serem encontradas, entendidas e escolhidas.",
      "email": "contato@reinarmarketing.com.br",
      "telephone": "+55 47 99722-6971",
      "priceRange": "$$",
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
      ],
      "contactPoint": {
        "@type": "ContactPoint",
        "contactType": "sales",
        "email": "contato@reinarmarketing.com.br",
        "telephone": "+55 47 99722-6971",
        "availableLanguage": ["pt-BR", "en", "es", "de"]
      }
    },
    {
      "@type": "WebSite",
      "@id": "https://reinarmarketing.com.br/#website",
      "url": "https://reinarmarketing.com.br/",
      "name": "Reinar Marketing",
      "publisher": {
        "@id": "https://reinarmarketing.com.br/#organization"
      },
      "inLanguage": "pt-BR"
    },
    {
      "@type": "WebPage",
      "@id": "https://reinarmarketing.com.br/#webpage",
      "url": "https://reinarmarketing.com.br/",
      "name": "Reinar Marketing | Mais negócios. Mais resultados.",
      "isPartOf": {
        "@id": "https://reinarmarketing.com.br/#website"
      },
      "about": {
        "@id": "https://reinarmarketing.com.br/#organization"
      },
      "inLanguage": "pt-BR"
    }
  ]
}
</script>
```

### Regras do grafo

O `@id` da entidade deve ser estável. Em uma página de serviço, o `WebPage` muda de URL, mas continua apontando para `#organization` e `#website`. Não criar uma entidade diferente para cada idioma. Traduzir `name`, `description` e `inLanguage` no `WebPage` e no `Service` quando a página estiver localizada.

Não declarar horário de atendimento, coordenadas, avaliações, faixa de preço ou números de clientes se esses dados não estiverem confirmados e publicados. O CNPJ pode permanecer no conteúdo institucional visível; não é necessário forçar uma propriedade que não corresponda ao vocabulário usado.

## 2. Schema de Service para as 12 soluções

Cada landing page deve conter um `Service` ligado à entidade institucional. O conteúdo de `name`, `description`, `serviceType`, `audience` e `serviceOutput` precisa aparecer na página.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Service",
  "@id": "https://reinarmarketing.com.br/lp-seo-google-ia.html#service",
  "name": "SEO e GEO para ser encontrado no Google e na IA",
  "url": "https://reinarmarketing.com.br/lp-seo-google-ia.html",
  "description": "Organização técnica, editorial e semântica para aumentar a chance de uma empresa ser encontrada, entendida e considerada em buscas e respostas generativas.",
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
    "audienceType": "Empresas que precisam gerar demanda a partir de buscas"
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
      "telephone": "+55 47 99722-6971"
    }
  }
}
</script>
```

### Campos por serviço

| Campo | Regra Reinar |
|---|---|
| `@id` | URL canônica da página + `#service`. |
| `name` | Nome comercial claro, sem empilhar palavras-chave. |
| `description` | Uma resposta direta de 1–2 frases. |
| `serviceType` | Nome curto da frente comercial. |
| `provider` | Sempre `https://reinarmarketing.com.br/#organization`. |
| `areaServed` | Brasil, ou região específica quando o conteúdo realmente for regional. |
| `audience` | Público descrito na página, sem inferências sensíveis. |
| `serviceOutput` | Entregável ou resultado operacional que aparece no conteúdo. |
| `availableChannel` | URL da solução e canal de contato, se publicado. |

Não usar `AggregateRating` ou `Review` nos serviços enquanto os depoimentos não tiverem origem, autor e contexto verificáveis.

## 3. FAQPage para Dúvidas

A página Dúvidas pode usar `FAQPage` para descrever semanticamente uma página de perguntas e respostas. As respostas devem estar acessíveis no HTML, inclusive quando dentro de `<details>`. Como a documentação atual do Google registra que o rich result de FAQ foi removido para a maioria dos sites, o objetivo aqui é compreensão semântica e GEO, não promessa de destaque visual no Google.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "@id": "https://reinarmarketing.com.br/duvidas.html#faq",
  "url": "https://reinarmarketing.com.br/duvidas.html",
  "inLanguage": "pt-BR",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Quando uma empresa precisa de SEO?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Quando precisa ser encontrada por pessoas que já procuram uma solução e quer construir uma presença que continue trabalhando ao longo do tempo."
      }
    },
    {
      "@type": "Question",
      "name": "O que GEO muda na presença digital?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "GEO organiza conteúdo, entidades e respostas para que mecanismos de busca e sistemas de IA entendam melhor a empresa e suas soluções."
      }
    }
  ]
}
</script>
```

Nunca marcar perguntas que não existam na página. Em páginas de serviço, usar apenas perguntas que sejam específicas daquele serviço. Se houver conteúdo de perguntas e respostas criado por usuários, avaliar `QAPage` em vez de `FAQPage`.

## 4. Contrato do dataLayer

Inicializar uma vez, antes do carregamento do GTM:

```html
<script>
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({
    event: 'site_context',
    site_language: document.documentElement.lang || 'pt-BR',
    page_type: document.body.dataset.pageType || 'institutional',
    page_path: window.location.pathname,
    landing_page: sessionStorage.getItem('first_landing_page') || window.location.pathname,
    first_touch_source: sessionStorage.getItem('first_touch_source') || '(direct)',
    last_touch_source: sessionStorage.getItem('last_touch_source') || '(direct)'
  });
</script>
```

Não enviar PII ao `dataLayer`. O nome do evento deve ser sempre minúsculo, com underscore, sem acentos e sem variações como `ctaClick`/`CTA_Click`.

## 5. Taxonomia exata de eventos

| Evento | Disparo | Parâmetros obrigatórios | Parâmetros opcionais |
|---|---|---|---|
| `cta_view` | CTA visível por pelo menos 1 segundo | `cta_name`, `placement`, `page_path`, `page_type`, `language` | `service_name`, `position` |
| `cta_click` | Clique em CTA interno | `cta_name`, `placement`, `destination`, `page_path`, `language` | `service_name`, `link_target` |
| `whatsapp_click` | Clique em WhatsApp | `placement`, `page_path`, `language` | `service_name`, `source_campaign` |
| `portfolio_open` | Clique em um portfólio | `portfolio_type`, `page_path`, `language` | `destination` |
| `language_select` | Troca de idioma | `from_language`, `to_language`, `page_path` | `destination` |
| `service_interest` | Clique em uma solução | `service_name`, `source_page`, `language` | `position`, `journey_stage` |
| `diagnostic_start` | Primeira interação no diagnóstico | `diagnostic_name`, `page_path`, `language` | `entry_source` |
| `diagnostic_step_complete` | Etapa validada | `diagnostic_name`, `step_number`, `step_name`, `language` | `answer_group` |
| `diagnostic_complete` | Todas as etapas concluídas | `diagnostic_name`, `primary_need`, `company_stage`, `language` | `lead_id` |
| `form_start` | Primeiro foco ou alteração | `form_name`, `page_path`, `language` | `service_name` |
| `generate_lead` | Endpoint aceitou formulário | `form_name`, `lead_id`, `language` | `service_name`, `primary_need`, `page_path` |
| `form_error` | Endpoint rejeitou ou falhou | `form_name`, `error_type`, `language` | `field_group`, `http_status` |
| `thank_you_view` | Página de obrigado carregada | `form_name`, `lead_id`, `language` | `next_action` |
| `scroll_qualified` | 50% ou 75% de profundidade | `page_path`, `page_type`, `depth`, `language` | `time_on_page_bucket` |

### Exemplo de push para CTA

```js
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: 'cta_click',
  cta_name: 'iniciar_diagnostico',
  placement: 'hero',
  destination: '/diagnostico.html',
  page_path: window.location.pathname,
  page_type: 'home',
  language: document.documentElement.lang || 'pt-BR',
  service_name: undefined
});
```

### Exemplo de push para lead aceito

```js
window.dataLayer.push({
  event: 'generate_lead',
  form_name: 'diagnostico_reinar',
  lead_id: response.lead_id,
  language: document.documentElement.lang || 'pt-BR',
  page_path: window.location.pathname,
  page_type: 'diagnostic',
  primary_need: response.primary_need || 'not_set',
  company_stage: response.company_stage || 'not_set'
});
```

O evento `generate_lead` é o evento recomendado do GA4 para envio de formulário ou solicitação de informação. O GTM deve usar esse evento para a tag GA4 Event e marcar a conversão no GA4.

## 6. Contrato do endpoint de captação

### Requisição

```json
{
  "form_name": "diagnostico_reinar",
  "name": "Nome fornecido pelo usuário",
  "company": "Empresa fornecida pelo usuário",
  "email": "email@empresa.com",
  "message": "Texto livre recebido no formulário",
  "primary_need": "seo",
  "company_stage": "growth",
  "language": "pt-BR",
  "page_path": "/diagnostico.html",
  "landing_page": "/",
  "first_touch_source": "google",
  "last_touch_source": "google",
  "utm_id": "",
  "utm_source": "google",
  "utm_medium": "organic",
  "utm_campaign": "",
  "utm_source_platform": "",
  "utm_term": "",
  "utm_content": "",
  "consent_marketing": false,
  "consent_at": "2026-12-15T11:30:00Z"
}
```

O endpoint deve validar formato, tamanho e campos obrigatórios; aplicar rate limit e proteção anti-spam; registrar o lead em CRM ou fila; retornar apenas um identificador técnico e estado operacional.

### Resposta de sucesso

```json
{
  "ok": true,
  "lead_id": "ld_01JEXAMPLE123",
  "next_url": "/obrigado.html"
}
```

### Resposta de erro

```json
{
  "ok": false,
  "error_code": "validation_error",
  "message": "Confira os campos destacados."
}
```

Não enviar `email`, `telefone`, `message` ou nome para o GA4, Meta, LinkedIn ou qualquer parâmetro de evento. O CRM pode armazenar esses dados segundo a política de privacidade e o prazo definido pelo responsável.

## 7. Convenção UTM

Usar sempre minúsculas, sem espaços, sem acentos e com hífens. A convenção oficial deve ser versionada e não alterada no meio de uma campanha.

| Parâmetro | Regra | Exemplos Reinar |
|---|---|---|
| `utm_id` | ID imutável da campanha | `rmk-2026-001` |
| `utm_source` | Plataforma ou origem | `google`, `meta`, `linkedin`, `newsletter`, `parceiro` |
| `utm_medium` | Canal padronizado | `organic_search`, `paid_search`, `paid_social`, `organic_social`, `email`, `referral` |
| `utm_campaign` | Nome único da campanha | `diagnostico-b2b-sc-2026` |
| `utm_source_platform` | Plataforma de compra/gestão | `google_ads`, `meta_ads`, `linkedin_campaign_manager` |
| `utm_term` | Palavra-chave ou grupo de busca | `seo-para-empresas` |
| `utm_content` | Criativo, posição ou variação | `hero-a`, `case-card-1`, `email-toplink` |
| `utm_creative_format` | Formato de criativo | `text`, `image`, `video` |
| `utm_marketing_tactic` | Tática | `prospecting`, `remarketing` |

Exemplo para uma campanha de Google Ads:

```text
https://reinarmarketing.com.br/diagnostico.html?utm_id=rmk-2026-001&utm_source=google&utm_medium=paid_search&utm_campaign=diagnostico-b2b-sc-2026&utm_source_platform=google_ads&utm_term=seo-para-empresas&utm_content=hero-a
```

Exemplo para um post orgânico no LinkedIn:

```text
https://reinarmarketing.com.br/blog.html?utm_source=linkedin&utm_medium=organic_social&utm_campaign=conteudo-jornada-escolha-2026&utm_content=post-01
```

### Persistência

No primeiro carregamento com UTM, gravar somente os valores permitidos em `sessionStorage` para atribuição de sessão e em cookie first-party com prazo definido para first touch, se houver consentimento. Em cada nova visita, atualizar last touch. Nunca sobrescrever first touch.

```js
const allowed = [
  'utm_id', 'utm_source', 'utm_medium', 'utm_campaign',
  'utm_source_platform', 'utm_term', 'utm_content',
  'utm_creative_format', 'utm_marketing_tactic'
];
const params = new URLSearchParams(location.search);
const current = Object.fromEntries(
  allowed.filter((key) => params.has(key)).map((key) => [key, params.get(key).toLowerCase()])
);
if (Object.keys(current).length) {
  if (!sessionStorage.getItem('first_touch_source')) {
    sessionStorage.setItem('first_touch_source', current.utm_source || '(unknown)');
    sessionStorage.setItem('first_touch_campaign', current.utm_campaign || '(not_set)');
  }
  sessionStorage.setItem('last_touch_source', current.utm_source || '(unknown)');
  sessionStorage.setItem('last_touch_campaign', current.utm_campaign || '(not_set)');
  sessionStorage.setItem('current_campaign_params', JSON.stringify(current));
}
if (!sessionStorage.getItem('first_landing_page')) {
  sessionStorage.setItem('first_landing_page', location.pathname);
}
```

A implementação real deve tratar valores ausentes como `(not_set)` e não assumir que todos os acessos têm UTM. Os parâmetros de campanha devem ser enviados ao endpoint, mas não para campos de análise que aceitam PII.

## 8. Configuração no GTM e GA4

Criar variáveis de camada de dados para todos os campos do contrato. Criar um acionador de evento personalizado por nome de evento, ou um acionador único que use `{{Event}}` com uma lista controlada.

Criar uma tag GA4 Event para cada evento de negócio. Marcar `generate_lead`, `diagnostic_complete` e, quando houver critério comercial real, `close_convert_lead` como conversões. Não marcar `cta_click` como conversão primária; ele é microconversão.

Criar uma tag de debug que seja ativada somente em ambiente de teste ou quando existir um parâmetro interno autorizado. Validar no GTM Preview, GA4 DebugView e relatório de tempo real antes de publicar.

Configurar exclusão de referências próprias e preservar UTMs no redirecionamento para a página de obrigado. Testar também os quatro idiomas e a abertura dos links externos de portfólio.

## 9. Critérios de aceite

- O Schema passa no Rich Results Test quando o tipo for suportado e no Schema Markup Validator.
- O conteúdo marcado em `Service` e `FAQPage` existe no HTML renderizado.
- Todas as páginas de serviço apontam para o mesmo `@id` institucional.
- O sitemap, canonical e `hreflang` usam URLs preferenciais idênticas.
- O envio do diagnóstico retorna `lead_id` e redireciona para a página de obrigado.
- O navegador gera `diagnostic_start`, etapas, `diagnostic_complete` e `generate_lead` sem dados pessoais no `dataLayer`.
- O GTM recebe UTMs normalizadas em minúsculas e o endpoint preserva first touch e last touch.
- O GA4 mostra `generate_lead` em DebugView e o evento está marcado como conversão.
- O CRM recebe somente os campos necessários e registra origem, idioma, necessidade e consentimento.
- Uma falha de endpoint não registra conversão e mostra uma mensagem compreensível ao usuário.

## Fontes oficiais

- Schema.org Organization: https://schema.org/Organization
- Schema.org LocalBusiness: https://schema.org/LocalBusiness
- Schema.org Service: https://schema.org/Service
- Schema.org FAQPage: https://schema.org/FAQPage
- Google Search Central — FAQPage: https://developers.google.com/search/docs/appearance/structured-data/faqpage
- Google Analytics — eventos recomendados: https://support.google.com/analytics/answer/9267735?hl=pt-BR
- Google Analytics — criador de URLs UTM: https://support.google.com/analytics/answer/10917952?hl=pt-BR
