# Fontes técnicas consultadas — 2026-12-15

As especificações da resposta técnica usam estas fontes oficiais:

- Schema.org Organization: https://schema.org/Organization
- Schema.org LocalBusiness: https://schema.org/LocalBusiness
- Schema.org Service: https://schema.org/Service
- Schema.org FAQPage: https://schema.org/FAQPage
- Google Search Central — FAQPage / histórico de disponibilidade do recurso: https://developers.google.com/search/docs/appearance/structured-data/faqpage
- Google Search Central — diretrizes gerais para dados estruturados: https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- Google Analytics — eventos recomendados: https://support.google.com/analytics/answer/9267735?hl=pt-BR
- Google Analytics — criadores de URLs e parâmetros UTM: https://support.google.com/analytics/answer/10917952?hl=pt-BR

Pontos técnicos preservados:

- `Service` suporta propriedades como `provider`, `serviceType`, `areaServed`, `audience`, `availableChannel` e `serviceOutput`.
- O Google recomenda o evento `generate_lead` para envio de formulário ou solicitação de informações e também documenta `qualify_lead`, `working_lead` e `close_convert_lead` para o ciclo de leads.
- Para campanhas, usar no mínimo `utm_source`, `utm_medium` e `utm_campaign`; os demais parâmetros úteis incluem `utm_id`, `utm_source_platform`, `utm_term` e `utm_content`.
- Os valores UTM diferenciam maiúsculas de minúsculas; a recomendação operacional é usar minúsculas e nomenclatura consistente.
- A documentação consultada registra que o recurso de rich result de FAQ foi removido em 2026, embora o tipo `FAQPage` continue sendo um vocabulário semântico válido para descrever uma página de perguntas e respostas. Implementar para compreensão sem prometer rich result.
