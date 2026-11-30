# Refinar a prancha de UGC com GPT Image 2.6 Sunburst

Na adaptação física do Prompt Mãe, o Sunburst faz a criação da prancha e depois seu acabamento. Na receita nativa, o acabamento fica com Seedream 5.5. Siga o [perfil UGC](../.agents/skills/interpretar-presets-higgsfield/references/ugc.md) para definir o número de quadros, a duração e os insumos.

## Preparar a entrada

1. Inspecione a prancha bruta. Corrija SKU, identidade, estados, enquadramento ou layout na base antes do acabamento. Preserve cada quadro vertical no arranjo 21:9 da receita.
2. Envie a prancha inteira primeiro. Acrescente uma foto real só para confirmar um detalhe, como cor, contorno ou grafia. Identifique cada imagem pelo número e pela função.
3. Nomeie as áreas de retoque por quadro, objeto e posição relativa. Escreva o resultado observável e o que precisa permanecer como veio na base. Transcreva os títulos de passo e textos legíveis quando a grafia exata for necessária. Use marcações se a interface as expuser.

## Prompt para refinar a prancha inteira

Preencha os campos entre colchetes. Remova a instrução da Imagem 2 se ela estiver ausente e as instruções opcionais que não se aplicarem.

```text
Edite a Imagem 1 como prancha-base. Entregue uma prancha completa de [proporção], com [número] quadros na mesma ordem, posição e tamanho. Preserve as divisórias e o recorte.
Use a Imagem 2 somente para conferir [detalhe do SKU]. Preserve o enquadramento da Imagem 1.

Aplique acabamento discreto de câmera de celular em luz diurna suave nestas áreas: [quadro, objeto e posição]. Suavize [halo, reflexo ou outro defeito observado], mantendo volume, cor e direção da luz. Preserve as texturas naturais e o foco necessário para ver rótulo e gesto. Adicione granulação fina somente onde ajudar a integrar o acabamento. Mantenha [quadros e regiões protegidos] como na base.

Preserve pose, rosto, expressão, anatomia das mãos, contato e estado das peças. Preserve geometria, escala, cor, acessórios, logotipo e texto do produto. Mantenha literalmente [textos ou títulos dos passos] na posição de origem. Se o retoque comprometer um contorno, dedo, encaixe ou letra, conserve a região da base.
```

## Prompt para um retoque localizado

```text
Edite a Imagem 1. No quadro [número], altere apenas [objeto e posição] para [resultado visível]. Preserve [forma, cor, foco e texto próximos], os outros quadros, o recorte e as divisórias. Use a Imagem 2 somente para confirmar [detalhe], se anexada.
```

Exemplo: suavize o reflexo na cerâmica abaixo da estampa no quadro 3. Preserve cada letra, o contorno da caneca e a alça.

## Chamada do Sunburst pelo conector

Envie os parâmetros a `estimate_image_cost`. Reaproveite a mídia confirmada ou o ID do job concluído da base. Para a prancha física, comece em 21:9, 2K, PNG e qualidade média para o passe de acabamento. Confirme os campos no catálogo. Na interface de chat consultada, a localização do retoque entra pelo texto. Controles de outra interface, como marcação visual, máscara ou planejamento, dependem do esquema ativo.

```json
{
  "params": {
    "model": "gpt_image_2_6",
    "prompt": "<prompt final com o mapa da prancha>",
    "medias": [
      {"role": "image", "value": "<ID confirmado ou job concluído da base>"}
    ],
    "aspect_ratio": "21:9",
    "resolution": "2k",
    "quality": "medium",
    "output_format": "png",
    "count": 1,
    "use_unlim": true
  }
}
```

Com as entradas conferidas, o ilimitado ativo e `cost.credits_exact:0`, chame `generate_image` com `params:{"ref":"<quote_ref>"}` quando a cotação retornar essa referência. Confira a saída pelo [fluxo de produção](../.agents/skills/interpretar-presets-higgsfield/references/producao.md). Cada correção tem sua própria cotação.

## Inspeção, correção e passagem ao Seedance

- Guarde os IDs e arquivos da base e do refinamento. Compare todos os quadros com a base e as fotos reais. Confira divisórias, recorte, mãos, identidade, estado do produto, foco, grafia e melhora do acabamento.
- Faça correção localizada se houver divergência. Se a região externa precisar ficar intacta e houver alinhamento de enquadramento e dimensões, aplique só a região aprovada sobre a base no sandbox previsto. Confira o recorte incorporado e a igualdade dos pixels externos. Se não houver inspeção ou alinhamento, deixe a saída pendente.
- Passe a prancha refinada e aprovada como `image` de composição à próxima prancha ou ao Seedance. Numere as referências na ordem real. Use as fotos separadas para produto e pessoa. Envie o gesto real autorizado como `video` quando necessário. Mapeie cada quadro da prancha para o intervalo do clipe.

## Fontes

- [Higgsfield · GPT Image 2.6 e edição com marcação](https://higgsfield.ai/chatgpt-image-2-6)
- [OpenAI · Prompts de imagem, edições e referências](https://developers.openai.com/api/docs/guides/image-prompting)
- [Higgsfield · Papéis de mídia e progressão no Seedance](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)
- No conector, consulte `/ugc-video/references/boards`, a referência do perfil escolhido e `models_get` para `gpt_image_2_6`.
