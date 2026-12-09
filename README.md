# Bombalo

Site da Bombalo, agência de criação de sites, redesign de produto e consultoria UX.

**Por que Bombalo.** Vem de "bombar": quando um site bomba, o telefone toca, o WhatsApp não para e o negócio cresce. A Bombalo faz site pra isso, sob medida, rápido no celular e pensado pra virar conversa com cliente. O nome é curto, fácil de falar e de lembrar, e soa brasileiro sem ser gíria passageira.

**Logo.** "bombalo" em Clash Display com o primeiro "o" virando uma bola laranja (#FF5B2E) com três faíscas e uma seta pra cima dentro: o site que bomba e o negócio que cresce. A bola sozinha é o ícone (favicon e foto de perfil).

Tema claro (branco e laranja) por padrão e escuro automático quando o celular ou computador da pessoa está no modo escuro. Botões com contraste acessível (laranja #D63F14 com texto branco no claro, botão claro no escuro).


**Conceito:** "Complicado entra. Fácil sai." O topo já diz o que a agência entrega (sites que fazem o cliente chamar no WhatsApp), com botão de orçamento e trabalhos à mostra. Um fio embaraçado com os problemas do cliente se desembaraça sozinho ao abrir a página.

Seções: serviços com antes e depois e botão "Quero esse", promessas, 14 trabalhos do portfólio, experiência em produto (SESI RS, saúde, captação), como funciona, dúvidas frequentes e briefing que abre o WhatsApp. Botão de WhatsApp fixo.

Nasceu como Makeasy, juntando as duas versões antigas feitas no Manus, passou por Bamba Design e virou Bombalo em dezembro de 2026. Foi refeito do zero, sem template. A versão Makeasy está em `src/index.src-v2-makeasy.html`.

**Endereço:** https://bombalo.com.br/ (GitHub Pages com domínio próprio, arquivo `CNAME`). O endereço antigo vinisvinig.github.io/bamba/ redireciona pra cá.

## Editar

O site é um arquivo só (`index.html`, com fontes e imagens embutidas). Para mudar textos, edite `src/index.src.html` e rode `python3 src/build.py`. As imagens ficam em `src/assets/`.
