# Deploy do site Reinar em servidor com WordPress

## Decisão recomendada

Usar um **tema próprio leve chamado `reinar-marketing`**, sem tema-pai, sem Elementor, Divi ou outro page builder como dependência estrutural.

A base deve ser um tema WordPress clássico, com PHP mínimo e HTML semântico server-rendered. O tema deve reutilizar a identidade atual — navy, azul royal, coral, Poppins/Inter conforme a definição final do front-end — e carregar o CSS e JavaScript já auditados de forma controlada.

### Por que não usar um tema genérico

O site atual tem 109 páginas HTML, quatro idiomas, JSON-LD específico, canonical, `hreflang`, sitemap, imagens responsivas e uma narrativa visual própria. Um tema genérico acrescentaria markup, CSS, JavaScript e decisões de layout que podem:

- alterar o HTML que já foi validado;
- duplicar `title`, canonical ou Schema;
- prejudicar LCP, INP e CLS;
- criar dependência de page builder;
- dificultar a manutenção do grafo institucional e das páginas de solução;
- complicar a preservação das rotas PT-BR, EN, ES e DE.

O tema próprio mantém o controle da camada semântica e permite usar o WordPress para conteúdo, blog, mídia e operação editorial, sem entregar a estrutura do site a um editor visual pesado.

## Estado atual verificado

- Stack atual: HTML estático, CSS puro e JavaScript vanilla.
- 109 páginas HTML no repositório.
- Quatro idiomas: PT-BR, inglês, espanhol e alemão.
- Não existe `wp-config.php`, `functions.php`, tema WordPress ou workflow GitHub no repositório.
- O remote atual aponta para um artefato gerenciado do projeto, não para um repositório GitHub público ou privado escolhido pelo usuário.
- O site possui `sitemap.xml`, `robots.txt`, `llms.txt`, JSON-LD, assets locais e relatórios de QA.

## Arquitetura alvo

```text
GitHub repository
  ├── wordpress-theme/reinar-marketing/
  │   ├── style.css
  │   ├── functions.php
  │   ├── front-page.php
  │   ├── page.php
  │   ├── single.php
  │   ├── archive.php
  │   ├── 404.php
  │   ├── header.php
  │   ├── footer.php
  │   ├── template-parts/
  │   └── assets/
  ├── static-reference/
  │   └── cópia dos HTML validados durante a migração
  ├── assets/
  ├── deploy-wordpress-github.md
  └── .github/workflows/deploy-wp-theme.yml.example

Servidor WordPress
  ├── wp-admin/                 # fora do Git do site
  ├── wp-content/uploads/       # fora do Git; não sobrescrever
  └── wp-content/themes/
      └── reinar-marketing/     # destino exclusivo do deploy
```

O repositório não deve conter `wp-config.php`, banco de dados, chaves, uploads inteiros do WordPress, cache, backups ou o núcleo do WordPress.

## Estratégia em duas fases

### Fase 1 — preparar e ativar o tema em staging

1. Criar um repositório GitHub privado para o código do site.
2. Adicionar o diretório `wordpress-theme/reinar-marketing/`.
3. Criar um staging, por exemplo `staging.reinarmarketing.com.br` ou uma instalação WordPress separada.
4. Fazer backup do banco, arquivos e tema atual.
5. Copiar o tema para `wp-content/themes/reinar-marketing/`.
6. Ativar o tema apenas no staging.
7. Validar cabeçalho, rodapé, menus, responsividade, imagens, formulários, Schema, canonical e `hreflang`.
8. Comparar rotas do site estático com as rotas WordPress antes de alterar produção.

### Fase 2 — migrar conteúdo sem perder indexação

Migrar primeiro:

1. Home;
2. Serviços e 12 páginas de solução;
3. Dúvidas;
4. Equipe;
5. Contato;
6. Portfólio;
7. Blog;
8. páginas legais;
9. versões EN, ES e DE.

Enquanto a migração não for validada, as páginas estáticas devem permanecer disponíveis em staging ou em um diretório de referência. Não remover arquivos `.html` de produção antes de validar cada substituição.

### Estratégia de URL

A opção de menor risco inicial é preservar as URLs canônicas atuais, inclusive as extensões `.html`, até que o tráfego e os redirects sejam testados. Se a equipe decidir migrar para slugs WordPress sem `.html`, cada URL antiga precisa de redirect 301 individual, teste de destino e atualização de canonical, sitemap, `hreflang` e links internos.

Não fazer uma troca global de URLs junto com a troca de tema, migração de conteúdo e alteração de idioma. São mudanças independentes e devem ser liberadas em etapas.

## Organização do tema `reinar-marketing`

### Arquivos principais

- `style.css`: metadados do tema e estilos globais.
- `functions.php`: enqueue de CSS/JS, menus, thumbnails, suporte a título, logo e HTML5.
- `front-page.php`: Home e narrativa principal.
- `page.php`: páginas institucionais.
- `single.php`: posts do Blog.
- `archive.php`: arquivo do Blog.
- `header.php` e `footer.php`: navegação, idioma, canais, endereço e Schema compartilhado.
- `template-parts/hero.php`: hero com imagem, benefício e CTA.
- `template-parts/service-card.php`: cards das soluções.
- `template-parts/team-card.php`: Haidi e Neemias com `<picture>`.
- `template-parts/schema-graph.php`: grafo institucional server-rendered.
- `template-parts/lead-form.php`: formulário com consentimento e estados de erro/sucesso.
- `assets/`: CSS, JS, imagens e variantes WebP do tema.

### O que fica fora do tema

