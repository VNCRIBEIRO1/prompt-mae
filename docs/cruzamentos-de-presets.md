# Cruzamentos de presets para anúncios

Auditoria do catálogo fixo do Higgsfield em 30/11/2026. As 80 receitas foram resolvidas individualmente. A contagem inclui **45 de imagem, 18 de movimento e 17 temáticas**, totalizando 80. O [inventário](../Prompt_Mae.md#inventário-dos-80-presets) contém os comandos e seus efeitos. Esta matriz usa seus efeitos visíveis para orientar a escolha antes do roteiro. O [catálogo de opções](opcoes-do-chat.json) registra quais linhas alimentam cada escolha fixa e a condição para mostrá-la.

| Grupo | Receita nativa conferida | Aplicação no Prompt Mãe |
| --- | --- | --- |
| 45 de imagem | GPT Image 2.6 Sunburst. Todos os 45 publicam 3:4, 2K e qualidade alta como padrão nativo. | Use a composição como ideia, um quadro real aprovado ou uma imagem gerada separadamente com cotação zero. Para vídeo Shopee, componha no formato aprovado, geralmente 9:16. |
| 18 de movimento | Preparo em Nano Banana Pro, seguido de Seedance 2.0 em modo padrão. Todos os 18 publicam 3:4, 6 s, 1080p e vídeo sem áudio como padrão nativo. | Descreva a câmera ou o efeito no prompt direto de **Seedance 2.5 Omni Reference**. Preserve as fotos do SKU como referência e use o vídeo real para a ação observada. |
| 17 temáticos | Preparo de quadro em GPT Image 2.6 Flare, seguido de Seedance 2.5 Omni. Todos os 17 publicam 9:16, 8 s, 1080p e vídeo sem áudio como padrão nativo. | São receitas de retrato e fantasia. A rota padrão de apresentação de produto fica nas duas primeiras famílias. Veja o tratamento dos temáticos ao fim da matriz. |

As combinações abaixo são propostas de direção baseadas nas receitas e na documentação de referências da plataforma. A auditoria conferiu o catálogo e a coerência dos cruzamentos. A fidelidade de cada combinação com um SKU específico é verificada no material gerado. Uma combinação aprovada no chat orienta o plano. Em cada linha aplicada, use a [regra de preparação](orquestracao.md#passagem-da-imagem-para-o-vídeo) para decidir se a mídia aprovada entra direto, se falta um quadro avulso ou se o roteiro requer prancha. Para execução nativa, resolva a ficha exata e siga suas entradas.

## Como o agente seleciona

1. Fixe o papel do plano no roteiro. Gancho, prova de uso, detalhe, contexto, fecho ou peça separada.
2. Consulte as evidências do SKU. Selecione a linha da matriz cuja condição seja satisfeita. Quando houver mais de uma opção, ofereça apenas as direções que o usuário percebe como diferentes.
3. Atribua a cada plano uma função principal. Em plano de prova, deixe o gesto legível. Use efeitos e mudanças de escala no gancho, no corte ou depois da ação quando fizerem sentido.
4. No prompt direto, escreva a ação e a câmera em linguagem descritiva. Associe a foto à aparência, o vídeo à ação e o quadro inicial ou final ao estado que cada um fixa. Para ângulos e partes decisivas, use referências reais separadas.
5. Registre o cruzamento no briefing e revise os instantes críticos. Se a direção exigir uma face oculta, uma ação não comprovada ou um efeito que cubra o produto, use a alternativa verificável da matriz.

## Matriz das 45 composições de imagem

| Composição | Direção de câmera, efeito ou corte | Condição e aplicação |
| --- | --- | --- |
| `/hero-shot` | `/push-in` | Vitrine frontal a partir da face comprovada. Termine em quadro estável para a marca ou CTA. |
| `/vertical-hook` | `/push-in` ou `/whip-pan` | Gancho em 9:16. Para a panorâmica, reserve espaço no quadro e pare antes da leitura do rótulo. |
| `/signature-frame` | `/light-sweep` ou quadro fixo | Fecho de marca. A luz passa pelo relevo sem comprometer letras ou mudar a cor. |
| `/minimalist-white` | `/push-in` | Opção discreta de estúdio. Preserve altura aparente e sombra de contato. |
| `/luxury` | `/light-sweep` ou `/sunrise-pass` | Gancho de acabamento. Use reflexo compatível com o material e termine com cor fiel. |
| `/pedestal-shot` | `/crane-reveal` | Revelação vertical. Se a perspectiva ampliar o produto, traga uma referência de escala no plano seguinte. |
| `/power-angle` | `/crane-reveal` curto | Use o ângulo baixo quando a base e as faces expostas estiverem documentadas. |
| `/new-drop` | `/whip-pan` ou `/push-in` | Gancho de lançamento quando o status estiver confirmado. |
| `/symmetry` | `/push-in` no eixo ou `/shadow-motion` ao fundo | Centralize a composição. Preserve assimetrias do produto e a leitura da marca. |
| `/feature-zoom` | `/detail-scan`, `/macro-glide` ou `/label-trace` | Comprove previamente a peça, o material ou o rótulo que entra em close. |
| `/how-it-works` | Perfil fixo e corte para `/detail-scan` | Mostre o gesto inteiro com referência real e faça o close após a ação. Com fotos apenas, corte entre estados documentados. |
| `/quick-steps` | Planos fixos por passo e `/topdown-dive` depois do gesto | Cada passo pede evidência. Reserve a mudança de eixo para o corte ou a revelação final. |
| `/usage-guide` | Plano fixo e cortes entre usos comprovados | Mantenha cada uso legível e as mãos em escala. |
| `/in-hand` | Plano firme ou `/push-in` curto | Confirme tamanho e pegada. Se o gesto for complexo, mantenha o quadro firme. |
| `/before-after` | Dois planos equivalentes ligados por corte | Reproduza condições comparáveis com evidência do antes e do depois. Preserve câmera e escala. |
| `/main-benefit` | `/push-in`, seguido de demonstração estável | Selecione um benefício comprovado e mostre a ação ou detalhe que o justifica. |
| `/benefits` | Cortes ou `/detail-scan` | Selecione os fatos que cabem no vídeo e distribua na locução ou na arte de apoio. |
| `/three-reasons` | Três cortes com indicação visual de cada fato | Cada razão precisa de fonte. A ficha estática atende quando o clipe está cheio. |
| `/product-angles` | `/half-turn`, `/product-spin` ou `/floating-roll` | Meia-volta só com as faces percorridas. Giro inteiro exige cobertura completa. Suspensão é vitrine estilizada e exige os ângulos que revela. |
| `/bundle` | `/pull-back` ou corte para vista superior | Quantidades e variações do kit precisam estar confirmadas. Preserve todos os componentes no quadro. |
| `/flatlay` | `/topdown-dive` ou quadro superior fixo | Revele a disposição real. Aproxime apenas depois de mostrar o conjunto. |
| `/inside-pack` | Vista superior ou `/topdown-dive` após abrir | Só mostre o interior documentado. |
| `/unboxing` | Abertura em plano estável e revelação em `/topdown-dive` ou `/pull-back` | Exija prova do lacre, da abertura e do conteúdo. Se houver só foto do conteúdo, use um corte e apresente o kit. |
| `/whats-inside` | Quadro superior fixo ou `/detail-scan` curto | Liste apenas componentes ou ingredientes verificáveis no rótulo e na fonte. |
| `/retail-stack` | `/pull-back` | Composição de prateleira. Identifique a unidade anunciada quando a cena mostrar múltiplas caixas. |
| `/gym-bag` | `/pull-back` | Contexto esportivo plausível. Separe objetos de cenário do que vem no anúncio. |
| `/kitchen-scene` | `/pull-back` ou `/crane-reveal` | Mostre ambiente de cozinha compatível com o uso verificado. |
| `/on-desk` | `/pull-back` | Revele contexto de mesa e preserve a escala documental do produto. |
| `/shelf-ready` | `/crane-reveal` leve | Mostre o produto apoiado com estabilidade e deixe marca legível. |
| `/travel-pack` | `/pull-back` ou vista superior | Contextualize transporte apenas quando dimensões e aplicação sustentarem a cena. |
| `/weekend-carry` | `/pull-back` ou cortes de contexto | Mostre a aplicação relevante. Objetos de cenário ficam visualmente separados do item anunciado. |
| `/care-guide` | Quadro estável ou locução sobre o gesto real | Siga os cuidados da embalagem ou do fabricante. Use apoio estático se houver texto demais. |
| `/myth-fact` | Corte direto ou quadro estático legível | Use apenas com fato demonstrável e alegação sustentada. Pode ficar como arte separada. |
| `/product-match` | Planos fixos ou arte estática | Só mostre variantes confirmadas e indique claramente qual é a do anúncio. |
| `/saveable-tip` | Quadro estável ou arte separada | Dica curta verificada. Pode orientar a fala se o usuário pediu vídeo sem texto. |
| `/specs` | Quadro fixo ou `/label-trace` | Para texto, medidas e números, use dados verificados em locução ou texto editável. |
| `/reel-cover` | Imagem estática | Capa separada se prevista. Use enquadramento final e preserve o SKU. |
| `/share-card` | Imagem estática | Peça extra somente quando prevista no briefing. |
| `/swipe-opener` | Imagem estática ou primeiro quadro do gancho | Composição pensada para carrossel. Em vídeo, aproveite apenas o enquadramento útil. |
| `/moodboard` | Planejamento | Referência para ambiente, luz e cor. As fotos do SKU sustentam sua geometria e seus detalhes. |
| `/color-pop` | `/whip-pan` ou `/paint-wave` no fundo | Use grafismos na abertura ou transição mantendo cor original, rótulo e contorno da peça. |
| `/fabric-wave` | `/texture-track` ou `/macro-glide` no trecho de material | Trate tecido de cenário como contexto. Quando o tecido for do produto, use o material real e preserve sua construção. |
| `/ice-capsule` | Quadro estilizado ou `/push-in` curto | Só em gancho compatível com frio e com leitura do item. Evite inferência de resistência ou desempenho. |
| `/powder-cloud` | `/impact` ao fundo | Gancho estilizado com a área de marca e demonstração livre. |
| `/water-splash` | `/liquid-wrap` no gancho | Use água junto do produto apenas com contexto e uso documentados. Preserve superfície, função e legibilidade. |

## Checagem dos 18 movimentos

| Movimento usado como direção no Omni | Área que o agente precisa verificar |
| --- | --- |
| `/crane-reveal` | Ângulo e faces que a subida ou descida revelará. |
| `/detail-scan` | Detalhes verificáveis e continuidade entre eles. |
| `/floating-roll` | Todas as faces expostas e autorização para um plano claramente estilizado. |
| `/half-turn` | Faces percorridas durante a meia-volta. |
| `/impact` | Partículas longe do rótulo, das mãos e da área funcional. |
| `/label-trace` | Letras de referência, foco e reflexo sem deformar a impressão. |
| `/light-sweep` | Cor fiel e reflexos coerentes com o material. |
| `/liquid-wrap` | Uso ou contexto plausível e área de prova livre de líquido. |
| `/macro-glide` | Macro nítida na região atestada pela fonte. |
| `/paint-wave` | Tinta restrita a cenário ou transição quando puder parecer parte do produto. |
| `/product-spin` | Cobertura do giro de 360° e contorno coerente durante a volta. |
| `/pull-back` | Cenário, componentes e escala na área revelada. |
| `/push-in` | Eixo documentado, contorno e foco final. |
| `/shadow-motion` | Marca e volume legíveis durante a passagem da sombra. |
| `/sunrise-pass` | Cor e material distinguíveis durante a mudança de luz. |
| `/texture-track` | Textura real visível e foco no plano do material. |
| `/topdown-dive` | Topo e área de destino comprovados, sem esconder o gesto. |
| `/whip-pan` | Panorâmica antes da prova e tempo para ler o quadro de chegada. |

## Tratamento dos 17 temáticos

O agente pode usar uma ideia abstrata de luz ou ambiente quando a direção temática tiver sido pedida e couber em um gancho separado da prova do produto. Mantenha SKU, cor, textos e partes intactos. A execução de uma receita temática específica depende de pedido explícito, da receita vigente e da cobertura integral. O preparo nativo usa Flare, que teve o ilimitado recusado na cotação registrada no guia. As opções abaixo são avaliação editorial dos efeitos, sem alterar essa dependência.

| Presets | O que pode orientar a direção | Condição para produto |
| --- | --- | --- |
| `/abandoned-carnival`, `/haunted-house-awakens`, `/pumpkin-monarch`, `/vampire-castle` | Cenário revelado por luz, passível de descrever com direção de `/sunrise-pass` ou `/crane-reveal` | Gancho temático separado. O produto recebe um plano de vitrine com luz suficiente para prova. |
| `/alien-reveal`, `/blue-flame-skeleton`, `/living-skeleton` | Mudança de luz ao fundo, passível de traduzir como direção de `/light-sweep` | Restrinja a variação ao fundo. Transformações do retrato e chamas próximas ao item ficam fora da demonstração. |
| `/midnight-spell`, `/witch-familiar`, `/vampire-bat-swarm` | Atmosfera, profundidade e movimento de fundo, com aproximação lenta | Gancho temático pedido. Mantenha a prova livre de névoa, animais ou outros elementos que encubram a peça. |
| `/demon-awakening`, `/full-moon-werewolf`, `/haunted-mansion-ghost`, `/rise-from-the-grave`, `/spider-throne`, `/the-wrong-reflection`, `/zombie-awakening` | Transformações de personagem, reflexo impossível ou criatura | Reserve para projetos de personagem. Reflexos, anatomia, escala e física precisam permanecer confiáveis em anúncio de produto. |

## Referências

- [Guia do Higgsfield para papéis das mídias e referências por cena](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)
- [Referência pública do Seedance 2.5 com mídias de entrada](https://open.higgsfield.ai/models/bytedance/seedance-2.5/reference-to-video/api-reference)
