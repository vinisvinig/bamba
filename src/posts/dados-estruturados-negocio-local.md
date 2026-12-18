---
title: Dados estruturados para negócio local: o que são e quando usar
description: O que é a marcação LocalBusiness, o que ela pode e não pode fazer pelo teu site e como testar sem depender de promessa de estrelinha no Google.
date: 2026-12-18
category: SEO técnico, SEO local
image: dados-estruturados-negocio-local.jpg
image_alt: Dados estruturados para negócio local
---

Alguém te disse que "falta schema" no teu site e que, com ele, apareceriam estrelinhas, horário e telefone direto no Google. Parte disso é verdade, parte é exagero. Dados estruturados são úteis, mas não são botão mágico, e tem uso errado que pode até te prejudicar.

Vamos separar uma coisa da outra.

## O que são dados estruturados

Teu site é escrito para pessoas lerem. Quando a página diz "Atendemos de segunda a sexta, das 8h às 18h, na Rua Exemplo, 123, em Gravataí", uma pessoa entende na hora. Uma máquina precisa interpretar.

Dados estruturados são um pedaço de código, invisível para o visitante, que repete essas informações num formato padronizado. É como preencher um formulário para o Google: "nome do negócio: X", "endereço: Y", "telefone: Z", "horário: tal".

O vocabulário mais usado para isso se chama **Schema.org**, um padrão compartilhado entre buscadores. E o formato mais comum hoje, usado nos exemplos do Google, é o **JSON-LD**, um bloco de código colocado na página.

## O que é a marcação LocalBusiness

Para negócio local, o tipo principal é o **LocalBusiness**. Segundo a documentação do Google, ele permite informar dados como horário de funcionamento e diferentes departamentos de um negócio.

As propriedades obrigatórias são só duas:

- **name**: o nome do negócio;
- **address**: o endereço físico, com o máximo de campos possível.

Entre as recomendadas estão:

- **telephone**: o telefone principal de contato;
- **url**: o endereço da página daquele local;
- **openingHoursSpecification**: os horários;
- **geo**: as coordenadas geográficas;
- **priceRange**: a faixa de preço relativa, com limite de 100 caracteres.

### Usa o tipo mais específico

O Google orienta usar o subtipo de LocalBusiness mais específico possível. No Schema.org existem tipos como **Dentist** (dentista), **Physician** (médico), **MedicalClinic** (clínica médica), **Physiotherapy** (fisioterapia), **Psychiatric** (psiquiatria), **DietNutrition** (nutrição) e, para escritórios de advocacia, **LegalService** e **Attorney**.

Imagina um consultório odontológico em Canoas. Em vez de marcar como LocalBusiness genérico, ele usa Dentist. É mais preciso, e precisão é o objetivo.

Se a tua área não tem um tipo específico, como psicologia em consultório (que é diferente de psiquiatria), o caminho é usar um tipo mais amplo que descreva bem o negócio. Não força um tipo que não corresponde.

## O que dados estruturados podem fazer

- **Ajudar o Google a entender teus dados** sem margem para erro de interpretação.
- **Tornar a página elegível** a recursos visuais na busca, os chamados **resultados avançados** (rich results), quando o tipo de marcação tem um recurso associado.
- **Reforçar a consistência** das informações do negócio entre site, perfil e outros lugares.

## O que eles não fazem

Aqui mora o exagero. As diretrizes gerais do Google dizem que ele não garante que teus dados estruturados vão aparecer nos resultados, mesmo que a marcação passe no teste. E a documentação do LocalBusiness repete: não há garantia de que recursos que usam dados estruturados apareçam.

Também vale lembrar:

- dados estruturados não substituem o [Perfil da Empresa no Google](/blog/perfil-da-empresa-no-google/), que continua sendo a principal fonte de informação na busca local;
- eles não fazem um conteúdo fraco ranquear;
- para as buscas com IA do Google, a documentação oficial diz que não é preciso nenhum markup ou schema especial para aparecer. Esse assunto tem post próprio: "Dados estruturados e GEO: ajudam ou não?".

## As estrelinhas e a armadilha das avaliações

A promessa mais comum é: "com schema, tuas estrelas do Google aparecem no resultado do site". Cuidado. Na documentação do LocalBusiness, as propriedades de avaliação (review e aggregateRating) aparecem como recomendadas apenas para sites que avaliam outros negócios locais, como um guia de restaurantes. Marcar tua própria nota no teu próprio site não é o uso previsto.

E as diretrizes são duras com marcação enganosa. Elas proíbem marcar conteúdo irrelevante ou enganoso, citando avaliações falsas, e proíbem marcar conteúdo que o visitante não vê na página. Marcação com spam pode gerar ação manual, que tira a elegibilidade para resultados avançados.

Regra simples: **tudo que está nos dados estruturados precisa estar visível na página e ser verdade.**

## Quando vale a pena usar

Para a maioria dos pequenos negócios locais, vale, porque é simples e o risco é baixo quando feito direito. Faz mais sentido:

- quando o site tem uma página de contato ou de unidade com endereço, telefone e horário visíveis;
- quando o negócio tem mais de uma unidade, cada uma com sua página;
- quando o site é sob medida e a marcação pode ser gerada automaticamente.

Muitas plataformas e extensões de SEO já geram essa marcação. Antes de adicionar outra, confere se já não existe uma, para não ficar com duas versões diferentes.

## Como implementar e testar

1. **Confere os dados reais**: nome, endereço, telefone e horário iguais aos do site e do Perfil da Empresa.
2. **Escolhe o tipo mais específico** do Schema.org para teu negócio.
3. **Gera o código em JSON-LD**, por extensão da plataforma ou pela pessoa que mantém o site.
4. **Testa no Teste de pesquisa aprimorada** do Google, que valida o código e mostra erros críticos.
5. **Usa a Inspeção de URL do Search Console** para confirmar que o Google consegue acessar a página.
6. **Atualiza sempre que algo mudar**, como horário ou telefone. Dado estruturado desatualizado é pior que nenhum.

## Resumindo

Dados estruturados são um formulário invisível que ajuda o Google a ler teus dados sem erro. Para negócio local, a marcação LocalBusiness, com o tipo mais específico, é simples e útil. Mas não garante estrelinha nem posição, e marcar avaliação própria ou conteúdo invisível é pedir problema.

Quer saber se teu site já tem dados estruturados e se eles estão corretos? A Bombalo confere de graça na [análise grátis](/#analise) e te responde em até 24 horas.

## Fontes

- [Google Search Central: dados estruturados de LocalBusiness](https://developers.google.com/search/docs/appearance/structured-data/local-business)
- [Google Search Central: diretrizes gerais de dados estruturados](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
- [Schema.org: MedicalBusiness](https://schema.org/MedicalBusiness)
- [Google Search Central: recursos de IA e teu site](https://developers.google.com/search/docs/appearance/ai-features)
