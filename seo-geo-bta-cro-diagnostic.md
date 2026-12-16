# Diagnóstico SEO, GEO, BTA e CRO — Reinar Marketing

## Parecer executivo

O site já tem uma base técnica rastreável e uma identidade narrativa consistente com a ideia de tornar a empresa encontrada e escolhida. A jornada aparece na Home por meio do caminho “Aparecer → Entender → Escolher”, da grade de 12 soluções, dos depoimentos e do CTA de contato. O projeto também já possui 103 páginas HTML, sitemap, robots.txt, manifestos de rotas, canônicas, Open Graph, quatro idiomas, páginas de equipe, dúvidas, blog, portfólio, endereço, CNPJ, mapa, canais e associações.

A principal lacuna é que o ecossistema ainda funciona mais como um site institucional estático do que como uma arquitetura mensurável de aquisição e relacionamento. Há cinco formulários, mas todos usam `mailto:`. O diagnóstico interativo termina no navegador e não envia lead, evento ou resultado para nenhum sistema. Não foram encontrados GTM, GA4, Meta Pixel, LinkedIn Insight Tag, eventos de conversão, página de obrigado ou persistência de parâmetros UTM.

No SEO e GEO, os elementos básicos estão bem encaminhados, mas os dados estruturados ainda são insuficientes para representar a entidade local, os 12 serviços, as dúvidas e os conteúdos editoriais. A Home usa `AdvertisingAgency`; as demais páginas usam principalmente `WebPage` ou `CollectionPage`. Não há `Organization`/`LocalBusiness`, `Service`, `FAQPage`, `Article` ou `BreadcrumbList` implementados de forma sistemática. Também existe uma inconsistência entre algumas URLs do sitemap, como `/pt-br/index.html`, e suas canônicas, que apontam para `/pt-br/`.

A prioridade recomendada é transformar a narrativa atual em um funil observável: busca e resposta direta → prova de capacidade → diagnóstico → captura → retorno comercial. O posicionamento não precisa ficar mais genérico. Ele precisa ganhar páginas, dados, eventos e próximos passos que comprovem cada etapa.

## 1. Diagnóstico do que já está implantado

### 1.1 Inventário técnico medido

| Item | Estado encontrado | Leitura estratégica |
|---|---|---|
| Páginas HTML | 103 arquivos públicos | Boa superfície de indexação, desde que as rotas canônicas sejam unificadas. |
| Idiomas | PT-BR, English, Español e Deutsch | A arquitetura multilíngue existe em pastas separadas. |
| Sitemap | 103 URLs, sem duplicidades no arquivo | Precisa alinhar os caminhos de índices localizados com suas canônicas. |
| Manifesto de rotas | 103 rotas, sem duplicidades | Está útil para descoberta interna, mas deve refletir somente URLs públicas preferenciais. |
| `title` | 103/103 páginas | Cobertura completa. A próxima melhoria é precisão por intenção de busca. |
| `meta description` | 103/103 páginas | Cobertura completa. Falta ligar cada descrição a uma ação ou resposta clara. |
| Canonical | 103/103 páginas | Presente. Há risco de divergência entre canonical e sitemap em índices localizados. |
| `robots` | 103/103 páginas | Presente com `index,follow`. |
| `hreflang` | 100/103 páginas | Os três documentos legais na raiz não possuem alternates. |
| H1 | 103/103 páginas com um H1 | A hierarquia básica está consistente. |
| JSON-LD | 103/103 páginas | A cobertura existe, mas os tipos ainda são pouco específicos. |
| Sitemap e robots | Presentes na raiz e em `public/` | Boa base operacional para rastreadores. |
| `llms.txt` | Presente e atualizado com portfólios | Pode evoluir para um índice mais completo de entidades, serviços e respostas. |
| Formulários | 5 páginas: contato nas cinco versões | Todos dependem de `mailto:` e não geram uma conversão mensurável. |
| Analytics e tags | Não encontrados | Não há base atual para atribuição, remarketing ou otimização comportamental. |
| Página de obrigado | Não encontrada | O envio não tem estado final observável. |
| Blog | Hubs multilíngues | Não há coleção de artigos individuais com `Article` estruturado. |
| Dúvidas | `details` presentes nas versões | O conteúdo é útil para GEO, mas não possui `FAQPage`. |
| Serviços | 12 páginas de solução | Boa organização comercial; falta schema, prova específica e ligação com diagnóstico. |

