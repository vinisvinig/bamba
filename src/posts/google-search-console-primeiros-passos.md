---
title: "Google Search Console: os primeiros passos"
description: Como cadastrar e verificar teu site no Search Console, enviar o sitemap e usar a Inspeção de URL. A ferramenta grátis do Google, sem mistério.
date: 2026-12-18
category: SEO técnico, SEO
image: google-search-console-primeiros-passos.jpg
image_alt: Google Search Console, primeiros passos
---

Se teu site fosse um carro, o Search Console seria o painel. É ali que o Google te conta, de graça, se está conseguindo acessar tuas páginas, quais buscas fazem teu site aparecer e se encontrou algum problema. Muita gente tem site há anos e nunca abriu esse painel.

Neste post, o básico para sair do zero: cadastrar, verificar, enviar o sitemap e checar uma página.

## O que é o Search Console

O Google Search Console é uma ferramenta gratuita do Google para donos de site. Ele não mexe no teu site e não melhora teu ranking por si só. O que ele faz é mostrar como o Google enxerga teu site e avisar quando algo dá errado.

Coisas que ele responde:

- O Google está conseguindo rastrear e indexar minhas páginas?
- Para quais buscas meu site aparece, e quantas pessoas clicam?
- Existe algum problema técnico ou alguma penalidade?

## Passo 1: escolher o tipo de propriedade

No Search Console, cada site cadastrado é uma **propriedade**. Na hora de adicionar, ele pergunta qual tipo tu quer:

- **Domínio**: cobre o domínio inteiro, com todos os subdomínios (com e sem "www", por exemplo) e todos os protocolos (http e https). Tu digita só o domínio, como clinicaexemplo.com.br.
- **Prefixo do URL**: cobre só os endereços que começam exatamente com o que tu digitar, incluindo o protocolo. `https://www.clinicaexemplo.com.br` não inclui `https://clinicaexemplo.com.br`, por exemplo.

Para a maioria dos pequenos negócios, a propriedade de **Domínio** é a melhor escolha, porque mostra tudo junto. A única exigência é que ela só pode ser verificada pelo registro de DNS.

## Passo 2: verificar que o site é teu

Verificar é provar ao Google que tu tem controle sobre o site. Segundo a ajuda oficial, os métodos disponíveis incluem:

- **Registro de DNS**: adicionar um registro no lugar onde teu domínio está registrado ou gerenciado. É o único método para propriedade de Domínio.
- **Arquivo HTML**: enviar um arquivo para a raiz do site.
- **Tag HTML**: colar uma linha de código no cabeçalho da página inicial.
- **Google Analytics** ou **Google Tag Manager**: usar o código que já está instalado, se tu tiver permissão de edição nessas contas.

Se o DNS parece grego, não te preocupa: a pessoa ou empresa que registrou teu domínio consegue fazer isso em poucos minutos. Só não entrega tua senha do domínio para qualquer um; peça para a pessoa fazer o ajuste ou te orientar.

Detalhe útil da ajuda do Google: os dados começam a ser coletados assim que alguém adiciona a propriedade, mesmo antes da verificação, mas leva alguns dias para começarem a aparecer. Então não estranha se tudo estiver vazio no primeiro dia.

## Passo 3: enviar o sitemap

O sitemap é a lista das páginas que tu quer que o Google conheça. Se tu ainda não sabe se teu site tem um, o post [Sitemap e robots.txt sem complicação](/blog/sitemap-e-robots-txt/) explica como conferir.

No Search Console:

1. Abre o relatório **Sitemaps** no menu lateral.
2. Cola o endereço do sitemap (por exemplo, sitemap.xml ou o endereço que tua plataforma usa).
3. Envia e acompanha o status.

Lembra: o Google trata o sitemap como uma dica. Enviar não garante que todas as páginas serão indexadas, mas ajuda o Google a descobri-las.

## Passo 4: inspecionar uma página

A **Ferramenta de inspeção de URL** é a mais útil para o dia a dia. Tu cola o endereço de uma página do teu site e ela mostra o que o Google sabe sobre ela.

O que ela informa:

- se **o URL está no Google** ou **não está no Google**;
- qual página o Google escolheu como canônica, ou seja, a versão principal;
- quando foi o último rastreamento.

Atenção a um detalhe: essas informações vêm da última versão que o Google guardou, não da página como ela está agora. Para ver a versão atual, existe o botão **Testar o URL publicado**, que busca a página em tempo real. Esse teste mostra se o Google consegue acessar a página, mas não garante que ela será indexada.

### Solicitar indexação

Publicou uma página nova ou fez uma mudança importante? Na inspeção, tem o botão **Solicitar indexação**. O que a ajuda do Google diz sobre ele:

- não garante que a página vai entrar no índice;
- a indexação costuma levar cerca de um dia, mas pode demorar bem mais;
- existe um limite diário de solicitações;
- não dá para pedir se o teste ao vivo mostra que a página não pode ser indexada.

Ou seja: é um empurrãozinho, não um botão de "aparecer no Google agora". Clicar várias vezes não acelera nada.

Imagina uma psicóloga em Canoas que acabou de publicar a página "Terapia online para adolescentes". Ela inspeciona o endereço, vê que ainda não está no Google, roda o teste ao vivo, confirma que a página está acessível e solicita a indexação. Depois, é esperar.

## O que olhar na primeira semana

Depois de configurar, dá uma volta pelos relatórios sem pressa:

- **Desempenho**: as buscas que mostram teu site, com cliques e impressões. Como interpretar está em "Cliques, impressões, CTR e posição: como ler o Search Console".
- **Indexação de páginas**: quantas páginas estão indexadas e os motivos das que não estão. Esse relatório tem post próprio: "Página não aparece no Google? Motivos comuns e como resolver".
- **Ações manuais**: se o Google aplicou alguma penalidade. O normal é estar vazio.

Não tenta resolver tudo de uma vez. No começo, o objetivo é só ter o painel funcionando e entender o que cada parte mostra.

## Checklist

- Propriedade criada (de preferência do tipo Domínio)
- Verificação concluída
- Sitemap enviado
- Página inicial e páginas de serviço inspecionadas
- Relatório de ações manuais conferido
- Lembrete na agenda para voltar ao painel uma vez por mês

## Resumindo

O Search Console é o painel gratuito que mostra como o Google vê teu site. Configurar leva pouco tempo: escolher o tipo de propriedade, verificar, enviar o sitemap e aprender a inspecionar uma página. Ele não melhora o ranking sozinho, mas sem ele tu está dirigindo sem painel.

Se tu quer ajuda para configurar o Search Console ou entender o que ele está mostrando, a Bombalo dá uma olhada de graça na [análise grátis](/#analise) e te responde em até 24 horas.

## Fontes

- [Ajuda do Search Console: adicionar uma propriedade](https://support.google.com/webmasters/answer/34592?hl=en)
- [Ajuda do Search Console: verificar a propriedade do site](https://support.google.com/webmasters/answer/9008080?hl=en)
- [Ajuda do Search Console: Ferramenta de inspeção de URL](https://support.google.com/webmasters/answer/9012289?hl=pt-BR)
- [Google Search Central: criar e enviar um sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
