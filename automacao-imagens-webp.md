# Automação de imagens PNG para WebP

## Objetivo

Converter qualquer PNG novo do repositório em variantes WebP de 480, 720 e 900 pixels, sem alterar o arquivo original e sem gerar trabalho manual a cada foto adicionada.

## Requisito

O script usa `ffmpeg` com o encoder `libwebp`, já disponível no ambiente atual. Para verificar:

```bash
ffmpeg -hide_banner -encoders | grep webp
```

## Uso

```bash
python3 tools/convert_png_to_webp.py \
  --input-dir assets \
  --output-dir assets \
  --sizes 480 720 900 \
  --quality 78
```

O comando percorre `assets` recursivamente, preserva a estrutura de pastas e grava os arquivos ao lado dos originais, com o padrão `nome-480.webp`, `nome-720.webp` e `nome-900.webp`.

## Comportamento

- Não modifica nem remove os PNGs.
- Não faz upscaling por padrão: uma imagem menor que o tamanho pedido não é ampliada.
- É idempotente: arquivos existentes são preservados, salvo `--overwrite`.
- Aceita `--glob` para limitar o escopo, por exemplo `--glob "team/*.png"`.
- Retorna código de erro se `ffmpeg` não estiver disponível ou se uma conversão falhar.

## Uso no HTML

```html
<picture>
  <source
    type="image/webp"
    srcset="/assets/team/pessoa-480.webp 480w, /assets/team/pessoa-720.webp 720w, /assets/team/pessoa-900.webp 900w"
    sizes="(max-width: 680px) calc(100vw - 32px), 420px"
  >
  <img
    src="/assets/team/pessoa.png"
    alt="Descrição específica da pessoa e do cargo"
    width="900"
    height="777"
    loading="lazy"
    decoding="async"
  >
</picture>
```

## Quando rodar

Depois de adicionar ou substituir imagens da equipe, do blog, do portfólio ou de cases. Rodar antes de medir PageSpeed, para que a medição reflita o estado real do site.

## Verificação

```bash
file assets/team/*.webp
du -h assets/team/*.webp
```

Comparar o peso com o PNG original e confirmar no navegador que a variante correta é escolhida em 360, 390, 768 e 1366 pixels de largura.
