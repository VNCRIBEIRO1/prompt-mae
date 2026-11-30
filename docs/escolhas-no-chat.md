# Escolhas no chat

O usuário escolhe o anúncio e a direção criativa. O agente analisa as referências, seleciona combinações da [matriz de presets](cruzamentos-de-presets.md) e escreve o prompt por cena para o Higgsfield. Use o [catálogo de opções](opcoes-do-chat.json) para IDs, elegibilidade e cruzamentos. Registre as escolhas na [ficha de briefing](../modelos/briefing-e-roteiro.md).

## Componentes do chat

Use primeiro o componente interativo compatível com a etapa. Reaproveite cards de produtos, seletores e prévias que o conector já entregar. Para uma decisão ainda em aberto, use o seletor nativo exposto pela sessão e apresente o contexto em uma frase curta. Coloque os dados verificados no card quando ele aceitar detalhes. Se o controle oferecer só rótulos, deixe preço, variação, evidência ou impacto da escolha na mensagem junto dele.

| Etapa | Controle preferido |
| --- | --- |
| Anúncio e variação, modalidade de acompanhamento, apresentação e aprovação | Escolha única. |
| Textos para revisar e cenas ou efeitos compatíveis | Seleção múltipla. |
| Roteiro, referências e resultado | Prévia nativa quando disponível. Para decisões sobre uma prévia, ofereça o controle de aprovação próprio da etapa. |

Se faltar o componente adequado, mostre a mesma informação em texto e use opções numeradas quando houver uma decisão. Informe se pode escolher uma ou várias e aceite nomes, números ou voz. Um seletor de uma resposta pode servir às escolhas exclusivas. Preserve a multisseleção em uma única resposta de chat se a sessão só oferecer escolha única. Use campo livre para pedidos adicionais quando o controle permitir e aguarde a resposta antes de avançar uma escolha indispensável. Aproveite as escolhas que a pessoa já informou.

## 1. Escolha do produto

Acione a Shopee quando houver busca ou anúncio a identificar. Apresente os resultados do conector no chat e, quando houver escolha em aberto, destaque até três candidatos com as informações confirmadas. Se o usuário já indicou o anúncio e a variação, confirme a correspondência e siga para a análise. Se a resposta no chat não identificar o SKU de forma inequívoca, peça só a identificação necessária.

Registre anúncio, loja, variação, quantidade, fotos disponíveis e vídeo de referência. Confira se o vídeo mostra o mesmo item ou a mesma variante. Rotule referências de variantes diferentes e use-as apenas para detalhes comprovadamente comuns.

## 2. Escolha de acompanhamento

Logo depois de confirmar o produto e a variação, pergunte **Quer ver alguma proposta antes de gerar ou posso seguir até a entrega?** Se quiser ver antes, ofereça só **Ver texto da narração antes** e **Ver roteiro das cenas antes**, com escolha de um ou dos dois. A skill escreve as propostas. Use escolha única para a modalidade e multisseleção para os textos, conforme os componentes disponíveis. Se autorizar **Seguir automaticamente até a entrega**, a skill gera e monta com base nas cenas e nos efeitos escolhidos. Consulte a [revisão de textos e a autorização](../.agents/skills/interpretar-presets-higgsfield/references/acompanhamento.md).

## 3. Análise antes de sugerir

| O que o agente verifica | Como isso limita as opções |
| --- | --- |
| Fotos, descrição, rótulo, escala, faces visíveis e partes do kit | Uma foto frontal sustenta plano frontal, aproximação no mesmo eixo ou detalhe visível. Uma órbita requer todas as faces que vão entrar em quadro. |
| Vídeo real acessível | Use [Analisar vídeo de produto](../.agents/skills/analisar-video-de-produto/SKILL.md) para verificar SKU, gesto e disponibilidade do recorte. Registre a evidência observada. Se só houver player e a produção depender do arquivo, indique a cena como pendente e ofereça uma opção executável com as mídias já disponíveis. |
| Lacunas ou fontes conflitantes | Separe aparência, benefícios comprovados e funcionamento. Se o vídeo estiver inacessível ou o gesto encoberto, use apenas o que as fotos mostram. Peça um trecho se a ação incerta for indispensável para o vídeo solicitado. |
| Prioridades e limites já dados pelo usuário | Fixe presença em cena, finalidade, duração, voz, texto, efeito e formato que já foram definidos. Reaproveite as escolhas quando passar de um card para outro. |

Selecione duas ou três opções de apresentação viáveis, ordenadas pela evidência que melhor ajuda a vender o produto. Se houver uma única opção viável, apresente-a com a justificativa e deixe o usuário ajustar em texto. Identifique o que a referência sustenta em uma linha. Trate o resultado do catálogo como opção de direção. A validação do vídeo ocorre depois da geração.

## 4. Card de apresentação

**Pergunta** · Como você quer apresentar o produto?

Ofereça opções de escolha única adaptadas ao SKU, com um efeito de decisão por vez. Exemplos de rótulos:

| Opção de apresentação | O que promete mostrar | Combinações para selecionar |
| --- | --- | --- |
| Mãos demonstrando | Pega, uso, abertura ou encaixe com o gesto identificável | Função e resultado. Use plano fixo na ação quando ela precisar de prova. |
| Só o produto | Forma, marca, acabamento ou composição do kit | Vitrine, detalhes, geometria ou embalagem, conforme os ângulos confirmados. |
| Persona apresentando | Fala em câmera, uso no corpo ou contexto humano | Contexto e vitrine. Corte para as mãos ou produto quando forem a melhor evidência. |

