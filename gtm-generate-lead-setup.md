# Configuração do GTM para `generate_lead`

## 1. Pré-requisitos

O site deve carregar o container do Google Tag Manager antes do script de tracking. O formulário deve enviar um POST para o endpoint e, em caso de sucesso, publicar no `dataLayer`:

```js
window.dataLayer.push({
  event: 'generate_lead',
  form_name: 'diagnostico_reinar',
  lead_id: 'ld_01JEXAMPLE123',
  page_path: '/diagnostico.html',
  page_type: 'diagnostic',
  language: 'pt-BR',
  primary_need: 'seo',
  company_stage: 'growth'
});
```

O objeto não pode conter nome, e-mail, telefone, empresa, mensagem, CPF, CNPJ ou qualquer texto livre. `lead_id` é apenas um identificador técnico.

## 2. Criar as variáveis de camada de dados

No GTM, acessar **Variáveis > Nova > Variável da camada de dados**. Criar uma variável para cada chave:

| Nome no GTM | Nome da camada de dados |
|---|---|
| `DLV - form_name` | `form_name` |
| `DLV - lead_id` | `lead_id` |
| `DLV - page_path` | `page_path` |
| `DLV - page_type` | `page_type` |
| `DLV - language` | `language` |
| `DLV - primary_need` | `primary_need` |
| `DLV - company_stage` | `company_stage` |

Selecionar **Versão 2** da variável da camada de dados. Não criar variáveis GA4 para campos pessoais.

## 3. Criar o acionador

Acessar **Acionadores > Novo > Evento personalizado** e configurar:

- **Nome:** `CE - generate_lead`
- **Nome do evento:** `generate_lead`
- **Usar correspondência regex:** desativado
- **Este acionador é ativado em:** todos os eventos personalizados

Se o mesmo container tratar múltiplas marcas, limitar o acionador por uma variável adicional, como `site_name = reinar`, ou por hostname autorizado.

## 4. Criar a tag GA4 Event

Acessar **Tags > Nova > Google Analytics: evento do GA4**. Selecionar a tag de configuração do GA4 ou o fluxo web correto.

Configurar:

- **Nome da tag:** `GA4 - generate_lead`
- **Nome do evento:** `generate_lead`
- **Acionador:** `CE - generate_lead`

Adicionar estes parâmetros de evento:

| Parâmetro GA4 | Valor |
|---|---|
| `form_name` | `{{DLV - form_name}}` |
| `lead_id` | `{{DLV - lead_id}}` |
| `page_path` | `{{DLV - page_path}}` |
| `page_type` | `{{DLV - page_type}}` |
| `language` | `{{DLV - language}}` |
| `primary_need` | `{{DLV - primary_need}}` |
| `company_stage` | `{{DLV - company_stage}}` |

Não enviar o conteúdo dos campos `email`, `name`, `company`, `phone` ou `message`. Não usar esses campos como parâmetros, nomes de eventos ou valores de dimensão personalizada.

## 5. Criar a conversão no GA4

Publicar primeiro em ambiente de teste. Abrir **Administrador > Eventos** e aguardar o evento `generate_lead` aparecer. Ativar **Marcar como conversão** somente depois de confirmar o fluxo completo.

Em propriedades que já usam o novo menu de conversões, acessar **Administrador > Conversões > Novo evento de conversão**, informar exatamente `generate_lead` e salvar.

Manter `cta_click`, `form_start` e `form_error` como eventos de diagnóstico. Eles não devem ser a conversão primária de lead.

## 6. Teste no GTM Preview

1. Acessar **Workspace > Preview** no GTM.
2. Informar a URL da página do formulário.
3. Conectar o Tag Assistant.
4. Focar o primeiro campo do formulário.
5. Confirmar `form_start` uma única vez.
6. Enviar um payload válido de teste.
7. Selecionar `generate_lead` na linha do tempo.
8. Confirmar que `GA4 - generate_lead` aparece em **Tags Fired**.
9. Abrir **Values** e revisar todos os parâmetros.
10. Pesquisar visualmente por e-mail, telefone e texto livre. Esses dados não podem aparecer.

Testar também uma falha de validação, um erro 422 e um timeout. Nesses casos, deve existir `form_error` e a tag `GA4 - generate_lead` não pode disparar.

## 7. Teste no GA4 DebugView

1. Usar a propriedade GA4 de teste.
2. Manter o Tag Assistant Preview conectado ou ativar o modo de depuração para o dispositivo.
3. Abrir **Administrador > DebugView**.
4. Recarregar a página e confirmar `site_context`.
5. Focar o formulário e confirmar `form_start`.
6. Enviar o formulário de teste.
7. Selecionar `generate_lead` no fluxo de eventos.
8. Conferir `form_name`, `lead_id`, `language`, `page_path` e categorias controladas.
9. Confirmar a ausência de PII.
10. Repetir a tentativa com a mesma chave de idempotência e confirmar que não há segundo lead.

O DebugView deve mostrar o evento em poucos segundos. A conversão e os relatórios padrão podem levar mais tempo para processar. Depois da validação, consultar **Relatórios > Aquisição > Aquisição de usuários** ou o relatório de eventos para confirmar o processamento.

## 8. Publicação

Antes de publicar, criar uma versão do GTM com nome semelhante a `GA4 generate_lead — P0`. Revisar o resumo da versão, o hostname e os acionadores. Publicar somente após registrar evidências do Preview, DebugView, Network e resposta do endpoint.

Depois da publicação, fazer um teste real controlado em cada idioma. Confirmar que o CRM recebe o lead uma vez, que a página de obrigado abre e que `generate_lead` não aparece duplicado.

## 9. Diagnóstico rápido

| Sintoma | Causa provável | Ação |
|---|---|---|
| `generate_lead` no console, mas não no GTM | Evento publicado antes da inicialização do `dataLayer` ou nome divergente | Inicializar `window.dataLayer` antes do GTM e usar exatamente `generate_lead`. |
| Evento no GTM, mas tag não dispara | Acionador com nome incorreto | Conferir o nome exato, sem espaços e sem acentos. |
| Tag dispara, mas não aparece no DebugView | Fluxo GA4 incorreto ou modo debug ausente | Conferir Measurement ID e habilitar Preview/DebugView. |
| Lead duplicado | Endpoint sem idempotência ou submit duplo | Respeitar `Idempotency-Key`, bloquear o botão e tratar reenvio. |
| Conversão com dados pessoais | Parâmetros do formulário mapeados indevidamente | Remover PII das variáveis e do objeto do evento. |
| `form_error` dispara como conversão | Tag ou evento marcado incorretamente | Remover conversão de `form_error` e manter apenas monitoramento. |

## Fontes oficiais

- [GA4 — eventos recomendados](https://support.google.com/analytics/answer/9267735?hl=pt-BR)
- [Google Tag Manager — documentação](https://support.google.com/tagmanager/)
- [Google Search Central — Review snippet](https://developers.google.com/search/docs/appearance/structured-data/review-snippet)
- [Google Search Central — Local business](https://developers.google.com/search/docs/appearance/structured-data/local-business)
- [Google Search Central — políticas gerais de dados estruturados](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