### 1.2 Narrativa e jornada

A Home atual apresenta uma narrativa clara: a empresa precisa ser encontrada, entendida e escolhida. O bloco “O caminho da escolha” traduz essa promessa em três estágios. A grade de serviços mostra amplitude e o CTA final reforça a ideia de clareza e direção.

A promessa fornecida no briefing — “Da primeira busca ao relacionamento que faz voltar, conectamos as frentes que sua empresa realmente precisa” — ainda não aparece como uma sequência completa. O site chega até a escolha, mas o estágio de relacionamento, retorno, recompra ou indicação não está modelado em uma seção própria, em um serviço ou em um evento.

Também há uma diferença entre o H1 estratégico informado no briefing, “Tudo o que faz sua empresa ser achada e escolhida”, e o H1 publicado na Home, “Sua empresa pronta para ser encontrada e escolhida.” Os dois são coerentes, mas a decisão deve ser única para evitar dispersão de posicionamento, especialmente em anúncios, snippets e apresentações comerciais.

A recomendação é manter a estrutura “busca → escolha → relacionamento” como arquitetura de conteúdo. O terceiro estágio não precisa virar uma promessa de retenção que a agência ainda não mede. Pode ser apresentado como continuidade da experiência: pós-venda, conteúdo, presença recorrente, dados de clientes e pontos de contato que fazem a marca permanecer útil.

### 1.3 SEO técnico e on-page

A estrutura semântica está funcional: todas as páginas auditadas têm `title`, descrição, canonical, robots e H1. A navegação é composta por links HTML rastreáveis, e o sitemap contém as rotas do projeto.

Os principais pontos de atenção são:

1. **Sitemap versus canonical dos índices localizados:** o sitemap contém caminhos como `/pt-br/index.html`, enquanto as canônicas das Homes localizadas apontam para `/pt-br/`, `/en/`, `/es/` e `/de/`. O caminho preferencial deve ser um só. O recomendado é manter as pastas com barra final como URLs canônicas e no sitemap.
2. **Hreflang incompleto nos documentos legais:** `termos-legais.html`, `privacy-policy.html` e `legal-notice.html` não possuem alternates. A decisão precisa ser explícita: criar versões equivalentes por idioma ou mantê-los como documentos globais com canonical e `noindex` quando não forem páginas de aquisição.
3. **Schema pouco específico:** a presença de JSON-LD não garante compreensão de entidade. O projeto precisa descrever a agência, a localização, os serviços, as dúvidas e os artigos com os tipos apropriados.
4. **Conteúdo editorial insuficiente:** o Blog tem hubs, mas a arquitetura ainda não oferece artigos individuais para capturar buscas informacionais e citações de IA.
5. **Performance sem medição de campo:** não há medição real de Core Web Vitals no inventário local. A presença de Google Fonts, imagens fotográficas, CSS global e iframe do Google Maps deve ser testada em mobile com dados de laboratório e, depois, com Search Console.
6. **Imagens:** as imagens já têm dimensões no markup em parte do cabeçalho e textos alternativos nas seções. É necessário garantir `width`/`height` também nos blocos fotográficos, compressão WebP/AVIF quando possível, `loading="lazy"` abaixo da dobra e `fetchpriority="high"` apenas para a imagem hero.

### 1.4 GEO e citabilidade por IA

A Reinar já tem elementos citáveis: descrição objetiva dos serviços, endereço, CNPJ, telefone, e-mail, equipe, mapa, associações, depoimentos, `llms.txt` e páginas de solução. A Home também possui blocos de resposta direta, como “Aparecer”, “Entender” e “Escolher”.

Ainda faltam quatro camadas para GEO:

- **Entidade:** um grafo institucional consistente com nome, URL, logo, endereço, telefone, área atendida, sameAs e relação com a localização.
- **Serviço:** cada uma das 12 soluções deve declarar nome, descrição, área atendida e relação com a agência.
- **Pergunta e resposta:** a página “Dúvidas” deve usar `FAQPage` quando o conteúdo for visível na página e elegível para esse tipo de marcação.
- **Conteúdo assinado:** artigos do Blog precisam ter autor, data, imagem, resumo e `Article` ou `BlogPosting`.

Para aumentar a citabilidade, cada serviço deve começar com uma definição curta, seguir com “Para quem é”, “O que muda”, “Como a Reinar trabalha” e “Próximo passo”. Isso facilita a extração por mecanismos generativos sem sacrificar o tom humano.

