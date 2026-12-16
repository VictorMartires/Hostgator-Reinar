# Staging, secrets do GitHub e migração das 109 páginas

## Parte 1 — Configurar o primeiro deploy em staging

### 1. Criar o repositório GitHub

Crie um repositório privado vazio no GitHub, por exemplo:

```text
reinar-marketing-site
```

Não inicialize com README, licença ou `.gitignore` se o repositório local já possui esses arquivos. O remote atual do projeto aponta para um artefato gerenciado e não deve ser substituído sem a URL do repositório escolhido.

Depois, no computador autorizado a publicar o repositório:

```bash
git remote add github git@github.com:ORGANIZACAO/reinar-marketing-site.git
git push -u github main
```

Para o primeiro teste, crie uma branch de staging:

```bash
git switch -c staging
git push -u github staging
```

### 2. Criar usuário SSH exclusivo no servidor

No servidor de staging, criar um usuário sem acesso administrativo. O nome é apenas um exemplo:

```bash
sudo adduser --disabled-password --gecos "" reinar-deploy
sudo mkdir -p /var/www/reinar-staging/public_html/wp-content/themes/reinar-marketing
sudo chown -R reinar-deploy:www-data /var/www/reinar-staging/public_html/wp-content/themes/reinar-marketing
sudo chmod 755 /var/www/reinar-staging/public_html/wp-content/themes/reinar-marketing
```

O usuário deve ter permissão apenas para o diretório do tema. Não conceder `sudo`, acesso ao banco ou permissão para alterar `wp-config.php`, `wp-content/uploads` e plugins.

Se o provedor não permitir usuário limitado, usar pelo menos uma conta SSH exclusiva, sem compartilhar a conta administrativa principal.

### 3. Criar uma chave de deploy

No computador local ou em um ambiente seguro, gerar uma chave exclusiva para staging:

```bash
ssh-keygen -t ed25519 \
  -f ~/.ssh/reinar_staging_deploy \
  -C "github-actions-reinar-staging"
```

Não adicionar senha vazia em uma chave que também será usada fora do GitHub. A chave privada nunca deve entrar no Git.

Adicionar somente a chave pública ao servidor:

```bash
sudo install -d -m 700 -o reinar-deploy -g reinar-deploy /home/reinar-deploy/.ssh
sudo sh -c 'cat /caminho/reinar_staging_deploy.pub >> /home/reinar-deploy/.ssh/authorized_keys'
sudo chown reinar-deploy:reinar-deploy /home/reinar-deploy/.ssh/authorized_keys
sudo chmod 600 /home/reinar-deploy/.ssh/authorized_keys
```

A linha no `authorized_keys` deve usar, no mínimo:

```text
restrict ssh-ed25519 AAAA... github-actions-reinar-staging
```

Se `restrict` não for aceito pela versão do OpenSSH, usar `no-agent-forwarding,no-port-forwarding,no-X11-forwarding`.

### 4. Testar a chave antes do GitHub

```bash
ssh -i ~/.ssh/reinar_staging_deploy \
  -p PORTA \
  reinar-deploy@HOST_STAGING \
  'id && test -w /var/www/reinar-staging/public_html/wp-content/themes/reinar-marketing && echo writable'
```

O resultado esperado é o usuário `reinar-deploy` e `writable`. Se o usuário conseguir alterar outros diretórios, corrigir permissões antes de continuar.

### 5. Registrar o host conhecido

Executar a partir de um ambiente seguro e revisar a impressão digital antes de salvar:

```bash
ssh-keyscan -p PORTA HOST_STAGING
```

Comparar a fingerprint com a fornecida pelo provedor do servidor. O resultado completo, incluindo o host e a porta, será usado no secret `WP_SSH_KNOWN_HOSTS`.

### 6. Criar os secrets no GitHub

No repositório, abrir:

```text
Settings → Secrets and variables → Actions → New repository secret
```

Criar os secrets do ambiente **staging**:

| Secret | Valor |
|---|---|
| `WP_SSH_HOST` | hostname ou IP do staging, sem `https://` |
| `WP_SSH_PORT` | normalmente `22`, se for o caso |
| `WP_SSH_USER` | `reinar-deploy` |
| `WP_SSH_PRIVATE_KEY` | conteúdo completo de `~/.ssh/reinar_staging_deploy` |
| `WP_SSH_KNOWN_HOSTS` | saída revisada do `ssh-keyscan` |
| `WP_THEME_PATH` | `/var/www/reinar-staging/public_html/wp-content/themes/reinar-marketing` |

