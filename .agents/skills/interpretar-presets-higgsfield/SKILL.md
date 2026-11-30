---
name: interpretar-presets-higgsfield
description: >-
  Conduza o Prompt Mãe para Shopee Vídeo e interprete presets do Higgsfield. Use
  para escolher produto, cruzar apresentação, cenas e efeitos, adaptar receitas
  a Sunburst e Seedance Omni Reference ou executar a produção autorizada.
---

# Interpretar presets do Higgsfield

No Codex, use os documentos da raiz do projeto. No ChatGPT Work, procure os mesmos documentos na cópia em `references/prompt-mae/`. O mesmo agente conduz as duas skills no Work. Passe o registro da análise à produção e mantenha um só briefing. Para cada etapa, confirme as [ferramentas disponíveis e a saída esperada](references/producao.md#ferramentas-por-etapa). Quando o fluxo autorizado exigir uma chamada, execute-a e registre o retorno.

**Prefira interatividade no chat.** Quando a etapa tiver opções ou informações úteis, use o componente nativo do Work ou do conector que a sessão expuser. Use escolha única para decisões exclusivas e multisseleção para escolhas combináveis. Mostre a informação necessária junto das opções e preserve o widget que o conector já devolveu. Se o controle adequado estiver indisponível, apresente os mesmos rótulos e informações em texto e aceite números, nomes ou voz. Consulte `docs/escolhas-no-chat.md`.

1. **Confirmar anúncio e acompanhamento.** Quando for preciso buscar um anúncio, use o conector Shopee. Confirme produto, variante e fontes antes de usar suas mídias. Registre a [preferência de revisão](references/acompanhamento.md) logo depois. Use **Analisar vídeo de produto** ou as instruções em `references/prompt-mae/analise-video.md` no pacote Work. Confirme a evidência do gesto e a disponibilidade da mídia separadamente.
2. **Oferecer opções sustentadas.** Leia `docs/escolhas-no-chat.md` e consulte a matriz `docs/cruzamentos-de-presets.md` para as opções em jogo. Antes de oferecer rotas de geração, verifique o [catálogo e o ilimitado](references/producao.md#resolver-a-rota). Aplique uma escolha de apresentação e permita escolher várias cenas ou efeitos compatíveis.
3. **Resolver preset e destino.** Consulte o token ou a ficha exata do Higgsfield. Leia somente as dependências pertinentes. Use [adaptação por modelo](references/adaptacao.md) para comparar os campos e traduzir a intenção visual. Para UGC, leia [perfil, planejamento e ordem oficial](references/ugc.md). Execute a receita nativa quando selecionada explicitamente ou exigida pela rota ativa. Use prompts próprios na rota adaptada.
4. **Decidir e aprovar o plano.** Escolha [a mídia que resolve cada plano](references/adaptacao.md#decidir-a-preparação) e a [direção de voz](references/producao.md#decidir-a-voz). Registre o efeito, a evidência, a ação, a câmera, os intervalos, os papéis das referências e o teste de revisão. Combine efeitos compatíveis e distribua os concorrentes. Se o briefing delegar uma escolha, aplique a opção que preserve melhor o SKU e a intenção. Mostre apenas os textos selecionados. Em pedidos de análise, entregue o plano e as pendências.
5. **Produzir quando autorizado.** Siga o [fluxo de chamadas](references/producao.md) para validar mídia, cotar a zero, gerar, acompanhar, inspecionar, montar e entregar. Use `docs/refinamento-storyboard.md` para montar o prompt de refinamento com Sunburst. Se houver prancha, use a versão refinada e inspecionada. Fotos reais e quadros avulsos que cumpram seu papel podem seguir direto ao Omni. Reaproveite decisões, mídias e IDs confirmados. Pause só por revisão escolhida, insumo indispensável, incompatibilidade que mude a direção ou exigência da ferramenta.