### 1.5 BTA, rastreamento e conversão

O JavaScript atual controla menu, ano automático e um diagnóstico interativo local. O diagnóstico valida campos, avança etapas e mostra uma mensagem com o nome informado. Ele não envia os dados, não registra o resultado, não cria uma sessão de lead e não apresenta uma página de obrigado.

Os formulários de contato usam `action="mailto:contato@reinarmarketing.com.br"`. Essa solução depende do cliente de e-mail do visitante, não garante entrega, não permite atribuição confiável e não cria um evento de conversão verificável. O endereço de WhatsApp é um canal válido, mas hoje não há evidência de evento de clique ou parâmetros de origem.

Não foram encontrados scripts ou configurações para GTM, GA4, Meta Pixel, LinkedIn Insight Tag ou outra camada de eventos. Portanto, a Reinar ainda não consegue responder com dados quais páginas geram diagnóstico, quais serviços recebem mais interesse, quais idiomas convertem ou qual origem produz oportunidades qualificadas.

A coleta comportamental deve ser construída com consentimento quando aplicável, minimização de dados e finalidade explícita. O objetivo não é rastrear tudo. É entender o caminho que leva da busca ao diagnóstico e ao contato.

### 1.6 Autoridade e prova

A presença de equipe, endereço, CNPJ, mapa, associações e canais institucionais cria uma boa camada de legitimidade. O rodapé também apresenta logos de ACATE, FACISC, ACIAG, Núcleo Setor Comercial, NJE e BNI.

A prova de resultado ainda é mais narrativa do que verificável. Os depoimentos usam retratos de banco de imagem e não apresentam empresa, segmento, contexto, indicador ou antes/depois. Isso mantém o visual clean, mas limita E-E-A-T e a força comercial. A próxima etapa deve incluir cases autorizados, mesmo que anonimizados, com problema, intervenção e mudança observável.

## 2. Matriz de lacunas

| Pilar | Item ausente ou inconsistente | Impacto | Esforço | Onde encaixa na narrativa atual |
|---|---|---:|---:|---|
| Estrutura | Canonical e sitemap dos índices localizados não estão totalmente alinhados | Alto | Baixo | Na passagem entre descoberta e escolha, evitando sinais duplicados. |
| Estrutura | Rotas legais globais sem estratégia multilíngue explícita | Médio | Médio | No rodapé institucional e na camada de indexação. |
| Estrutura | Não existe página de cases com estrutura própria | Alto | Médio | Depois de “Entender” e antes de “Escolher”. |
| Estrutura | Blog sem artigos individuais no inventário principal | Alto | Médio | Na fase de busca e educação antes do diagnóstico. |
| SEO | Falta de BreadcrumbList em páginas internas | Médio | Baixo | Ajuda o usuário e o rastreador a entender a hierarquia. |
| SEO | Metas ainda genéricas em algumas páginas institucionais | Médio | Baixo | Deve explicitar intenção, público e próximo passo. |
| SEO | Core Web Vitals não medidos em laboratório e campo | Alto | Médio | Na camada de experiência que sustenta toda a jornada. |
| SEO | Otimização de imagens e política de preload ainda não documentadas | Médio | Baixo | Reduz atrito entre primeira busca e primeira impressão. |
| GEO | Organização/local business completo ausente | Alto | Baixo | Define quem é a Reinar e onde ela atua. |
| GEO | Schema `Service` ausente nas 12 soluções | Alto | Médio | Dá estrutura à vitrine “Soluções Reinar”. |
| GEO | Schema `FAQPage` ausente na página Dúvidas | Médio | Baixo | Transforma dúvidas comerciais em respostas citáveis. |
| GEO | `Article`/`BlogPosting` ausente em artigos individuais | Médio | Médio | Cria autoridade na fase de educação. |
| GEO | `llms.txt` ainda não lista todas as páginas prioritárias | Médio | Baixo | Facilita a descoberta do ecossistema por agentes. |
| BTA | GTM/GA4 e camada de consentimento ausentes | Alto | Médio | Mede cada passagem da busca ao diagnóstico. |
| BTA | Eventos de CTA, WhatsApp, idioma e diagnóstico ausentes | Alto | Baixo | Mostra quais momentos geram intenção. |
| BTA | Diagnóstico não envia lead nem resultado | Alto | Médio | Deve ser a ponte entre “ser achada” e “falar com a Reinar”. |
| CRO | Formulários baseados em `mailto:` | Alto | Médio | Remove fricção e torna o contato verificável. |
| CRO | Página de obrigado e próxima ação ausentes | Alto | Baixo | Fecha a conversão e orienta o relacionamento. |
| CRO | Lead magnet ou ativo de diagnóstico ausente | Médio | Médio | Dá uma razão concreta para avançar antes da reunião. |
| Autoridade | Depoimentos sem contexto de empresa, segmento ou indicador | Médio | Médio | Reforça a escolha com evidência, não apenas percepção. |
| Autoridade | Cases e autores de conteúdo ausentes | Alto | Médio | Sustenta experiência e especialidade. |
| Jornada | O estágio “relacionamento que faz voltar” não tem seção própria | Médio | Médio | Completa a narrativa depois da escolha. |