O secret `WP_SSH_PRIVATE_KEY` deve incluir as linhas de início e fim da chave. Não colar a chave em issues, pull requests, logs ou variáveis públicas.

Recomenda-se criar um Environment chamado `staging` em:

```text
Settings → Environments → New environment
```

Associar esses secrets ao Environment `staging`, em vez de deixá-los disponíveis para qualquer branch.

### 7. Ativar o workflow de staging

Copiar o exemplo:

```bash
cp .github/workflows/deploy-wp-theme-staging.yml.example \
   .github/workflows/deploy-wp-theme-staging.yml
```

Fazer commit e push:

```bash
git add .github/workflows/deploy-wp-theme-staging.yml
git commit -m "ci: ativar deploy do tema em staging"
git push github staging
```

O workflow deve aparecer em:

```text
Actions → Deploy tema WordPress em staging
```

### 8. Executar o primeiro deploy

Na aba **Actions**:

1. Selecionar `Deploy tema WordPress em staging`.
2. Conferir que a branch é `staging`.
3. Clicar em **Run workflow**.
4. Acompanhar checkout, validação, conexão SSH e `rsync`.
5. Confirmar que o caminho remoto é o diretório do tema, nunca a raiz do WordPress.

O primeiro teste deve enviar somente o scaffold. Ele não deve ativar o tema automaticamente em produção.

### 9. Validar o staging

Antes de ativar o tema no painel WordPress, verificar:

```bash
curl -I https://staging.example.com/
curl -I https://staging.example.com/wp-admin/
```

No staging, conferir:

- tema aparece em **Aparência → Temas**;
- não há fatal error;
- logo, menus, título e fallback renderizam;
- CSS carrega com status 200;
- `wp_head()` e `wp_footer()` estão presentes;
- WordPress continua acessível;
- uploads e plugins continuam intactos.

Ativar o tema manualmente no staging ou com WP-CLI depois do backup:

```bash
wp theme activate reinar-marketing --path=/var/www/reinar-staging/public_html
```

Se WP-CLI não estiver disponível, ativar pelo painel e registrar a versão do tema.

## Parte 2 — Preparar a migração das 109 páginas

### 1. Congelar o inventário atual

Usar como fonte de verdade:

```text
manus-routes.json
sitemap.xml
qa-static-audit-2026-12-15.json
```

Gerar uma tabela de migração com estas colunas:

| Coluna | Exemplo |
|---|---|
| `legacy_path` | `/lp-seo-google-ia.html` |
| `language` | `pt-BR` |
| `translation_group` | `service-seo-google-ia` |
| `new_post_id` | preenchido após criar a página |
| `canonical_url` | URL final com `.html` |
| `status` | `pending`, `staging`, `approved`, `production` |
| `source_hash` | hash do HTML antes da migração |
| `qa_url` | URL do staging |

Não migrar uma página sem preencher `translation_group` quando houver equivalente em outro idioma.

### 2. Preservar `.html` como URL canônica

Durante a migração, não trocar simultaneamente o formato de URL. Cada página deve continuar respondendo, por exemplo:

```text
https://reinarmarketing.com.br/lp-seo-google-ia.html
https://reinarmarketing.com.br/en/lp-seo-google-ia.html
https://reinarmarketing.com.br/es/lp-seo-google-ia.html
https://reinarmarketing.com.br/de/lp-seo-google-ia.html
```

A forma mais segura é criar um pequeno plugin de infraestrutura, separado do tema, que registre as rotas legadas e resolva cada `legacy_path` para o `post_id` correto. Não depender apenas do slug automático do WordPress, porque páginas multilíngues, `index.html`, documentos legais e rotas com nomes diferentes exigem um mapa explícito.

O plugin deve:

1. registrar uma query var como `reinar_legacy_path`;
2. adicionar rewrite rules para caminhos terminados em `.html`;
3. buscar o `post_id` pelo meta `_reinar_legacy_path`;
4. carregar o template correto da página;
5. definir canonical e Schema com a URL legada;
6. chamar `flush_rewrite_rules()` apenas na ativação/desativação, nunca em todo carregamento.

Não colocar esse roteamento crítico somente em `functions.php`; um plugin de infraestrutura mantém as URLs mesmo se o tema mudar.

### 3. Criar as páginas no WordPress

Para cada HTML:

1. criar uma página ou post equivalente;
2. importar o conteúdo textual e as imagens;
3. registrar o valor exato de `_reinar_legacy_path`;
4. registrar `_reinar_language`;
5. registrar `_reinar_translation_group`;
6. associar o template correto;
7. manter os títulos, H1, metadescrição e CTA da versão validada;
8. não copiar o JSON-LD antigo de forma duplicada se o tema já o gerar;
9. salvar como rascunho antes do QA;
10. publicar no staging somente após a revisão.

