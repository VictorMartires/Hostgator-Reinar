# Reinar Legacy Routes

Plugin de infraestrutura para preservar URLs legadas com extensão `.html` durante a migração do site estático para WordPress.

## Responsabilidades

O plugin registra uma rewrite rule para caminhos terminados em `.html`, adiciona a query var `reinar_legacy_path`, busca a página pelo meta `_reinar_legacy_path` e ajusta a consulta principal para o post ou page correspondente. O tema continua responsável pelo layout e pelo conteúdo visual.

O plugin também pode publicar canonical e `hreflang` a partir de `_reinar_canonical_url` e `_reinar_hreflang_map`. Se um plugin SEO for escolhido como fonte de verdade, desativar essa saída com:

```php
add_filter('reinar_legacy_routes_output_seo_links', '__return_false');
```

Nunca manter duas fontes publicando canonical ou `hreflang`.

## Metadata esperada

```text
_reinar_legacy_path       /lp-seo-google-ia.html
_reinar_language          pt-BR
_reinar_translation_group service-seo-google-ia
_reinar_canonical_url     https://reinarmarketing.com.br/lp-seo-google-ia.html
_reinar_hreflang_map      JSON com pt-BR, en, es, de e x-default
```

## Ativação

1. Copiar o plugin para `wp-content/plugins/reinar-legacy-routes/`.
2. Ativar no staging.
3. Confirmar que a ativação executou `flush_rewrite_rules()` uma vez.
4. Criar/importar os posts com `_reinar_legacy_path` exato.
5. Ativar o tema `reinar-marketing`.
6. Validar URLs, canonical, `hreflang` e Schema.

Não executar `flush_rewrite_rules()` em cada request. Não colocar as regras críticas somente no tema, pois elas precisam sobreviver à troca de tema.

## Relação com o tema

O tema deployado deve:

- chamar `wp_head()` e `wp_footer()`;
- não imprimir canonical ou `hreflang` se o plugin ou um plugin SEO já for a fonte de verdade;
- usar `reinar_legacy_routes_canonical_url()` para Schema quando a função existir;
- usar o post atual para renderizar `front-page.php`, `page.php` ou templates específicos;
- preservar os assets e os IDs do grafo institucional.

## Testes

Usar:

```bash
python3 tools/validate_seo_links.py --local-root . --sitemap sitemap.xml
python3 tools/validate_seo_links.py --base-url https://staging.example.com --sitemap https://staging.example.com/sitemap.xml
```

O validador verifica status 200, redirects inesperados, uma única canonical, canonical autorreferente, duplicidade de idioma, destinos `hreflang` existentes no sitemap e presença de `x-default` quando houver alternates.