## 3. Roadmap priorizado

### P0 — essencial para lançar a máquina de aquisição

1. **Unificar URLs preferenciais.** Alterar sitemap e manifesto para usar as canônicas das Homes localizadas, sem `/index.html` quando a pasta for a URL pública.
2. **Definir a frase-mãe.** Escolher uma versão principal do posicionamento. Recomendação: “Tudo o que faz sua empresa ser achada e escolhida.” Usar a promessa de busca ao relacionamento como subheadline ou seção de jornada.
3. **Criar o grafo institucional.** Adicionar `Organization` ou `LocalBusiness`, `WebSite`, `WebPage` e `BreadcrumbList`, com logo, telefone, e-mail, endereço, CNPJ quando apropriado, área atendida e `sameAs`.
4. **Marcar as 12 soluções.** Cada landing page deve receber `Service` e uma ligação explícita com a entidade Reinar.
5. **Marcar Dúvidas.** Adicionar `FAQPage` apenas para perguntas e respostas visíveis na página.
6. **Substituir `mailto:` por endpoint de captura.** O formulário deve retornar estado de sucesso, erro, consentimento e identificador de lead. O destino pode ser CRM, webhook ou função serverless do projeto.
7. **Instrumentar o funil.** Instalar uma camada de dados com eventos de CTA, WhatsApp, envio de formulário, início e conclusão de diagnóstico, troca de idioma, download/abertura de portfólio e scroll qualificado.
8. **Criar `/obrigado.html` e equivalentes localizados.** A página deve orientar o próximo passo, apresentar WhatsApp e oferecer um conteúdo útil, sem prometer um prazo que não esteja operacionalizado.
9. **Corrigir os links localizados da página de portfólio.** A revisão encontrou e corrigiu CTAs que apontavam para `/en/contato.html`, `/es/contato.html` e `/de/contato.html`, embora as rotas reais sejam `/en/contact.html`, `/es/contacto.html` e `/de/kontakt.html`.
10. **Medir performance.** Rodar Lighthouse mobile, PageSpeed Insights e Search Console. Registrar LCP, INP, CLS, peso total, requests e problemas de imagens.

### P1 — crescimento e ranqueamento

1. **Criar uma página de cases.** A estrutura deve aceitar cases reais, autorizados e anonimizados, com problema, contexto, intervenção, ativos usados e mudança observável.
2. **Criar artigos individuais.** Começar com temas de alta aderência à narrativa: “Como aparecer quando o cliente procura”, “SEO e GEO para empresas regionais”, “O que transforma visita em conversa” e “Como mapear a jornada até a escolha”.
3. **Expandir Dúvidas por intenção.** Organizar perguntas por busca, escolha, presença, mídia, site, diagnóstico e relacionamento.
4. **Criar módulos de prova nas páginas de serviço.** Cada serviço deve ter benefício, sinais de prontidão, perguntas frequentes, mini-case e CTA para diagnóstico.
5. **Criar clusters internos.** Home → solução → artigo → Dúvidas → diagnóstico. O link de retorno deve ser contextual, não apenas repetido no rodapé.
6. **Adicionar autores e responsabilidade editorial.** Cada artigo deve exibir autor, função, data e atualização. A página Equipe deve ser ligada aos conteúdos quando houver participação real.
7. **Publicar o `llms.txt` com índice prioritário.** Incluir Home, Serviços, Dúvidas, Equipe, Cases, Blog, Portfólio, Contato e localização, com uma frase de função para cada URL.
8. **Otimizar imagens e fontes.** Gerar variantes responsivas, reservar dimensões, reduzir fontes carregadas e manter o mapa incorporado abaixo da primeira tela.

