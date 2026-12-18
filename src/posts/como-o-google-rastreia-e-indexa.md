---
title: Como o Google encontra, lê e guarda teu site
description: Rastreamento, indexação e ranqueamento sem jargão: entenda o caminho que tua página faz até aparecer no Google e onde ela pode travar.
date: 2026-12-14
category: SEO técnico, SEO
image: como-o-google-rastreia-e-indexa.jpg
image_alt: Como o Google encontra, lê e guarda um site
---

Tu publicou o site novo, mandou o link para a família toda e, uma semana depois, buscou teu nome no Google. Nada. A primeira reação é achar que o site "está com problema". Quase sempre não está: ele só ainda não completou o caminho que toda página faz até aparecer na busca.

Entender esse caminho tira a ansiedade e te mostra onde vale a pena mexer.

## As três etapas, em português claro

O Google explica, na documentação oficial sobre como a busca funciona, que tudo acontece em três etapas. Nem toda página passa pelas três.

1. **Rastreamento**: o Google descobre que tua página existe e baixa o conteúdo dela.
2. **Indexação**: ele lê esse conteúdo, tenta entender do que se trata e guarda numa espécie de catálogo gigante, o índice.
3. **Veiculação dos resultados**: quando alguém faz uma busca, ele procura no índice as páginas que melhor respondem e monta a lista.

Pensa numa biblioteca. Primeiro alguém precisa saber que o livro existe e buscá-lo (rastreamento). Depois o livro é lido, classificado e colocado na prateleira certa (indexação). Só então ele pode ser indicado para quem pergunta sobre aquele assunto (resultados).

## Etapa 1: rastreamento

O programa que faz esse trabalho se chama Googlebot. Ele visita páginas, segue links e decide quais sites visitar, com que frequência e quantas páginas buscar em cada um.

Mas como ele descobre uma página nova? Principalmente de dois jeitos:

- **Links**: se uma página que o Google já conhece aponta para a tua, ele pode seguir esse link. Por isso uma página sem nenhum link apontando para ela tem dificuldade de ser achada.
- **Sitemap**: um arquivo com a lista das páginas do teu site, que tu pode enviar ao Google. Explicamos como montar no post "Sitemap e robots.txt sem complicação".

Um detalhe importante: o Google diz que não rastreia todas as páginas que descobre. Às vezes o site está fora do ar, às vezes uma regra bloqueia o acesso, às vezes ele simplesmente decide não buscar agora.

Durante o rastreamento, o Google também "monta" a página como um navegador faria, inclusive rodando o JavaScript. Isso importa porque muito site moderno só mostra o texto depois que o JavaScript carrega. Se essa montagem falha, o Google pode enxergar uma página quase vazia.

## Etapa 2: indexação

Com a página em mãos, o Google analisa o texto, os títulos, as imagens, os vídeos e algumas marcações no código. Ele tenta responder: do que essa página fala?

Aqui entra um conceito que confunde muita gente: a **página canônica**. Quando o Google acha várias páginas parecidas ou iguais (por exemplo, a mesma página com e sem "www"), ele agrupa tudo e escolhe uma como a principal. É essa que pode aparecer nos resultados. O assunto é tão comum que tem post próprio: "Conteúdo duplicado e a tag canonical".

E o ponto mais importante desta etapa: o Google diz com todas as letras que a indexação não é garantida. Nem toda página que ele processa entra no índice. Uma página muito rasa, repetida ou sem utilidade clara pode ficar de fora.

Imagina um escritório de direito de família no centro de Porto Alegre que criou dez páginas quase idênticas, trocando só uma palavra no título. O Google pode guardar uma ou duas e ignorar o resto. Não é castigo: ele só não vê motivo para guardar cópias.

## Etapa 3: resultados

Quando alguém busca, o Google escolhe no índice o que considera mais relevante e de melhor qualidade para aquela pessoa. Segundo a documentação, isso depende de centenas de fatores, e alguns deles são a localização, o idioma e o aparelho de quem pesquisa.

É por isso que "psicólogo" buscado em Gravataí mostra resultados diferentes de "psicólogo" buscado em Pelotas. E é por isso que não existe uma "posição fixa" do teu site: ela muda conforme quem busca e de onde.

## O que não funciona

Já que estamos falando de como o Google trabalha, vale desmontar duas ideias comuns:

- **"Dá para pagar para o Google indexar mais rápido."** Não dá. A própria documentação afirma que o Google não aceita pagamento para rastrear um site com mais frequência nem para posicioná-lo melhor.
- **"Se está no índice, vai aparecer."** Estar indexado é condição para aparecer, não garantia. A posição depende da busca e da concorrência.

## Onde tua página pode travar

Na prática, quando uma página não aparece, o problema costuma estar em um destes pontos:

- **Ninguém aponta para ela**: página nova sem link no menu, no rodapé ou em outras páginas do site.
- **Bloqueio sem querer**: uma configuração que impede o Google de acessar ou de guardar a página, muito comum em site que foi publicado com a opção "não indexar" do período de testes.
- **Conteúdo que depende de algo que falhou**: texto que só aparece depois de um script pesado.
- **Página parecida demais com outra**: o Google escolhe uma e deixa a outra de lado.
- **Pouco tempo**: site novo ainda não foi descoberto ou visitado.

Para investigar caso a caso, a ferramenta certa é o Search Console. Os primeiros passos estão em "Google Search Console: os primeiros passos", e os motivos mais comuns de página fora do índice estão em "Página não aparece no Google? Motivos comuns e como resolver".

## Como ajudar o Google a te achar

Tu não controla o Googlebot, mas pode facilitar a vida dele:

1. Garante que toda página importante tenha pelo menos um link vindo de outra página do teu site.
2. Usa links de verdade, clicáveis, e não botões que só funcionam com script.
3. Cadastra o site no Search Console e envia o sitemap.
4. Confere se o texto principal aparece na página mesmo com a internet lenta.
5. Escreve cada página com um assunto claro, sem duplicar o vizinho.

## Resumindo

O Google primeiro descobre tua página, depois decide se vale guardar e só então escolhe quando mostrar. Cada etapa pode travar por um motivo diferente, e nenhuma se resolve com dinheiro. Site bem ligado por dentro, acessível e com páginas claras passa pelas três com muito mais facilidade.

Se tu desconfia que o Google não está enxergando teu site direito, a Bombalo olha isso de graça na [análise grátis](/#analise) e te dá um retorno em até 24 horas.

## Fontes

- [Google Search Central: como a Pesquisa Google funciona](https://developers.google.com/search/docs/fundamentals/how-search-works)
- [Google Search Central: links rastreáveis](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)