- `wp-config.php`;
- credenciais do banco;
- chaves de API;
- dados de leads;
- uploads do WordPress;
- backups;
- cache;
- arquivos gerados pelo servidor;
- credenciais do GitHub e da conexão SSH.

## WordPress e conteúdo

O WordPress deve ser usado como CMS para:

- posts e categorias do Blog;
- mídia e imagens aprovadas;
- páginas institucionais editáveis;
- menus;
- usuários e permissões;
- rascunhos e publicação editorial.

O layout não deve depender do editor visual. Blocos nativos podem ser suportados, mas o CSS do tema deve controlar tipografia, espaçamento, foco, responsividade e identidade.

Para os quatro idiomas, escolher uma única solução multilíngue antes da migração. O tema deve ser compatível com traduções, mas não deve criar alternates manualmente em duplicidade. A fonte de verdade para `hreflang`, canonical e traduções precisa ser única.

## GTM, GA4 e formulários no WordPress

O tema deve carregar o módulo `reinar-data-layer.js` com consentimento e publicar:

- `site_context`;
- `form_start`;
- `form_error`;
- `generate_lead` apenas depois de resposta aceita;
- `thank_you_view`.

O WordPress não deve transformar o formulário em `mailto:`. Usar endpoint real, REST API própria, webhook ou integração CRM com:

- HTTPS;
- validação server-side;
- rate limit;
- `Idempotency-Key`;
- bloqueio de duplo envio;
- retorno de `lead_id` técnico;
- ausência de PII no GA4;
- consentimento e retenção documentados.

## Deploy pelo GitHub Actions

O workflow de exemplo em `.github/workflows/deploy-wp-theme.yml.example` faz deploy somente do diretório do tema. Ele não executa `git pull` no WordPress inteiro, não toca no banco e não apaga `wp-content/uploads`.

Secrets esperados no GitHub:

```text
WP_SSH_HOST
WP_SSH_PORT
WP_SSH_USER
WP_SSH_PRIVATE_KEY
WP_SSH_KNOWN_HOSTS
WP_THEME_PATH
```

`WP_THEME_PATH` deve ser o caminho absoluto para o tema, por exemplo:

```text
/var/www/reinar/public_html/wp-content/themes/reinar-marketing
```

A chave deve ser exclusiva para deploy, com usuário SSH limitado ao diretório necessário quando o provedor permitir. Não salvar chave no repositório nem em `.env` commitado.

## Pré-requisitos do servidor

Confirmar antes do primeiro deploy:

- versão do PHP compatível com o WordPress instalado;
- WordPress atualizado;
- HTTPS válido;
- SSH ou método de deploy equivalente;
- `rsync` disponível, ou método alternativo aprovado;
- permissões de escrita no diretório do tema;
- WP-CLI disponível ou processo manual de ativação;
- backup automático do banco e dos arquivos;
- ambiente staging separado de produção;
- cache e CDN identificados;
- acesso ao Search Console e GA4;
- mecanismo de rollback testado.

## Checklist antes de ativar em produção

### Código

- [ ] O tema ativa sem fatal error.
- [ ] `wp_debug` foi usado apenas em staging.
- [ ] Nenhuma senha, token ou PII está no Git.
- [ ] `git diff --check` está limpo.
- [ ] CSS e JavaScript carregam com caminhos corretos.
- [ ] Imagens WebP e fallback PNG existem.

### SEO e GEO

- [ ] Uma única fonte gera `title`, canonical e descrição.
- [ ] O grafo institucional é server-rendered.
- [ ] `Organization`, `WebSite`, `WebPage`, `BreadcrumbList` e `Service` usam IDs estáveis.
- [ ] `FAQPage` corresponde apenas a conteúdo visível.
- [ ] Sitemap e robots apontam para o domínio final.
- [ ] `hreflang` é recíproco nos quatro idiomas.
- [ ] Redirects 301 foram testados rota por rota.
- [ ] Schema passou por validação sintática.

### UX, acessibilidade e performance

- [ ] Teste em 1366, 390 e 320 pixels.
- [ ] Teclado e foco visível.
- [ ] Contraste e alvos de toque revisados.
- [ ] Sem overflow horizontal.
- [ ] LCP, INP e CLS medidos em staging.
- [ ] Hero não compete com retratos lazy.

### Leads

- [ ] Endpoint de homologação e produção separados.
- [ ] `generate_lead` aparece no GTM Preview.
- [ ] `generate_lead` aparece no GA4 DebugView.
- [ ] Nenhuma PII aparece no dataLayer ou GA4.
- [ ] 422, 429, 5xx e timeout geram `form_error`.
- [ ] A mesma `Idempotency-Key` não cria lead duplicado.
- [ ] O CRM recebe um lead único.

## Rollback

Antes de ativar o tema, salvar:

1. backup do banco;
2. cópia do tema anterior;
3. lista de plugins e versões;
4. versão do commit ativado;
5. exportação de redirects;
6. captura de rotas críticas.

Para rollback, reativar o tema anterior, limpar cache e confirmar Home, Contato, Blog, sitemap, robots e páginas de solução. Não apagar o tema anterior no mesmo deploy.

## Informações necessárias para executar o deploy real

Ainda faltam dados que não devem ser inventados:

- URL do repositório GitHub escolhido;
- branch de produção;
- domínio e caminho físico do WordPress;
- host, porta e usuário SSH;
- caminho absoluto do tema;
- existência de staging;
- método de backup;
- tema atualmente ativo;
- solução multilíngue escolhida;
- endpoint/CRM de leads;
- janela autorizada para ativação.

Sem esses dados, o trabalho correto é preparar o repositório e o workflow de exemplo, não tentar publicar em um servidor desconhecido.