O conteúdo e o Schema devem ser equivalentes ao HTML atual. Uma página de solução deve continuar com `Service`; a página Dúvidas só deve ter `FAQPage` quando as respostas estiverem visíveis.

### 4. Preservar `hreflang`

Cada grupo de tradução deve ter um mapa explícito. Exemplo:

```json
{
  "translation_group": "service-seo-google-ia",
  "pt-BR": "https://reinarmarketing.com.br/lp-seo-google-ia.html",
  "en": "https://reinarmarketing.com.br/en/lp-seo-google-ia.html",
  "es": "https://reinarmarketing.com.br/es/lp-seo-google-ia.html",
  "de": "https://reinarmarketing.com.br/de/lp-seo-google-ia.html",
  "x-default": "https://reinarmarketing.com.br/lp-seo-google-ia.html"
}
```

No `<head>` de cada página, gerar exatamente os alternates que existem:

```html
<link rel="alternate" hreflang="pt-BR" href="https://reinarmarketing.com.br/lp-seo-google-ia.html">
<link rel="alternate" hreflang="en" href="https://reinarmarketing.com.br/en/lp-seo-google-ia.html">
<link rel="alternate" hreflang="es" href="https://reinarmarketing.com.br/es/lp-seo-google-ia.html">
<link rel="alternate" hreflang="de" href="https://reinarmarketing.com.br/de/lp-seo-google-ia.html">
<link rel="alternate" hreflang="x-default" href="https://reinarmarketing.com.br/lp-seo-google-ia.html">
```

Regras obrigatórias:

- o `hreflang` precisa ser recíproco;
- cada URL deve ser absoluta e canônica;
- `pt-BR` deve ser usado para português do Brasil;
- `en`, `es` e `de` devem corresponder ao idioma real da página;
- não apontar para uma URL que retorna 404, redirect inesperado ou idioma incorreto;
- não adicionar alternates a documentos sem tradução correspondente;
- manter o `x-default` em uma URL de entrada definida pela estratégia;
- não gerar duas listas diferentes de `hreflang` pelo tema e por plugin.

### 5. Preservar canonical e Schema

Em cada página migrada:

```html
<link rel="canonical" href="https://reinarmarketing.com.br/caminho-exato.html">
```

O JSON-LD deve usar o mesmo endereço:

```text
URL canônica + #webpage
URL canônica + #breadcrumb
URL canônica + #service, quando aplicável
```

O `Organization` deve continuar com um ID estável global:

```text
https://reinarmarketing.com.br/#organization
```

Não gerar canonical com a URL interna do staging quando a página estiver sendo preparada para produção. No staging, usar ambiente protegido e `noindex`; a versão publicada deve receber o domínio final.

## Parte 3 — Ordem exata de migração

### Lote 0 — infraestrutura

Migrar e testar primeiro o tema, o plugin de rotas legadas, assets, menus e geração de metadata. Não migrar conteúdo ainda.

### Lote 1 — páginas institucionais

Migrar:

```text
index.html
sobre.html
contato.html
duvidas.html
equipe.html
portfolio.html
blog.html
servicos.html
```

Validar navegação, footer, mapa, equipe, menu de idiomas e CTAs.

### Lote 2 — serviços PT-BR

Migrar as 12 páginas de solução em português. Confirmar que cada uma tem `Service`, breadcrumb, CTA e conteúdo visível correspondente.

### Lote 3 — traduções

Migrar EN, ES e DE usando os mesmos `translation_group` dos equivalentes PT-BR. Não traduzir somente o Schema: título, H1, description, corpo, CTA, breadcrumb e `lang` precisam coincidir.

### Lote 4 — legais e arquivos auxiliares

Migrar ou manter sob estratégia explícita:

```text
legal-notice.html
privacy-policy.html
termos-legais.html
robots.txt
sitemap.xml
llms.txt
```

Os documentos legais sem equivalentes traduzidos não devem receber `hreflang` inventado.

## Parte 4 — QA antes do corte

### Comparação de rotas

Para cada uma das 109 páginas:

```bash
curl -fsS -o /tmp/old.html https://old-staging.example.com/caminho.html
curl -fsS -o /tmp/new.html https://new-staging.example.com/caminho.html
```

Verificar status 200, `Content-Type: text/html`, title, description, canonical, H1, idioma, quantidade de alternates, links internos, JSON-LD e imagens.

