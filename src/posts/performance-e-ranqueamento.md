---
title: Site lento perde cliente e posição no Google
description: O Google mede a velocidade e a estabilidade do teu site com as Core Web Vitals. Veja o que cada métrica significa, quanto ela pesa no ranqueamento e como deixar o site rápido.
date: 2026-12-12
category: Performance, SEO técnico
image: performance.jpg
image_alt: Velocímetro representando a performance de um site
---

Tu clica num link, a tela fica branca, o texto aparece, some, a página pula na hora que tu ia tocar no botão. Quantos segundos tu espera antes de voltar e clicar no próximo resultado? Pois é, teu cliente também não espera.

Performance é o nome que se dá pra isso: o quão rápido e estável o teu site carrega e responde. E ela afeta duas coisas ao mesmo tempo: o ranqueamento no Google e a chance de a pessoa virar cliente.

## Como o Google mede a performance

O Google usa um conjunto de métricas chamado [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals). São três, medidas com dados de visitantes reais, no Chrome:

- **LCP (Largest Contentful Paint):** quanto tempo leva pra aparecer o maior elemento da tela, geralmente a foto principal ou o título. O bom é **até 2,5 segundos**.
- **INP (Interaction to Next Paint):** quanto tempo o site demora pra reagir quando tu toca num botão ou abre um menu. O bom é **até 200 milissegundos**. Essa métrica substituiu a antiga FID em março de 2024.
- **CLS (Cumulative Layout Shift):** o quanto a página "pula" enquanto carrega. Sabe quando tu vai clicar num link e ele desce porque apareceu uma imagem em cima? É isso. O bom é **até 0,1**.

Pra passar, pelo menos 75% das visitas precisam ficar dentro dessas faixas.

## Quanto isso pesa no ranqueamento

Aqui vale ser honesto, porque tem muito exagero por aí. O Google diz que as Core Web Vitals fazem parte da [experiência na página](https://developers.google.com/search/docs/appearance/page-experience), que é um dos sinais usados pra ranquear. Mas ele também deixa claro que o conteúdo mais relevante continua ganhando, mesmo que a página não seja perfeita.

Na prática: um site rápido com conteúdo fraco não vai pro topo só por ser rápido. Mas entre dois sites com conteúdo parecido, o mais rápido e estável leva vantagem. E num mercado local, onde os concorrentes têm sites parecidos, esse desempate faz diferença.

## O efeito que pesa mais: o cliente que desiste

Mesmo que o Google não ligasse pra velocidade, ela já valeria a pena. Um estudo do próprio Google, de 2016, apontou que **53% das visitas no celular são abandonadas quando a página demora mais de 3 segundos** pra carregar. O número exato muda de estudo pra estudo, mas a direção é sempre a mesma: cada segundo a mais é gente indo embora antes de ver o que tu oferece.

E tem um efeito em cadeia. Quem entra e sai rápido manda pro Google um sinal de que a página não resolveu. Quem fica, lê e chama no WhatsApp é exatamente o que tu quer.

## O que deixa um site lento

- **Imagens pesadas:** foto direto do celular, com 5 MB, sendo mostrada num quadradinho. É o problema mais comum.
- **Excesso de plugins e scripts:** cada plugin de WordPress, chat, pop-up e rastreador adiciona código que o celular precisa baixar e rodar.
- **Hospedagem fraca:** servidor lento demora pra começar a mandar a página.
- **Templates genéricos:** temas prontos carregam código pra mil funções que o teu site nem usa.
- **Fontes e vídeos sem cuidado:** várias fontes diferentes e vídeo carregando logo de cara.

## Como ter um site rápido

1. **Comprima e redimensione as imagens.** Use formatos modernos como WebP e o tamanho certo pra cada tela.
2. **Carregue só o necessário.** O que não aparece na primeira tela pode carregar depois (o tal do *lazy loading*).
3. **Reserve espaço pras imagens.** Definir largura e altura evita que a página pule.
4. **Corte o que não ajuda a vender.** Cada pop-up e plugin precisa justificar o peso que tem.
5. **Meça.** Cola o endereço do teu site no [PageSpeed Insights](https://pagespeed.web.dev/) e veja as notas. No Search Console, o relatório de Core Web Vitals mostra os dados reais dos teus visitantes.

## Por que a gente faz site do zero

Esse é o motivo de a Bombalo não usar template nem WordPress. Um site feito do zero carrega só o código que ele precisa. Sem plugin pra atualizar, sem tema pesado, sem surpresa. Ele já nasce rápido, em vez de precisar ser "consertado" depois.

Se tu quer saber como está o teu, roda o teste no PageSpeed. Se a nota no celular estiver no vermelho, tem cliente desistindo antes de te conhecer.
