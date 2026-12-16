# QA de captação, dataLayer, GTM e GA4 DebugView

## Pré-condições

Usar um ambiente de homologação ou uma configuração do GTM com o mesmo container, mas com tags de produção bloqueadas. Definir uma propriedade ou fluxo de dados GA4 de teste. Usar endereços e telefones fictícios nos testes. O endpoint de homologação deve aceitar `Idempotency-Key` e retornar um `lead_id` previsível apenas para o ambiente de teste.

Instalar a extensão Google Tag Assistant no navegador de QA. Abrir o site com `?gtm_debug=x` ou iniciar uma sessão pelo modo Preview do GTM. Ativar o modo de depuração do GA4 por uma destas opções: Google Tag Assistant com Preview ativo, extensão Google Analytics Debugger ou parâmetro `debug_mode` na configuração do fluxo de teste. Não colocar `debug_mode` permanentemente em produção.

## 1. Validação do HTML e JSON-LD

| Teste | Procedimento | Resultado esperado |
|---|---|---|
| Grafo institucional | Abrir Home e uma página de solução; visualizar o HTML original. | Existe JSON-LD no HTML inicial, com `@id` estável para Organization, WebSite e WebPage. |
| Service | Abrir cada uma das 12 páginas de solução. | Existe um `Service` com `provider` apontando para `#organization`, URL canônica e texto equivalente visível. |
| BreadcrumbList | Conferir uma página interna. | A sequência começa em Início, segue a hierarquia visível e usa URLs canônicas. |
| Idiomas | Repetir em PT-BR, EN, ES e DE. | `inLanguage`, título, descrição e breadcrumb correspondem à versão visitada. |
| FAQ | Abrir Dúvidas. | Cada `Question` e `Answer` do JSON-LD existe no conteúdo visível. |

Executar o Schema Markup Validator. Usar o Rich Results Test somente para os tipos que o Google ainda testa. O `Service`, o `Organization` e o grafo semântico devem ser avaliados no Schema Validator. A FAQ deve ser validada sem critério de aprovação baseado em rich result.

## 2. Validação do contexto e UTMs

Abrir uma janela anônima com a URL abaixo:

```text
/diagnostico.html?utm_id=rmk-qa-001&utm_source=google&utm_medium=paid_search&utm_campaign=qa-lead&utm_source_platform=google_ads&utm_term=seo&utm_content=hero-a
```

No DevTools, executar:

```js
sessionStorage.getItem('reinar_first_touch')
sessionStorage.getItem('reinar_last_touch')
sessionStorage.getItem('reinar_first_landing_page')
window.dataLayer
```

O primeiro acesso deve registrar os parâmetros em first touch e last touch. Navegar para outra página sem UTMs. O first touch deve permanecer. O last touch deve permanecer com a última campanha conhecida. Fazer novo acesso com outra campanha. O first touch não muda e o last touch é atualizado.

Confirmar que os valores são minúsculos. Confirmar que nenhuma chave contém e-mail, telefone, nome, empresa ou texto livre.

## 3. Validação no GTM Preview

Iniciar o Preview do GTM e abrir a página que contém o formulário com `data-lead-form`. Na linha do tempo do Tag Assistant, verificar nesta ordem:

| Momento | Evento esperado | Verificações |
|---|---|---|
| Carregamento | `site_context` | idioma, tipo de página, landing page e origem. |
| Primeiro foco no formulário | `form_start` | disparado uma vez por formulário. |
| Erro local de validação | nenhum `generate_lead` | o navegador foca o campo inválido e não envia POST. |
| Erro de endpoint | `form_error` | `error_type`, status e formulário, sem PII. |
| Sucesso do endpoint | `generate_lead` | `lead_id`, idioma, formulário e necessidade. |
| Redirecionamento | `thank_you_view` | página de obrigado, `form_name` e `lead_id` não identificável. |

Abrir cada evento no Tag Assistant e revisar o objeto completo. A tag GA4 Event deve disparar somente para `generate_lead` no fluxo de conversão. A tag de `form_error` deve existir para monitoramento, mas não pode marcar conversão.