### P2 — escala e personalização

1. **Segmentar por intenção.** Usar páginas e mensagens específicas para empresa local, empresa B2B, negócio que precisa de presença digital, negócio que precisa de geração de demanda e negócio em fase de reposicionamento.
2. **Criar lead scoring.** Pontuar origem, serviço de interesse, estágio do diagnóstico, páginas vistas, retorno e interação com cases.
3. **Experimentar mensagens.** Testar H1, ordem dos serviços, CTA “Iniciar diagnóstico” versus “Falar com a Reinar” e prova de resultado, mantendo uma hipótese por experimento.
4. **Construir personalização responsável.** Personalizar conteúdo com base em consentimento e intenção declarada, evitando inferências sensíveis ou segmentação opaca.
5. **Conectar CRM e ciclo de relacionamento.** Após o diagnóstico, criar sequências por problema declarado, com conteúdo útil e opção clara de saída.
6. **Criar painéis de jornada.** Acompanhar busca → página → prova → diagnóstico → contato → oportunidade → retorno, por idioma, canal e serviço.

## 4. Entregáveis práticos

### 4.1 Wireframes textuais

#### Home — arquitetura recomendada

1. **Hero:** H1 “Tudo o que faz sua empresa ser achada e escolhida.” Subheadline: “Da primeira busca ao relacionamento que faz voltar, conectamos as frentes que sua empresa realmente precisa.” CTA primário “Iniciar diagnóstico ↗”; CTA secundário “Conhecer as soluções”.
2. **Caminho da jornada:** três etapas visíveis: “Ser encontrada”, “Ser escolhida”, “Fazer voltar”. Cada etapa deve conter uma resposta de uma frase e um link para a solução correspondente.
3. **Soluções Reinar:** 12 cards com problema, benefício e link. O card não deve ser apenas o nome do serviço.
4. **Prova de método:** “Ler o cenário → desenhar a solução → executar e aprender”. CTA “Ver como trabalhamos”.
5. **Prova de autoridade:** equipe, localização, associações, tempo de atuação e escopo nacional. Usar fatos confirmados, não números sem origem.
6. **Cases:** três cards com contexto, desafio e mudança. CTA “Ver cases”.
7. **Dúvidas que travam decisões:** cinco perguntas curtas com respostas diretas e link para a página Dúvidas.
8. **Diagnóstico:** bloco de quatro etapas com expectativa clara: “Você responde”, “A Reinar organiza”, “Você recebe uma leitura”, “Vocês decidem o próximo passo”.
9. **CTA final:** “Sua empresa pronta para ser encontrada e escolhida.” CTA “Iniciar diagnóstico ↗”.

#### Página “Iniciar diagnóstico”

- **Título:** “Descubra onde sua empresa perde força antes da escolha.”
- **Subtítulo:** “Um diagnóstico breve para organizar presença, mensagem e próximos passos.”
- **Bloco 1:** momento da empresa e objetivo principal.
- **Bloco 2:** como as pessoas encontram a empresa hoje.
- **Bloco 3:** principal fricção entre atenção e contato.
- **Bloco 4:** dados mínimos de contato e consentimento.
- **Resultado:** resumo do estágio, sem fingir uma auditoria completa. CTA para conversar e opção de receber a leitura por e-mail.
- **Pós-envio:** página de obrigado com WhatsApp, prazo operacional real e conteúdo relacionado.

#### Página “Cases Reinar”

- **Hero:** “Quando a clareza muda o próximo passo.”
- **Introdução:** explicar que cada case mostra contexto, decisão e consequência.
- **Filtros simples:** serviço, segmento e estágio da jornada.
- **Card de case:** contexto, problema, solução, ativos e indicador ou evidência autorizada.
- **Prova editorial:** nome do responsável pelo projeto e data de publicação.
- **CTA:** “Quero entender o meu cenário.”

#### Template de artigo do Blog

- **H1:** pergunta ou decisão concreta, não tema genérico.
- **Abertura:** resposta curta em até três parágrafos.
- **Índice:** links para os blocos principais.
- **Corpo:** exemplos, critérios e aplicação.
- **Bloco Reinar:** ligação do tema com uma das 12 soluções.
- **Dúvidas relacionadas:** três perguntas com links.
- **Autor e atualização:** nome, função e data.
- **CTA:** “Ver onde isso aparece na sua empresa.”

