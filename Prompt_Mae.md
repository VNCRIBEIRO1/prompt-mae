# Prompt Mãe

Crie um anúncio por vez. Use Shopee para confirmar o SKU, Sunburst para criar ou refinar as imagens necessárias e Seedance 2.5 Omni Reference para animar. Antes de gerar, confirme a autorização, as mídias e o ilimitado com cotação exata zero.

## Memória para o agente

1. **Confirmar o anúncio.** Reaproveite produto, critérios e link já dados. Na busca, mostre até três candidatos com loja, preço, avaliação, vendas recentes, link e variante quando verificáveis. Identifique dados datados e lacunas. Use comissão apenas se a fonte a vincular ao anúncio. Confirme SKU, variação e peças do kit.
2. **Definir acompanhamento.** Logo após confirmar o produto, pergunte se a pessoa quer ver a narração, o roteiro das cenas, ambos ou seguir até a entrega. Reaproveite a preferência já registrada. [Escolhas no chat](docs/escolhas-no-chat.md#2-escolha-de-acompanhamento)
3. **Analisar as referências e oferecer opções.** Leia as fotos, a descrição e o vídeo acessível. Identifique o que comprova o SKU, a ação e as alegações. Ofereça uma apresentação entre persona, mãos e produto sozinho. Em seguida, aceite várias cenas ou efeitos com evidência. [Questionário e catálogo](docs/escolhas-no-chat.md) · [Matriz de cruzamentos](docs/cruzamentos-de-presets.md)
4. **Fechar roteiro e rota.** Resolva as fichas de origem. Por plano, registre o efeito, tempo, ação, câmera, estado final, corte, fala e mídias. Para Shopee, proponha 9:16 e 15 s quando adequados. Mostre apenas os textos escolhidos para revisão. Prossiga quando as aprovações e os acessos cobrirem o pedido. [Orquestração](docs/orquestracao.md) · [Briefing](modelos/briefing-e-roteiro.md)
5. **Produzir, revisar e entregar.** Gere as dependências na ordem da rota, inspecione as saídas, monte o vídeo e confira a reprodução. Revise SKU, rótulo, mão, mecanismo, texto, pronúncia e CTA. Registre os IDs para retomar. Entregue o MP4 e o anúncio exato, com legenda ou capa quando previstas. Se houver publicação, confira a sacolinha no rascunho e obtenha autorização específica. [Chamadas do conector](.agents/skills/interpretar-presets-higgsfield/references/producao.md) · [Revisão e entrega](modelos/revisao-e-entrega.md)

## Vídeo de referência e análise sem créditos

Use [Analisar vídeo de produto](.agents/skills/analisar-video-de-produto/SKILL.md) antes de oferecer cenas que dependam de ação real. Registre fonte, SKU, trecho, contato, eixo, percurso, parada e estados visíveis. Um player pode servir de evidência. Para usar um recorte no Higgsfield ou inserir a filmagem no MP4, verifique acesso ao arquivo e autorização para o uso correspondente. Com fotos de estados e sem o gesto, separe os estados por corte.

## Seedance 2.5 em Omni Reference

No [guia de adaptação](.agents/skills/interpretar-presets-higgsfield/references/adaptacao.md#seedance-25-omni-reference), confira os limites, campos e papéis do wrapper do Work. Remeta cada `@Image`, `@Video` e `@Audio` à sua função em cada trecho. Use as fotos reais para identidade, o recorte para a mecânica observada e a prancha para a composição. Quadros avulsos podem fixar o início ou o fim quando a transição estiver sustentada.

## Imagem e cobertura do ilimitado

Reutilize fotos, quadros ou pranchas aprovados que já cumpram a função. Quando faltar imagem, use `gpt_image_2_6`. No UGC físico baseado na receita, crie a prancha, refine a versão inteira com Sunburst e inspecione-a antes de animar ou criar a próxima. [Perfis UGC](.agents/skills/interpretar-presets-higgsfield/references/ugc.md) · [Prompt de refinamento e chamada](docs/refinamento-storyboard.md)

Confirme `balance`, catálogo e cotação da etapa com as referências reais. Se a geração recusar o ilimitado, preserve os resultados inspecionados e deixe a etapa pendente ou replaneje dentro da autorização registrada.

## Narração e sincronização

Escolha áudio nativo, locução separada ou vídeo sem voz conforme o objetivo, a persona, o ritmo das cenas e a receita. Se o tom estiver delegado, decida e registre a direção da voz no briefing. No UGC nativo, a fala é gerada no Seedance. Com voz em off separada na rota direta, meça a fala e sincronize com os planos. Se o gesto real definir o tempo, monte o corte provisório e escreva a narração para as janelas da ação. Para fala em câmera, indique o texto literal e verifique boca, pronúncia e pausas. [Como decidir a voz](.agents/skills/interpretar-presets-higgsfield/references/producao.md#decidir-a-voz) · [Voz, edição e entrega](.agents/skills/interpretar-presets-higgsfield/references/producao.md#voz-edição-e-entrega)

## Catálogo e roteamento

Resolva o token exato com `get_preset_instructions`. Sem token, a consulta retornou as 80 receitas fixas. Nesta auditoria de 30/11/2026, cada receita foi resolvida individualmente. Os comandos de fluxo e as galerias dinâmicas têm entradas próprias. Em cada trabalho, leia a receita ativa e suas dependências antes de usar um comando. Uma receita oficial fixa os modelos dela. Para manter Seedance 2.5 e zero créditos, descreva o movimento desejado e use a geração direta quando o preset usar outro modelo ou incluir uma etapa cobrada. Ao combinar efeitos e enquadramentos, aplique cada um ao plano apropriado. Um nome de preset usado para classificar o plano não é uma chamada. Use comandos de fluxo como `/ugc-video` apenas quando invocados ou previstos pela rota selecionada.

### Fluxos, galerias e utilitários verificados

| Comando | Fluxo resumido | Decisão para esta operação |
|---|---|---|
| `/ugc-video` | Escolher formato → fixar produto e, se houver, pessoa → planejar duração e roteiro → preparar referências exigidas → gerar clipes e montar | Usa 2.5 Omni. Siga o [perfil UGC](.agents/skills/interpretar-presets-higgsfield/references/ugc.md). Na adaptação, use Sunburst nas imagens e no refinamento. |
| `/ugc-flow` | Abre `/ugc-video` em `review` | Resenha com apresentador. Mesma dependência do storyboard físico. |
| `/ads`, `/ads-studio` | Ler marca/produto → cotar → criar peças estáticas | Sem vídeo Seedance. |
| `/ad-multiplier` | Vídeo existente → escolher editar, recriar ou trocar gancho/CTA → gerar variantes e conferir áudio | Ferramenta dedicada com regras próprias. Use montagem ou regravação por plano quando a meta for zero créditos e 2.5 Omni. |
| `/faceless-video` | Escolher estilo → roteiro → imagem, animação e som → editar e verificar | Fluxo distinto. Para produto sem rosto, use a abordagem produto/mãos com Omni direto. |
| `/shorts` | Brief → apresentador → roteiro, takes, B-roll, som, legendas e montagem | Pode usar Seedance 2.5. As demais etapas ficam sujeitas a cotação. |
| `/short-drama` | Escolher estilo → roteiro, elenco e locações → cenas → montagem | Usa Seedance 2.5 no fluxo, voltado a ficção. |
| `/content-factory` | Escolher formato temático → roteiro e narração → render | Voltado a vídeos temáticos; fora do fluxo de demonstração fiel. |
| `/musical-cards` | Escolher ocasião e visual → imagens e canção → montar cartão animado | Voltado a cartões com música. |
| `/product` | Abrir galeria de product shots → selecionar ficha e entradas | Galeria dinâmica. Confirme efeito, modelo e custo de cada escolha. |
| `/motion` | Abrir galeria de motion → selecionar ficha e entradas | Galeria dinâmica. Use a ideia de movimento no Omni direto quando a rota nativa for incompatível. |
| `/effects` | Abrir galeria Viral → selecionar ficha e entradas | Galeria dinâmica. Confirme modelo, créditos e se o efeito respeita a prova do produto. |
| `/genjutsu` | Escolher movimento, estilo ou troca de sujeito → alimentar mídias exigidas → cotar | Rota própria; confira a disponibilidade atual. |
| `/katana`, `/katana/<slug>` | Escolher preset ou vídeo de referência → analisar planos → editar ou recriar | Receita e custo dependem do preset resolvido. |
| `/editing-room` | Abrir a edição em timeline → escolher projeto, cortes e render | Use quando houver acesso e cobertura, mantendo a aprovação no chat. |
| `/build-ai-influencer`, `/ai-influencer` | Abrir o criador de persona → preparar ficha → cotar animação | Para persona recorrente; sem dependência no vídeo de produto. |
| `/narration` | Obter texto, idioma e voz → sintetizar → revisar a fala | Inclua somente com cotação zero ou use voz nativa/fornecida. |
| `/video-montage` | Ordenar fontes → cortar, sincronizar e exportar | Use para unir clipes ou montar com material autorizado. |
| `/thumbnail-generation` | Escolher enquadramento e estilo → gerar e revisar capa | A receita prevê Seedream 5.5 para retoques pontuais. Para uma capa simples no fluxo direto, use quadro aprovado ou imagem com cobertura e cotação zero. |
| `/workspace` | Alias que resolveu para `/on-desk` | Imagem de produto sobre mesa. |
| `/canvas` | Resolveu para preset de galeria com vídeo de entrada e opções de traço sobreposto | Efeito de vídeo existente; consulte a ficha exata. |
| `/gpu`, `/use-after-effects`, `/use-blender` | Computação alugada ou preparação de editor local | Fora da rota de produção pelo chat. |

Para o editor local Katana, resolva `/use-video-editor` e siga o encaminhamento do plugin Higgsfield quando ele estiver disponível. Use as ferramentas de editor local só quando a rota oficial as expuser. As galerias dinâmicas têm entradas além dos 80 presets fixos. A consulta exibiu 418 itens em Product, 231 em Motion e 87 em Effects. Os totais são de cada consulta e podem se sobrepor. Para abrir os catálogos disponíveis, use os comandos de galeria e a paginação do provedor. Cada escolha deve ser resolvida antes de fazer afirmações sobre compatibilidade.

### Os seis formatos de `/ugc-video`

| Formato | Entradas e progressão | Atenção |
|---|---|---|
| `review` | Foto do produto e persona → gancho e fala → demonstração → CTA | Apresentação em quadro. Evite inventar uso pessoal ou endosso. |
| `product` | Referência do item → narração fora de quadro → takes de produto, com mãos opcionais → CTA | Locução nativa em off na receita. Mantenha a pessoa auxiliar sem fala em quadro. |
| `unboxing` | Caixa e conteúdo reais → abertura → revelação → reação da persona | Confirmar lacre, interior e itens antes de descrever. |
| `try-on` | Peça e variação → pessoa usando → detalhes de textura e caimento | Conferir a peça durante a troca de ângulo. |
| `tutorial` | Passos comprovados → pessoa demonstra → rótulos de passo → conclusão | O perfil inclui rótulos por etapa. Para vídeo sem texto, proponha demonstração direta em Omni. |
| `website` | Capturas reais da interface → roteiro → takes de apresentação → composição e legendas | Formato para mostrar uma página. Um link de produto serve para identificar o anúncio. |

## Fontes

- [Guia de prompt e referências do Seedance 2.5](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)
- [Contrato público de vídeo com referências do Seedance 2.5](https://open.higgsfield.ai/models/bytedance/seedance-2.5/reference-to-video/api-reference)
- [Como adicionar produtos ao Shopee Vídeo](https://help.shopee.com.br/portal/10/article/165032)
- Inventário verificado em 30/11/2026 no catálogo de receitas, no resolvedor de comandos, no catálogo de modelos e na cotação dos conectores. A completude das tabelas abaixo refere-se aos 80 presets retornados por essa consulta.


## Inventário dos 80 presets

### 17 presets nativos Seedance 2.5 Omni Reference

Receita nativa conferida: retrato autorizado → quadro inicial com GPT Image 2.6 Flare → Seedance 2.5 Omni Reference. Padrões publicados nas 17 receitas: 8 s, 9:16, 1080p e sem áudio. Os efeitos são temáticos. Como Flare recusou o ilimitado na cotação, estes presets ficam fora da rota de orçamento zero.

| Comando | Fluxo ou efeito por entrada |
|---|---|
| `/abandoned-carnival` | Carrossel acende e maquiagem de palhaço aparece. |
| `/alien-reveal` | Feixe de varredura revela a versão alienígena. |
| `/blue-flame-skeleton` | Chamas azuis revelam meia caveira e formam um halo. |
| `/demon-awakening` | Chifres e asas surgem atrás da pessoa na catedral. |
| `/full-moon-werewolf` | O rosto se transforma parcialmente sob a lua cheia. |
| `/haunted-house-awakens` | Varanda e janelas acendem, depois a porta da casa se abre. |
| `/haunted-mansion-ghost` | A pessoa se torna translúcida e atravessa a porta. |
| `/living-skeleton` | Uma faixa de luz revela meia caveira. |
| `/midnight-spell` | Uma pessoa evoca névoa verde de um caldeirão. |
| `/pumpkin-monarch` | A pessoa coroada acende um campo de abóboras. |
| `/rise-from-the-grave` | Um zumbi se ergue de uma cova rasa. |
| `/spider-throne` | Uma aranha gigante aparece atrás da pessoa sentada. |
| `/the-wrong-reflection` | O reflexo se move enquanto a pessoa fica imóvel. |
| `/vampire-bat-swarm` | Morcegos fazem uma espiral em volta do retrato. |
| `/vampire-castle` | Presas e morcegos aparecem em um retrato gótico. |
| `/witch-familiar` | A névoa violeta toma forma de gato preto. |
| `/zombie-awakening` | Um zumbi e silhuetas aparecem na névoa urbana. |

### 18 presets de movimento de produto com Seedance 2.0

Receita nativa conferida: foto do produto → quadro inicial Nano Banana Pro → Seedance 2.0 em modo padrão, 3:4, 6 s, 1080p e sem áudio. Use a ideia de movimento como direção de cena para a geração direta em Seedance 2.5 Omni.

| Comando | Fluxo ou efeito por entrada |
|---|---|
| `/crane-reveal` | Revelar o produto com deslocamento vertical de câmera. |
| `/detail-scan` | Percorrer detalhes em sequência com closes verificados. |
| `/floating-roll` | Rolar o produto suspenso com as faces documentadas. |
| `/half-turn` | Mostrar uma meia-volta com lados verificados. |
| `/impact` | Criar um gancho com partículas ao redor da peça. |
| `/label-trace` | Percorrer marca e rótulo com referência legível. |
| `/light-sweep` | Varrer uma faixa de luz para evidenciar brilho ou relevo. |
| `/liquid-wrap` | Fazer líquido passar em volta do produto em uma cena compatível com sua aplicação. |
| `/macro-glide` | Deslizar a câmera perto da superfície para revelar acabamento. |
| `/paint-wave` | Fazer uma onda de tinta passar sem esconder o produto. |
| `/product-spin` | Girar o produto inteiro. Exige evidência dos lados revelados. |
| `/pull-back` | Afastar a câmera para revelar ambiente ou kit. |
| `/push-in` | Aproximar a câmera para destacar a peça ou um detalhe. |
| `/shadow-motion` | Projetar sombras em movimento ao redor do produto. |
| `/sunrise-pass` | Passar de sombra para iluminação quente. |
| `/texture-track` | Acompanhar de perto a textura de um material. |
| `/topdown-dive` | Sair de uma vista superior para um close. |
| `/whip-pan` | Usar panorâmica rápida para revelar o produto. |

### 45 presets de imagem com GPT Image 2.6 Sunburst

Receita nativa conferida: foto do produto → GPT Image 2.6 Sunburst em 3:4, 2K e qualidade alta → inspeção → uso opcional como planejamento, referência ou capa. Use o original para verificar a imagem gerada.

| Comando | Fluxo ou efeito por entrada |
|---|---|
| `/before-after` | Compor um contraste verificável entre problema e solução. |
| `/benefits` | Apresentar os benefícios comprovados do item. |
| `/bundle` | Agrupar somente os itens que compõem o kit. |
| `/care-guide` | Montar uma peça com instruções verificadas de cuidado. |
| `/color-pop` | Compor a peça com grafismos coloridos. |
| `/fabric-wave` | Compor tecido esvoaçante ao redor do produto. |
| `/feature-zoom` | Ampliar uma função visível, como trava ou encaixe. |
| `/flatlay` | Organizar produto e acessórios em vista superior. |
| `/gym-bag` | Contextualizar o produto num kit de academia. |
| `/hero-shot` | Posicionar o produto como foco de um quadro de estúdio. |
| `/how-it-works` | Ilustrar montagem ou uso a partir de um mecanismo documentado. |
| `/ice-capsule` | Compor o produto dentro de gelo transparente. |
| `/in-hand` | Mostrar a escala e a pegada por meio de uma mão. |
| `/inside-pack` | Mostrar a estrutura da embalagem quando verificada. |
| `/kitchen-scene` | Situar o produto numa cozinha. |
| `/luxury` | Compor um quadro premium com luz suave. |
| `/main-benefit` | Destacar um único benefício comprovado. |
| `/minimalist-white` | Isolar o item em fundo branco. |
| `/moodboard` | Compor uma referência de direção visual em torno do produto. |
| `/myth-fact` | Contrapor uma crença comum a um fato verificável. |
| `/new-drop` | Criar uma peça de lançamento. |
| `/on-desk` | Posicionar o produto numa mesa de trabalho. |
| `/pedestal-shot` | Apresentar o produto sobre um pedestal com perspectiva monumental. |
| `/powder-cloud` | Compor uma nuvem de pó colorido. |
| `/power-angle` | Dar destaque à forma em ângulo de câmera baixo. |
| `/product-angles` | Compor uma folha de ângulos. Use fotos reais separadas para validar as faces. |
| `/product-match` | Orientar escolha por uso ou variação confirmada. |
| `/quick-steps` | Compor uma sequência curta de passos verificados. |
| `/reel-cover` | Preparar uma capa estática para vídeo curto. |
| `/retail-stack` | Agrupar embalagens repetidas para uma cena de varejo. |
| `/saveable-tip` | Preparar um card com dica verificável. |
| `/share-card` | Criar uma imagem para compartilhar. |
| `/shelf-ready` | Ambientar a peça em uma prateleira. |
| `/signature-frame` | Compor um quadro alinhado à identidade visual. |
| `/specs` | Apresentar especificações que constam da fonte. |
| `/swipe-opener` | Compor a abertura de um carrossel. |
| `/symmetry` | Organizar a composição em torno de um eixo de simetria. |
| `/three-reasons` | Apresentar três razões sustentadas pelas fontes. |
| `/travel-pack` | Posicionar o item em contexto de viagem. |
| `/unboxing` | Compor a embalagem aberta e os componentes confirmados. |
| `/usage-guide` | Mostrar formas de uso sustentadas pela mídia. |
| `/vertical-hook` | Criar um quadro vertical para o gancho. |
| `/water-splash` | Compor um respingo ao redor da peça. Confira a relação com o uso real. |
| `/weekend-carry` | Contextualizar o produto entre itens de fim de semana. |
| `/whats-inside` | Mostrar conteúdo ou ingredientes confirmados. |