Informe o que muda entre as opções. Mostre uma recomendação com a razão concreta, como “o vídeo mostra a trava inteira em perfil”. A próxima pergunta usa a apresentação escolhida. O usuário pode ajustar o texto ou pedir outra ideia.

## 5. Card de cenas e efeitos

**Pergunta** · Quais cenas e efeitos você quer incluir?

1. Filtre o catálogo pelo SKU, apresentação, referências e modelo escolhido. Os campos `requer` são cumulativos. A ausência de `apresentacoes` permite todas as apresentações. A correspondência vale somente para o SKU confirmado. Use a alternativa indicada apenas quando ela própria passar no filtro. Mostre-a com seu próprio rótulo.
2. Ofereça normalmente de três a seis opções por multisseleção, ou menos quando só essas forem viáveis. Se só restar uma, ofereça essa opção com “Continuar sem efeito extra”. Se nenhuma for viável, apresente a alternativa verificável ou peça a referência indispensável. Adapte o rótulo ao produto, como “Mostrar a trava funcionando”, e mantenha o ID `demonstracao`.
3. Use o controle de seleção múltipla ou o equivalente em texto descrito acima. Registre a lista exibida antes de interpretar números. “Continuar sem efeito extra” é exclusivo. Se vier marcado com outros itens, pergunte qual intenção prevalece. Uma ideia em campo livre pode ser ligada a uma opção conhecida ou registrada como direção personalizada com a origem e a evidência correspondentes.
4. Guarde a escolha e os IDs dos presets. Use uma lista vazia em `movimento` para indicar câmera firme ou corte determinado pelo plano. Preserve o pedido já aprovado ao revisitar uma etapa.

## 6. Ajustes que alteram o vídeo

Antes de oferecer rotas de geração, consulte `balance` e `models_list` com `unlim:true`. Confira os modelos e parâmetros aplicáveis no [fluxo de produção](../.agents/skills/interpretar-presets-higgsfield/references/producao.md). Apresente escolhas de formato, duração, voz e texto em tela quando mudarem a direção e ainda precisarem de decisão do usuário. Se a voz estiver delegada, defina o perfil a partir da intenção do vídeo e da persona. Use o [fluxo de decisão de voz](../.agents/skills/interpretar-presets-higgsfield/references/producao.md#decidir-a-voz) se o conector exigir a seleção de um preset. Filtre por plataforma, apresentação, modelo e mídia. Para Shopee Vídeo, proponha 9:16 e 15 s quando fizer sentido. Registre duração final e duração por clipe separadamente. Na estrutura UGC, divida um vídeo de 30 s em dois clipes de 15 s. Fala em câmera exige persona e uma rota de sincronização viável. A ficha nativa determina voz, texto e formato permitidos. Legendas da fala exigem locução ou fala em cena. Destaques podem existir com vídeo sem voz. Reaproveite os valores já dados.

## 7. Interpretar, aprovar e produzir

1. Passe à skill **Interpretar presets do Higgsfield** as escolhas, os presets de origem, o SKU, evidências, modelo, formato e duração. Para uma escolha com mais de um efeito, mantenha no mesmo plano os movimentos compatíveis, separe movimentos que disputam o mesmo instante e devolva opções quando a solução mudar a intenção aprovada.
2. Monte gancho, cenas com tempo, câmera, ação, narração, texto, CTA e evidência por plano. Depois que a pessoa marcar os efeitos que quer usar, a skill monta o roteiro completo e escreve a narração. Se ela tiver escolhido ver uma dessas propostas, mostre a proposta antes de gerar e pergunte **Aprova assim?** com as opções **Aprovar como está** e **Pedir alteração**. Em caso de alteração, revise a proposta afetada e reapresente para aprovação. Use mídia já aprovada quando ela cumprir o plano. Quando o roteiro pedir storyboard, prepare e revise a prancha conforme a rota.
3. Na produção autorizada, siga até a entrega depois da revisão de texto escolhida. Cote cada etapa com as referências reais. Se uma mídia só existir após a etapa anterior, cote com a saída pronta. No modo contínuo, escolha a abordagem e prossiga mantendo os efeitos e as escolhas criativas registradas. Se a cobertura ou as referências indispensáveis faltarem, apresente alternativas.
4. Pause para revisão dos textos escolhidos antes de gerar ou quando faltar decisão indispensável. Em qualquer modo, confira as saídas, preserve as aprovações dos planos independentes e entregue o vídeo completo. Para publicação, confirme a sacolinha e obtenha aprovação específica quando a etapa for solicitada.

## Exemplos de aplicação

| Evidência e opção escolhida | Card seguinte | Cruzamento aplicado |
| --- | --- | --- |
| Escova extensível com vídeo mostrando a trava e o curso do cabo. O usuário escolheu mãos demonstrando. | “Aproximação suave”, “Mostrar a trava funcionando” e “Close no encaixe”, selecionáveis em conjunto. | `/push-in` no gancho, `/how-it-works` no perfil fixo durante o gesto e `/feature-zoom` depois do travamento. |
| Caneca com foto frontal nítida, alça parcialmente visível e nenhum verso. O usuário escolheu só o produto. | “Aproximação frontal” e “Detalhe da estampa”, selecionáveis em conjunto. | `/hero-shot` com direção de `/push-in`, seguido de um close com `/label-trace` adaptado quando os dois forem marcados. Mantenha o lado documentado e as letras da referência. |
| Kit com embalagem fechada e foto dos componentes separados, sem vídeo de abertura. | “Embalagem em destaque” e “Tudo o que vem no kit”, selecionáveis em conjunto. | `/hero-shot` com `/push-in` e corte para `/bundle` com `/flatlay` quando os dois forem marcados. A sequência de abrir a caixa exige referência própria. |
