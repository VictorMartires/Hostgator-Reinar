# Roteiro da apresentação — migração WordPress e QA SEO

## Slide 1 — Reinar Marketing

Esta apresentação resume a migração do site da Reinar Marketing para WordPress. O objetivo é evoluir a engenharia do site sem perder o que já funciona: as URLs atuais, a identidade visual, o conteúdo, os sinais de SEO e a capacidade de gerar diagnósticos e leads.

A arquitetura proposta mantém o tema leve e separa dele o plugin responsável pela infraestrutura das rotas legadas. A migração será conduzida em staging, com validações automáticas antes de qualquer decisão de produção.

## Slide 2 — O que precisa permanecer intacto

A primeira decisão é preservar as URLs com extensão `.html`. Elas fazem parte do patrimônio de indexação do site e não devem ser removidas por conveniência técnica.

O conteúdo visível e o Schema precisam continuar coerentes. A identidade da Reinar também precisa permanecer reconhecível no tema novo, com a paleta, o tom e a apresentação orientada ao benefício.

O rastreamento seguirá uma regra simples: o evento `generate_lead` só será publicado depois que o endpoint aceitar o lead. Nenhum dado pessoal será enviado ao dataLayer ou ao GA4.

A produção permanece intocada durante o desenvolvimento. Toda alteração passa por branch, staging, validação e rollback documentado.

## Slide 3 — Tema leve e plugin de infraestrutura

O tema é responsável pela apresentação. Ele concentra layout, componentes, `wp_head()`, `wp_footer()` e a identidade visual da Reinar.

O plugin é responsável pela infraestrutura. Ele reconhece uma URL terminada em `.html`, adiciona a variável de consulta, localiza o conteúdo correto e preserva as regras de canonical e hreflang.

O fluxo começa na URL publicada e termina na página WordPress correta. O `flush_rewrite_rules()` acontece apenas na ativação ou desativação do plugin. Essa decisão evita custo e instabilidade em requisições normais.

A separação também facilita manutenção. Podemos trocar o tema sem perder as rotas e podemos evoluir as regras de infraestrutura sem transformar o tema em um sistema difícil de manter.

## Slide 4 — Cinco metadados por página

Cada página migrada recebe um mapa explícito.

`_reinar_legacy_path` guarda a rota original. `_reinar_language` identifica o idioma. `_reinar_translation_group` relaciona as versões equivalentes.

`_reinar_canonical_url` registra a canonical autorreferente. `_reinar_hreflang_map` registra os destinos em português, inglês, espanhol, alemão e `x-default`.

A canonical de uma página localizada não deve apontar para a home do idioma. Ela deve apontar para a própria URL publicada, incluindo `.html`. O hreflang conecta as traduções, mas não substitui a canonical.

## Slide 5 — Migração das 109 páginas

A migração será dividida em quatro fases.

Primeiro, inventariamos as 109 páginas, os quatro idiomas, o sitemap, as rotas e os riscos conhecidos. Depois modelamos páginas e metadados no WordPress, mantendo o conteúdo visível como fonte de verdade para o Schema.

Na terceira fase, importamos o conteúdo em staging com o tema e o plugin ativos. Nenhuma página de produção é substituída nesse momento.

Na quarta fase, fazemos o aceite. O validador precisa estar verde, o rastreamento precisa disparar uma vez e o rollback precisa estar disponível. A promoção só acontece depois desses critérios.

## Slide 6 — As 52 canonicals antes do staging

O inventário encontrou 52 divergências. O sitemap lista URLs específicas terminadas em `.html`, mas várias páginas localizadas apontam a canonical para o diretório do idioma.

Isso gera sinais contraditórios para os mecanismos de busca. A correção é autorreferente: cada página deve canonicalizar a própria URL que aparece no sitemap.

O processo começa com dry-run. O script lista os candidatos e não modifica arquivos. Depois fazemos uma revisão humana, aplicamos a correção em uma branch com backup e rodamos novamente o validador.

A opção `--write` é explícita. A produção não é alterada automaticamente. O mesmo mapa será levado ao WordPress por meio dos metadados do plugin.

## Slide 7 — Validador SEO no pipeline

O validador começa pelo sitemap. Para cada URL, ele verifica existência, status lógico 200 e ausência de redirect inesperado.

Depois confere se há exatamente uma canonical e se ela é igual à URL listada. Também verifica duplicidade de idiomas, existência dos destinos, presença de `x-default` e reciprocidade entre as traduções.

No pull request, a validação local impede que um erro chegue à branch de staging. A validação HTTP de staging é manual para evitar carga acidental e para garantir que o ambiente esteja pronto.

O workflow publica um resumo no GitHub e salva o log como artifact. O merge fica bloqueado quando uma regra essencial falha.

## Slide 8 — Critérios de aceite

Antes do deploy em produção, o plugin precisa passar pelo lint de PHP. O validador local precisa estar verde e o mesmo resultado precisa aparecer no staging HTTP.

O Schema de Service e FAQPage deve refletir conteúdo visível. O evento `generate_lead` deve aparecer uma única vez no DebugView, depois da resposta aceita do endpoint e sem PII.

O rollback precisa estar testado. O tema anterior, o backup e o commit de reversão devem estar disponíveis.

O próximo passo é corrigir as canonicals em uma branch, abrir o pull request e deixar o CI confirmar o resultado. Só depois disso começa a migração controlada para staging.