## 4. Validação no GA4 DebugView

1. Abrir a propriedade GA4 de teste.
2. Acessar **Administrador > Exibição de dados > DebugView**.
3. Manter o navegador de QA no mesmo dispositivo e com o modo de depuração ativo.
4. Recarregar a página e conferir `site_context`.
5. Focar o formulário e conferir `form_start`.
6. Enviar um formulário de teste aceito pelo endpoint.
7. Conferir `generate_lead` em poucos segundos.
8. Abrir o evento e validar os parâmetros permitidos.
9. Confirmar que o evento não contém `name`, `email`, `phone`, `telephone`, `company`, `message`, CPF, CNPJ ou conteúdo livre.
10. Repetir o envio com o mesmo `Idempotency-Key` no ambiente de teste. O endpoint deve devolver o mesmo resultado sem criar um segundo lead.

Parâmetros esperados em `generate_lead`:

```text
form_name = diagnostico_reinar
lead_id = identificador técnico não identificável
language = pt-BR, en, es ou de
page_path = caminho da página
page_type = diagnostic ou institutional
service_name = serviço, quando aplicável
primary_need = categoria controlada
company_stage = categoria controlada
```

Marcar `generate_lead` como conversão somente depois que o evento aparecer corretamente no DebugView. O DebugView é uma ferramenta de teste; a análise histórica e a confirmação da conversão devem ser verificadas também no relatório de eventos depois do processamento dos dados.

## 5. Matriz de cenários do endpoint

| Cenário | Resposta | Site | GA4 |
|---|---:|---|---|
| Payload válido | 200/201 | salva `lead_id` e redireciona | envia `generate_lead` |
| Campo obrigatório ausente | 400 | mantém o formulário e mostra erro | envia `form_error`, sem conversão |
| Payload inválido | 422 | mostra mensagem genérica | envia `form_error` sem conteúdo livre |
| Muitas tentativas | 429 | pede nova tentativa depois | não envia `generate_lead` |
| Endpoint indisponível | 5xx ou timeout | mostra erro e habilita reenvio | envia `form_error` |
| Chave idempotente repetida | 200/409 definido no contrato | não duplica o lead | no máximo um `generate_lead` |
| Consentimento recusado | 200 conforme política | salva somente o necessário | não aciona tags de marketing não essenciais |

## 6. Testes de privacidade

Inspecionar `window.dataLayer` antes e depois do envio. Pesquisar pelos termos `@`, `email`, `phone`, `telefone`, `name`, `message` e `company`. Os campos pessoais podem existir apenas no corpo do `fetch` enviado ao endpoint, quando o usuário tiver preenchido o formulário e fornecido o consentimento exigido.

Verificar no Network do navegador se o POST usa HTTPS, `Content-Type: application/json` e `Idempotency-Key`. Conferir se o endpoint não devolve dados pessoais na resposta. Validar CORS para os domínios oficiais e rejeitar origens não autorizadas no servidor.

## 7. Critérios de aprovação P0

A entrega P0 está aprovada quando todos os itens abaixo forem verdadeiros:

- `site_context` e `form_start` aparecem uma vez por carregamento e início de interação.
- Um envio aceito cria exatamente um `generate_lead` com `lead_id` técnico.
- Um envio recusado cria `form_error` e nunca `generate_lead`.
- O GTM Preview mostra a tag GA4 correta no evento correto.
- O GA4 DebugView recebe `generate_lead` com os parâmetros permitidos.
- Nenhuma PII aparece no `dataLayer`, nos parâmetros GA4 ou na resposta do endpoint.
- UTMs são preservadas em first touch e last touch segundo a regra definida.
- A chave de idempotência impede duplicação no endpoint.
- O fluxo funciona nos quatro idiomas e em desktop e mobile.
- O Schema Validator não apresenta erro estrutural no grafo institucional ou nas páginas de solução.

Registrar evidências com capturas do GTM Preview, DebugView, Network e validações de Schema. Guardar data, ambiente, URL testada, navegador e resultado de cada cenário.