### Teste de `hreflang`

Para cada URL, coletar todos os `link[rel=alternate][hreflang]` e confirmar:

1. o alvo retorna 200;
2. o alvo possui canonical para si mesmo;
3. o alvo devolve o link de volta;
4. os quatro idiomas apontam para o grupo correto;
5. `x-default` é consistente.

### Teste de conteúdo e layout

Repetir os viewports já utilizados:

```text
1366 × 768
390 × 844
320 × 700
```

Rodar também teclado, foco, menu mobile, seletor de idiomas, formulário, WhatsApp, mapa e imagens WebP.

### Teste de leads

No staging:

- `site_context` deve disparar uma vez;
- `form_start` deve disparar no primeiro foco;
- envio aceito deve gerar um único `generate_lead`;
- 422, 429, 5xx e timeout devem gerar `form_error`;
- nenhum evento deve conter nome, e-mail, telefone, empresa ou texto livre;
- a mesma `Idempotency-Key` não pode criar um segundo lead;
- repetir em PT-BR, EN, ES e DE.

### Teste de indexação

Manter staging protegido por autenticação ou `noindex` e bloquear sua indexação. Não testar a versão de staging como se fosse produção no Search Console.

Antes do corte de produção:

- conferir sitemap final;
- conferir robots final;
- conferir canonical de produção;
- remover `noindex` somente no ambiente de produção;
- solicitar nova leitura das páginas prioritárias após o deploy.

## Parte 5 — Corte e rollback

O corte deve ocorrer em janela autorizada e seguir esta ordem:

1. backup de banco e arquivos;
2. registrar commit, tema ativo e versão dos plugins;
3. ativar modo de manutenção se necessário;
4. deploy do tema e plugin de rotas;
5. ativar tema em produção;
6. limpar cache do WordPress, servidor e CDN;
7. testar Home, Contato, uma solução, Equipe, Blog e um URL de cada idioma;
8. verificar Search Console, GA4 e endpoint;
9. monitorar logs e status 200;
10. manter o tema anterior para rollback.

Se houver erro de rota, fatal error, queda de conversão ou duplicidade de Schema, reativar o tema anterior, limpar cache e restaurar o backup. Não apagar a versão anterior no primeiro deploy.

## Critério de aceite da migração

A migração está pronta quando as 109 URLs respondem com o status esperado, mantêm `.html`, canonical e conteúdo equivalente, todos os grupos de tradução têm `hreflang` recíproco, não há duplicidade de Schema, os formulários funcionam sem PII no GA4, as rotas legais estão documentadas e o rollback foi testado em staging.


## Anexo — plugin e validação automatizada

O plugin de infraestrutura está em:

```text
wordpress-plugin/reinar-legacy-routes/reinar-legacy-routes.php
```

Ele deve ser instalado em `wp-content/plugins/reinar-legacy-routes/`, separado de `wp-content/themes/reinar-marketing/`. O plugin resolve o conteúdo por `_reinar_legacy_path`; o tema não deve conter as regras críticas de roteamento.

Para o plugin, executar no CI ou no servidor de staging:

```bash
php -l wordpress-plugin/reinar-legacy-routes/reinar-legacy-routes.php
wp plugin activate reinar-legacy-routes --path=/var/www/reinar-staging/public_html
wp rewrite flush --hard --path=/var/www/reinar-staging/public_html
```

O `flush` deve ser uma operação controlada de ativação/migração, não parte de cada request.

O validador automatizado está em:

```text
tools/validate_seo_links.py
```

Teste offline contra os arquivos locais:

```bash
python3 tools/validate_seo_links.py --local-root . --sitemap sitemap.xml
```

Teste HTTP contra o staging:

```bash
python3 tools/validate_seo_links.py \
  --base-url https://staging.example.com \
  --sitemap https://staging.example.com/sitemap.xml
```

O teste bloqueia canonical ausente ou duplicada, canonical divergente da URL do sitemap, redirect inesperado, `hreflang` duplicado, destino ausente, falta de `x-default` e falta de reciprocidade.

A execução contra o inventário atual encontrou **52 divergências de canonical**: as URLs listadas no sitemap usam caminhos com `.html`, enquanto diversas páginas localizadas apontam canonical para o diretório do idioma, como `/en/`, `/es/`, `/de/` ou `/pt-br/`. Esse resultado é uma evidência importante para a migração: antes do corte, corrigir ou documentar intencionalmente cada canonical. Não considerar a migração pronta enquanto o teste retornar falhas.
