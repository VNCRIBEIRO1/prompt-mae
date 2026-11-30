# Adaptar o preset ao modelo de destino

Leia o efeito publicado e o esquema do conector. Traduza o efeito em instruções de composição, câmera, ação e corte. Preserve o SKU, o resultado escolhido e o que as mídias comprovam.

## Decidir a preparação

| Tipo | Preparação para a rota direta |
| --- | --- |
| Vitrine, aproximação ou movimento de luz | Aproveite a foto real quando houver a escala, a face e a área de cena necessárias. Prepare um quadro se faltar composição. |
| Close, textura, rótulo ou meio giro | Envie as fotos reais das regiões e ângulos percorridos. Limite a câmera à área documentada e revise o foco e a leitura. |
| Demonstração, abertura ou articulação | Use vídeo real autorizado para orientar a ação ou reaproveite o take real na montagem. Quando só houver fotos de estados, ligue planos por corte. |
| Corte com ponto de partida ou chegada obrigatório | Prepare ou reaproveite um quadro avulso por estado. Use a ancoragem do modelo quando aceita e quando a transição estiver sustentada. |
| UGC físico guiado por sequência | Siga o [perfil UGC](ugc.md). Crie e refine a prancha antes da animação. |
| Galeria ou comando nativo selecionado | Respeite o esquema da ficha, mídias, etapas e modelos. Um movimento como `/push-in` prepara um quadro antes da versão nativa. Um efeito como Canvas parte de vídeo. |

Escolha a preparação por ordem de necessidade:

1. **Foto direta.** Use uma foto real isolada para um plano simples quando ela já mostrar a face, escala e detalhes que a câmera precisa. Use várias fotos separadas quando faces ou estados diferentes sustentarem o plano.
2. **Quadro avulso.** Reaproveite um quadro real ou prepare um no Sunburst se precisar fixar composição ou um estado. Quando o instante precisar ser exato, use o papel de âncora aceito pelo modelo.
3. **Prancha.** Use quando o perfil físico do UGC exigir ou quando vários planos, cortes e continuidade precisarem de uma sequência visual coerente. Preserve as fotos reais como referência de identidade do SKU. Uma sequência de fotos que já resolve o roteiro pode entrar por planos separados. Para qualquer prancha criada, verifique e refine a base antes do envio.
4. **Ação documentada.** Quando o roteiro precisar de um gesto contínuo, combine a foto ou prancha com o vídeo real autorizado. Se só houver fotos dos estados, apresente-os por corte. Se o gesto exato for indispensável e o vídeo faltar, peça o trecho.

**Critério de passagem.** No Omni, cada mídia entra para cumprir uma função. Use uma foto ou um quadro avulso sem gerar prancha quando ele resolver o plano. Se o roteiro escolher uma prancha, passe apenas a versão final refinada e inspecionada. Se houver uma divergência na composição, nas mãos ou no SKU, corrija a etapa afetada antes de animar.

## GPT Image 2.6 Sunburst

- Use `gpt_image_2_6` para compor, criar a prancha ou editar. No catálogo consultado, aceita até 16 imagens de referência. Confira proporção, `resolution` (`1k`, `2k`, `4k`), `quality` e formato da saída. Para a prancha, use PNG e um resultado. Use `medias[].role:"image"` no wrapper do chat. No catálogo, o papel semântico é `image_references`.
- **Criação.** Declare objetivo, composição, enquadramento, região de leitura e a função de cada referência. Em uma prancha, declare proporção, grade, ordem, ação e estado real em cada quadro. Separe geometria, marca e acabamento comprovados de escolhas de cenário e luz. Use texto entre aspas quando a grafia literal for necessária.
- **Edição.** Indique a primeira imagem como base e delimite o quadro, o objeto, a posição e a mudança permitida. Declare os elementos protegidos. Acrescente fotos adicionais somente para confirmar os detalhes necessários. Use marcações quando a interface as expuser. No wrapper consultado, descreva a área pelo texto. Inspecione a saída antes da próxima etapa. O guia de refinamento está em `docs/refinamento-storyboard.md` na raiz do projeto ou em `references/prompt-mae/` no pacote Work.

## Seedance 2.5 Omni Reference

