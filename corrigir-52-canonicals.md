# Correção das 52 divergências de canonical

## Diagnóstico

O inventário atual encontrou 52 divergências porque o `sitemap.xml` lista as URLs legadas com `.html`, enquanto várias páginas localizadas apontam a canonical para o diretório de idioma (`/pt-br/`, `/en/`, `/es/` ou `/de/`). Essa combinação cria um sinal contraditório: a URL publicada é uma página específica, mas a canonical declara outra URL.

## Regra de correção

Para cada URL do sitemap, a canonical deve ser única, absoluta, autorreferente e preservar a extensão `.html`:

```html
<link rel="canonical" href="https://reinarmarketing.com.br/en/lp-seo-google-ia.html">
```

Não substituir a URL por uma versão sem extensão, não canonicalizar todas as páginas de um idioma para a home do idioma e não criar redirect como atalho. A correção deve ser aplicada somente à página correspondente à URL do sitemap.

## Procedimento seguro

1. Criar uma branch de migração, nunca escrever diretamente na produção.
2. Executar o diagnóstico sem alterar arquivos:

```bash
python3 tools/fix_static_canonicals.py \
  --root . \
  --sitemap sitemap.xml
```

3. Conferir a lista de candidatos. O resultado esperado para o inventário atual é 52 divergências, sem arquivos ausentes e sem páginas com zero ou mais de uma canonical.
4. Fazer revisão humana de páginas localizadas, home, blog, legais e landing pages. Confirmar que o `loc` do sitemap é a URL que deve permanecer indexável.
5. Aplicar somente após a revisão, criando backup fora da árvore publicada:

```bash
python3 tools/fix_static_canonicals.py \
  --root . \
  --sitemap sitemap.xml \
  --write \
  --backup-dir ../reinar-canonical-backup
```

6. Rodar o validador local:

```bash
python3 tools/validate_seo_links.py --local-root . --sitemap sitemap.xml
```

7. Revisar `git diff`, `git diff --check` e o número de arquivos alterados. O patch esperado deve conter somente tags `<link rel="canonical">` nas páginas divergentes.
8. Repetir no WordPress usando `_reinar_canonical_url` e `_reinar_legacy_path`; não editar `header.php` para inserir URLs específicas. O plugin de infraestrutura deve continuar separado do tema.

## Hreflang e grupos multilíngues

A canonical de cada idioma é a própria URL `.html`. O grupo de tradução deve apontar para as quatro páginas equivalentes e para `x-default`, com links recíprocos. O destino do `hreflang` não substitui a canonical e não deve apontar para diretórios genéricos.

## Bloqueio antes de staging

Não promover a migração se houver qualquer uma destas condições: canonical ausente ou duplicada; canonical divergente do `loc`; URL `.html` redirecionando sem decisão documentada; destino `hreflang` inexistente; idioma duplicado; ausência de `x-default`; reciprocidade quebrada; ou conteúdo/schema que não corresponda ao HTML visível.

A produção não deve ser alterada automaticamente. O script tem dry-run por padrão e exige `--write` explícito, com backup, para reduzir risco operacional.
