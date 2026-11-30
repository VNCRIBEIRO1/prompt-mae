# Orquestração no Work

Use o chat para um anúncio por vez. Registre decisões, evidências e aprovações na [ficha de briefing](../modelos/briefing-e-roteiro.md). Use o [mapa do conector](../.agents/skills/interpretar-presets-higgsfield/references/producao.md#ferramentas-por-etapa) para saber qual chamada executa cada etapa e qual retorno permite avançar.

| Etapa | Ação no Work | Condição para avançar |
| --- | --- | --- |
| Anúncio | Consultar Shopee e confirmar produto, anúncio e variação. | SKU e fontes identificados. |
| Acompanhamento | Escolher se quer revisar a narração, o roteiro de cenas, ambos ou seguir até a entrega. | Preferência registrada logo após confirmar o produto. |
| Evidência | Consultar **Analisar vídeo de produto** para gesto, estados e disponibilidade de mídia. | Evidência por cena. Arquivo autorizado quando a geração depender do recorte. |
| Apresentação e efeitos | Oferecer apresentação única e escolha múltipla de cenas e efeitos. | Direção compatível com o SKU e as referências. [Escolhas no chat](escolhas-no-chat.md) |
| Rota e roteiro | Resolver presets, validar o catálogo, definir formato, duração, mídia e áudio. Mostrar os textos selecionados para revisão. | Plano e autorização registrados. [Produção no conector](../.agents/skills/interpretar-presets-higgsfield/references/producao.md) |
| Imagem e vídeo | Preparar a mídia, cotar e enviar na ordem das dependências. Inspecionar o resultado de cada etapa. | Ilimitado ativo, custo exato zero e saídas revisadas. [Adaptação por modelo](../.agents/skills/interpretar-presets-higgsfield/references/adaptacao.md) |
| Edição e entrega | Montar cortes e áudio, verificar o MP4 e entregar. | Reprodução, fidelidade, fala e CTA conferidos. Obter autorização específica se houver publicação. |

Se o card adequado estiver indisponível, aceite nomes ou números em texto ou voz. Reaproveite aprovações válidas. Antes de gerar, peça só a escolha indispensável ou a confirmação exigida pelo conector.

## Combinar escolhas

Registre o que cada efeito muda na imagem. Combine movimentos compatíveis no mesmo plano e distribua os concorrentes por tempo. Exemplo: aproximação no gancho, câmera firme durante a ação e close após o encaixe. Se a combinação mudar o efeito escolhido, apresente opções. Registre por plano o preset de origem, evidência, roteiro, papéis da mídia e critério de revisão.

## Evidência mínima do catálogo

| Chave | Evidência |
| --- | --- |
| `persona_viavel` | Persona autorizada ou criação elegível. |
| `interacao_com_maos_documentada` | Pegada ou ação visível no mesmo SKU. Um gesto contínuo exige vídeo. |
| `face_comprovada` | Foto ou quadro da face que aparece. |
| `gesto_comprovado_em_video` | Contato, movimento e resultado observáveis. |
| `dois_estados_comprovados` | Os dois estados aparecem em fotos ou quadros do mesmo SKU. |
| `detalhe_funcional_visivel` | Peça visível no ângulo do close. |
| `rotulo_legivel` | Marca, estampa ou texto legível. |
| `textura_comprovada` | Material visível na região do macro. |
| `componentes_confirmados` | Conteúdo e quantidades da variante comprovados. |
| `abertura_comprovada_em_video` | Embalagem inicial e etapas de abertura visíveis. |
| `faces_da_meia_volta_comprovadas` | Todas as faces percorridas aparecem na referência. |

## Passagem da imagem para o vídeo

- **Plano direto.** Use foto, vídeo ou quadro aprovado quando ele cumprir o papel visual. Crie o quadro avulso com Sunburst quando faltar composição ou um estado ancorado.
- **UGC físico com storyboard.** Siga o [perfil e a ordem do Higgsfield](../.agents/skills/interpretar-presets-higgsfield/references/ugc.md). Crie e [refine cada prancha com Sunburst](refinamento-storyboard.md). Avance com a versão inspecionada. Envie-a como referência de composição ao Seedance, com fotos e vídeo reais em seus papéis. O perfil website usa capturas reais.
- **Preset nativo.** Siga a ficha resolvida, os slots e as dependências oficiais. Se a rota for incompatível com o orçamento ou com o modelo fixado, use a adaptação direta com a autorização correspondente.

Retome pelo último job conhecido e pela saída inspecionada. Se o envio for incerto, confira o estado antes de reenviar. Corrija apenas o trecho ou a dependência afetada.