#### Página de serviço

- **Hero:** benefício ligado à busca e escolha.
- **Definição direta:** “Este serviço ajuda empresas que…”.
- **Quando faz sentido:** sinais de prontidão.
- **Como a Reinar trabalha:** diagnóstico, desenho e execução.
- **Entregáveis:** lista concreta.
- **Prova:** case, depoimento contextualizado ou amostra.
- **Dúvidas:** perguntas específicas do serviço.
- **CTA:** “Iniciar diagnóstico ↗”.

### 4.2 Exemplos de metatítulos e descrições

| Página | Meta title | Meta description |
|---|---|---|
| Home | Reinar Marketing: sua empresa achada e escolhida | Estratégia, SEO, GEO, BTA, criação e tecnologia para sua empresa ser encontrada, entendida e escolhida. Inicie o diagnóstico. |
| Serviços | Soluções Reinar: marketing para ser achado e escolhido | Conheça as 12 soluções Reinar para organizar busca, presença, escolha e relacionamento com clientes. |
| Dúvidas | Dúvidas sobre SEO, GEO, BTA e marketing | Respostas diretas para entender quando investir em SEO, GEO, BTA, site, conteúdo, mídia e diagnóstico. |
| Iniciar diagnóstico | Diagnóstico Reinar: encontre o próximo passo | Responda algumas perguntas sobre sua empresa e receba uma leitura inicial dos pontos que afetam busca, escolha e relacionamento. |
| Cases | Cases Reinar: decisões que movem o próximo passo | Veja como estratégia, criação, tecnologia e comunicação foram organizadas para resolver problemas reais de marketing. |
| Artigo | Como aparecer quando o cliente procura pela sua solução | Entenda os sinais que ajudam uma empresa a ser encontrada e como transformar busca em uma próxima conversa. |

### 4.3 JSON-LD recomendado

#### Entidade local e organização

```json
{
  "@context": "https://schema.org",
  "@type": ["Organization", "LocalBusiness"],
  "@id": "https://reinarmarketing.com.br/#organization",
  "name": "Reinar Marketing",
  "url": "https://reinarmarketing.com.br/",
  "logo": "https://reinarmarketing.com.br/assets/logo-reinar-marketing.webp",
  "image": "https://reinarmarketing.com.br/assets/hero-production.jpg",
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
  "areaServed": "BR",
  "sameAs": [
    "https://www.facebook.com/people/Reinar-Marketing/100083967930378",
    "https://br.linkedin.com/company/reinarmarketing",
    "https://www.tiktok.com/@reinarmarketing"
  ]
}
```

#### Serviço

```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "@id": "https://reinarmarketing.com.br/lp-seo-google-ia.html#service",
  "name": "SEO e GEO para ser encontrado no Google e na IA",
  "url": "https://reinarmarketing.com.br/lp-seo-google-ia.html",
  "provider": {"@id": "https://reinarmarketing.com.br/#organization"},
  "areaServed": "BR",
  "serviceType": "SEO e GEO",
  "description": "Organização técnica e editorial para aumentar a chance de uma empresa ser encontrada, entendida e considerada em buscas e respostas generativas."
}
```

