# Como publicar um post no blog da Bombalo

Cada post é **um arquivo `.md`** nesta pasta (`src/posts/`) + **uma imagem** em `src/posts/img/`.
Depois é só rodar `python3 src/build.py` na raiz do repositório e publicar (commit + push).
O build gera a página do post, a lista em /blog/, os 3 mais recentes na home, o feed e o sitemap.

## O que mandar pra cada post

1. **Título** (até uns 65 caracteres, é o que aparece no Google)
2. **Resumo** (1 ou 2 frases, até uns 155 caracteres; aparece no card e no Google)
3. **Categorias**: de 1 a 3, separadas por vírgula. Use as que já existem: SEO, GEO, Performance, SEO local, SEO técnico, Conteúdo, Links (dá pra criar nova se fizer sentido). A primeira é a principal. GEO é separado de SEO. "SEO local" e "SEO técnico" já contam como SEO no filtro, então não precisa repetir "SEO" junto.
4. **Imagem de capa** (de preferência 1200x630, JPG/PNG/WebP; o build recorta e reduz sozinho). Se não tiver, dá pra gerar uma capa no estilo da marca com `src/capa.py`.
5. **Texto do post** em Markdown
6. **Data de publicação** e, se for atualização, a **data de atualização**

## Modelo do arquivo (ex.: `src/posts/meu-post.md`)

```
---
title: Título do post
description: Resumo curto que aparece no card e no Google.
date: 2026-12-15
updated:
category: SEO, Conteúdo
image: meu-post.jpg
image_alt: Descrição da imagem pra quem não enxerga
---

Primeiro parágrafo do post.

## Subtítulo

Texto com **negrito**, *itálico* e [link](https://exemplo.com).

- item de lista
- outro item

1. passo um
2. passo dois

> Uma frase em destaque.
```

## Regras

- O nome do arquivo vira o endereço: `meu-post.md` → `bombalo.com.br/blog/meu-post/`. Use letras minúsculas, sem acento, com hífen. **Não mude depois de publicado** (quebra o link no Google).
- No texto, use `##` e `###` pra subtítulos (o `#` único é o título, que já vem do cabeçalho).
- Pra atualizar um post: edite o texto e preencha `updated:` com a data do dia. Aparece "Atualizado em" na página e no card.
- Rascunho: coloque `draft: true` no cabeçalho e ele não é publicado.
- Nunca usar travessão "—" (o build trava se encontrar).
- Ordem: o mais recente aparece primeiro. Post atualizado (`updated`) sobe pro topo.
