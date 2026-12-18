---
title: Sitemap e robots.txt sem complicação
description: Pra que serve o sitemap, pra que serve o robots.txt e o erro clássico que bloqueia o site inteiro no Google. Explicado sem jargão, com checklist.
date: 2026-12-18
category: SEO técnico
image: sitemap-e-robots-txt.jpg
image_alt: Sitemap e robots.txt sem complicação
---

Duas linhas num arquivo de texto. É tudo que basta para um site inteiro sumir do Google. Parece exagero, mas acontece: o site é desenvolvido com um bloqueio para o Google não ver a versão de testes, vai ao ar e ninguém lembra de tirar.

Sitemap e robots.txt são dois arquivos simples que conversam com os robôs dos buscadores. Um ajuda, o outro pode atrapalhar muito se mal usado. Vamos entender cada um.

## Sitemap: a lista das tuas páginas

Sitemap, ou mapa do site, é um arquivo que lista as páginas do teu site que tu quer que o Google conheça. Normalmente fica num endereço como teusite.com.br/sitemap.xml.

Pensa num cardápio entregue ao garçom novo: em vez de ele descobrir os pratos andando pela cozinha, recebe a lista pronta.

### Para que serve

O Google descobre páginas principalmente seguindo links. O sitemap é um caminho adicional, útil para:

- site novo, com poucos links de fora;
- páginas que estão meio escondidas na navegação;
- site com muitas páginas ou que muda com frequência.

### O que o Google diz sobre sitemap

Na documentação oficial:

- **Formatos**: o Google aceita XML, RSS/Atom e até texto simples, sem preferência entre eles.
- **Limites**: cada sitemap pode ter até 50 MB (sem compressão) ou 50 mil URLs. Passou disso, divide em mais arquivos.
- **Endereços completos**: as URLs devem ser absolutas, com https e domínio, e não pela metade.
- **Só a versão principal**: se a mesma página existe em vários endereços, lista só o endereço preferido.
- **Não é garantia**: o Google diz que enviar um sitemap é apenas uma dica. Ele pode não usar.

E uma boa notícia: a documentação lembra que provavelmente teu sistema de gerenciamento de conteúdo já gera um sitemap. Wix e outras plataformas costumam criar automaticamente, e um site feito sob medida pode gerar o dele a cada atualização. Antes de fazer um à mão, confere se já não existe.

### Como enviar

Dois caminhos oficiais:

1. **Pelo Search Console**, no relatório de Sitemaps, colando o endereço do arquivo.
2. **Pelo robots.txt**, com uma linha indicando onde está o sitemap.

O passo a passo do Search Console está em [Google Search Console: os primeiros passos](/blog/google-search-console-primeiros-passos/).

## Robots.txt: as regras de acesso

O robots.txt é um arquivo de texto que diz aos robôs dos buscadores quais partes do site eles podem ou não rastrear. Ele fica sempre na raiz do site, em teusite.com.br/robots.txt, precisa ter exatamente esse nome, e cada site tem um só.

As regras básicas são poucas:

- **User-agent**: para qual robô a regra vale (o asterisco significa "todos");
- **Disallow**: o que o robô não deve rastrear;
- **Allow**: uma exceção dentro de algo bloqueado;
- **Sitemap**: onde fica o mapa do site.

### Para que serve de verdade

Aqui está o mal-entendido mais comum. O Google explica que o robots.txt serve principalmente para controlar o tráfego de robôs no teu site, por exemplo para não sobrecarregar o servidor. **Ele não serve para tirar uma página do Google.**

Segundo a documentação:

- uma página bloqueada no robots.txt ainda pode aparecer nos resultados, só que sem descrição;
- ela pode ser indexada se outros sites tiverem links para ela;
- nem todos os buscadores respeitam as regras.

Se tu quer que uma página não apareça no Google, o caminho é a marcação **noindex** na página ou proteção com senha. E atenção: para o Google ver o noindex, ele precisa conseguir acessar a página. Bloquear no robots.txt e colocar noindex ao mesmo tempo é contraditório.

Imagina um escritório de advocacia em Porto Alegre com uma área restrita para clientes enviarem documentos. Bloquear no robots.txt não protege nada: o endereço continua público. Área com dado de cliente precisa de senha, ponto.

## O erro que derruba o site inteiro

Estas duas linhas bloqueiam todos os robôs de rastrear o site todo:

```
User-agent: *
Disallow: /
```

A barra sozinha depois do Disallow significa "tudo". É comum durante o desenvolvimento, para o Google não ver o site pela metade. O problema é publicar e esquecer.

Outros erros frequentes:

- bloquear pastas de arquivos que o site precisa para ser exibido, como estilos e scripts, o que pode impedir o Google de ver a página como as pessoas veem;
- deixar ligada a opção "pedir aos mecanismos de busca para não indexar" que algumas plataformas oferecem, que tem efeito parecido: afasta o Google do site;
- usar robots.txt para "esconder" páginas, achando que é proteção.

## Checklist rápido

### Sitemap

- Abre teusite.com.br/sitemap.xml (ou o endereço que tua plataforma usa) e confere se existe
- Confere se as páginas importantes estão lá e se não tem página de teste ou rascunho
- As URLs usam https e o domínio certo
- Enviado no Search Console

### Robots.txt

- Abre teusite.com.br/robots.txt numa janela anônima
- Não existe "Disallow: /" bloqueando tudo
- Não está bloqueando pastas de estilos e scripts
- Tem a linha com o endereço do sitemap
- A plataforma não está com a opção de "não indexar" ligada
- Testado no relatório de robots.txt do Search Console

Uma observação: em plataformas hospedadas, nem sempre dá para editar o robots.txt direto. O próprio Google lembra que, nesses casos, a plataforma costuma oferecer uma tela de configurações de busca no lugar.

## Resumindo

O sitemap é a lista que ajuda o Google a achar tuas páginas; o robots.txt é o conjunto de regras sobre o que os robôs podem rastrear. Sitemap é uma dica, não uma garantia. Robots.txt não tira página do Google, e uma linha errada pode bloquear o site inteiro. Conferir os dois leva cinco minutos.

Se tu quer uma conferida técnica no teu site, sitemap e robots.txt incluídos, a Bombalo faz de graça na [análise grátis](/#analise) e te responde em até 24 horas.

## Fontes

- [Google Search Central: criar e enviar um sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- [Google Search Central: introdução ao robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)
- [Google: como criar um arquivo robots.txt](https://developers.google.com/crawling/docs/robots-txt/create-robots-txt)