#### Dúvidas

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "@id": "https://reinarmarketing.com.br/duvidas.html#faq",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Quando uma empresa precisa de SEO?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Quando precisa ser encontrada por pessoas que já procuram uma solução e quer construir presença que continue trabalhando ao longo do tempo."
      }
    },
    {
      "@type": "Question",
      "name": "O que muda com GEO?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "GEO organiza conteúdo, entidades e respostas para que mecanismos de busca e sistemas de IA entendam melhor a empresa e suas soluções."
      }
    }
  ]
}
```

O texto de cada `Answer` precisa existir de forma visível na página. Não se deve adicionar perguntas apenas para tentar ampliar resultados enriquecidos.

### 4.4 Eventos de conversão e parâmetros

| Evento | Quando dispara | Parâmetros mínimos |
|---|---|---|
| `cta_view` | CTA entra na área visível | `cta_name`, `page_path`, `section`, `language` |
| `cta_click` | Clique em CTA interno | `cta_name`, `destination`, `page_type`, `language` |
| `whatsapp_click` | Clique no WhatsApp | `page_path`, `placement`, `language`, `service_interest` |
| `portfolio_open` | Clique em portfólio externo | `portfolio_type`, `page_path`, `language` |
| `language_select` | Troca de idioma | `from_language`, `to_language`, `page_path` |
| `diagnostic_start` | Primeiro passo do diagnóstico | `page_path`, `language`, `entry_source` |
| `diagnostic_step_complete` | Usuário avança uma etapa | `step_number`, `step_name`, `language` |
| `diagnostic_complete` | Usuário conclui o diagnóstico | `primary_need`, `company_stage`, `language` |
| `form_start` | Primeiro foco ou interação no formulário | `form_name`, `page_path`, `language` |
| `form_submit` | Formulário aceito pelo endpoint | `form_name`, `lead_id`, `service_interest`, `language` |
| `form_error` | Endpoint rejeita ou falha | `form_name`, `error_type`, `field_group` |
| `thank_you_view` | Página de obrigado carregada | `form_name`, `lead_id`, `next_action` |
| `scroll_qualified` | Usuário alcança 50% ou 75% | `page_path`, `depth`, `page_type` |
| `service_interest` | Clique em uma solução | `service_name`, `source_page`, `language` |

Parâmetros de campanha recomendados: `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `utm_term`, `landing_page`, `first_touch_source` e `last_touch_source`. O sistema deve preservar esses valores até a conversão, sem coletar dados além do necessário.

### 4.5 Integração de SEO, GEO e BTA na Home e em Serviços

Na Home, cada solução deve responder à pergunta “em que momento da jornada isso ajuda?”. O card de SEO deve falar de ser encontrada. O card de site deve falar de ser entendida. Marca, neuromarketing, conteúdo e anúncios devem explicar como ajudam a ser escolhida. Redes sociais, CRM, conteúdo recorrente e relacionamento devem representar o estágio “fazer voltar”.

Nas páginas de Serviço, o primeiro parágrafo deve funcionar como resposta citável. O segundo deve qualificar o problema. O terceiro deve explicar o método Reinar. Depois entram prova, dúvidas e diagnóstico. Cada página deve ter uma única conversão principal e um evento específico para medir seu desempenho.

A combinação recomendada é:

- **SEO:** URL, intenção, headings, conteúdo, links internos, performance e canonical.
- **GEO:** entidade, respostas diretas, definições, FAQ visível, dados estruturados e `llms.txt`.
- **BTA:** segmentação por intenção declarada, linguagem orientada ao estágio e mensagens específicas por necessidade.
- **CRO:** CTA único, fricção baixa, formulário funcional, retorno de erro, página de obrigado e prova próxima da decisão.

## 5. Critérios de aceite para a próxima entrega

- Sitemap, manifestos e canonicals usam exatamente as mesmas URLs preferenciais.
- Todas as páginas comerciais têm `Organization`/`LocalBusiness`, `WebPage`, BreadcrumbList e, quando aplicável, Service ou FAQPage.
- O diagnóstico envia um evento de início, eventos de etapa, conclusão e lead para um destino operacional.
- Os cinco formulários deixam de depender de `mailto:` e exibem sucesso ou erro compreensível.
- Existe página de obrigado em PT-BR e estratégia definida para os outros idiomas.
- Os eventos de WhatsApp, CTA, idioma, portfólio e serviços aparecem em ambiente de teste.
- Lighthouse mobile é executado nas Homes, Serviços, Dúvidas, Contato e uma landing page de serviço.
- O Blog possui pelo menos um artigo individual com autor, data, imagem e `Article` JSON-LD.
- A página Dúvidas possui respostas visíveis e `FAQPage` validável.
- Existe pelo menos um case com contexto, solução e evidência autorizada.

## Conclusão

A Reinar já tem o esqueleto de um ecossistema de marca: narrativa, serviços, idiomas, prova institucional, conteúdo inicial e uma boa base de rastreabilidade técnica. O próximo salto não é adicionar mais páginas sem função. É ligar cada página a uma etapa da jornada, a uma resposta citável, a um evento e a um próximo passo mensurável.

A sequência mais eficiente é: corrigir URLs preferenciais, estruturar entidade e serviços, tornar diagnóstico e formulários operacionais, medir conversões e só então escalar Blog, cases e personalização. Assim, “ser achada e escolhida” deixa de ser apenas uma frase de posicionamento e passa a ser uma jornada que o site consegue explicar, provar e melhorar.