Use `model:"seedance_2_5"` e `mode:"omni_reference"`. A ficha consultada admite clipes inteiros de 4–30 s, proporções `auto`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4` e `9:16`, e anuncia `480p`, `720p`, `1080p` e `4k`. Confira a combinação de resolução, modo, duração e cobertura em cada chamada. A receita UGC tem sua própria janela de 4–15 s por clipe.

| Mídia | Papel no wrapper do Work | Como orientar no prompt |
| --- | --- | --- |
| Prancha refinada | `image` | Atribua ordem, composição e corte. Mapeie os quadros a intervalos de planos que preencham a saída. |
| Fotos do SKU ou da persona | `image` | Dê uma função explícita a cada `@Image N`. Exemplo: geometria e rótulo do SKU, ou identidade e roupa da persona. |
| Vídeo ou áudio | `video` ou `audio` | Use `@Video N` para ação, câmera ou ritmo. Use `@Audio N` para voz, diálogo ou ambiente. Indique a janela em que cada material contribui. |
| Quadro inicial ou final | `start_image` ou `end_image` | Use somente quando precisar fixar o primeiro ou o último quadro. Uma prancha entra como referência de composição. |

O catálogo usa `image_references`, `video_references` e `audio_references` para os papéis semânticos. Limites publicados: 30 imagens contando as âncoras, até 4K cada, 10 vídeos somando até 30 s e 10 áudios somando até 30 s. Numere na ordem real por tipo, usando a sintaxe do perfil ou da interface ativa. Trabalhe com o menor conjunto de referências que sustenta o plano. As fotos reais governam aparência, o vídeo real informa o gesto observado e a prancha orienta a sequência. Resolva divergências na entrada.

### Prompt por intervalos

Indique objetivo, papéis das referências e o início, ação, trajetória da câmera, corte, estado final e áudio de cada trecho. Dê uma ação principal ao plano crítico. Mantenha tempos consecutivos e compatíveis com o clipe. Declare parâmetros de geração nos campos do conector.

> Gere uma demonstração vertical da escova. Use @Image 1 para sequência e enquadramento, @Image 2 para o SKU recolhido e @Image 3 para o mesmo SKU estendido. Use @Video 1 somente para o contato da mão, percurso e parada da trava. Entre 0 e 2 s, mostre a escova recolhida conforme Q1. Entre 2 e 6 s, use perfil fixo conforme Q2 e mostre o gesto observado. Entre 6 e 8 s, corte para o detalhe estável de Q3 com a escova estendida. Preserve a cor, a silhueta e o rótulo das fotos. O áudio entra na montagem.

Exemplo de entrada para `estimate_video_cost`. Preencha com as referências e o prompt finais e confirme a resolução antes de cotar.

```json
{
  "params": {
    "model": "seedance_2_5",
    "mode": "omni_reference",
    "prompt": "<prompt final com papéis e intervalos>",
    "medias": [
      {"role": "image", "value": "<ID da prancha refinada>"},
      {"role": "image", "value": "<ID da foto recolhida>"},
      {"role": "image", "value": "<ID da foto estendida>"},
      {"role": "video", "value": "<ID do recorte autorizado>"}
    ],
    "aspect_ratio": "9:16",
    "duration": 8,
    "resolution": "720p",
    "generate_audio": false,
    "count": 1,
    "use_unlim": true
  }
}
```

Se só tiver as fotos do exemplo, remova a referência de gesto, renumere as imagens presentes e mostre os dois estados com corte. Se o rótulo ou a física falharem, corrija a referência ou use o trecho real autorizado. Para cotar e enviar, siga [Produção no conector Higgsfield](producao.md).

## Fontes oficiais

- [Higgsfield · Guia Seedance 2.5](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)
- [Higgsfield · API pública Reference to Video](https://open.higgsfield.ai/models/bytedance/seedance-2.5/reference-to-video/api-reference). Essa superfície tem seu próprio esquema. Use o catálogo e as ferramentas do chat para chamadas no Work.
- [Higgsfield · GPT Image 2.6 e edição com marcação](https://higgsfield.ai/chatgpt-image-2-6)
- [OpenAI · Guia de prompts e edição de imagem](https://developers.openai.com/api/docs/guides/image-prompting)
