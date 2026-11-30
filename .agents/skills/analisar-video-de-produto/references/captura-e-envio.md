# Captura, inspeção e envio como referência

## Encontrar e verificar a mídia

| Origem | Como proceder |
| --- | --- |
| Anexo já enviado no chat | Inspecione o anexo acessível no chat ou no ambiente de trabalho. Para produção autorizada no Higgsfield, use `media_upload_and_confirm` para anexos do chat ou aproveite seu ID confirmado. |
| Ativo confirmado no Higgsfield | Reaproveite o ID e a URL autorizada disponível. Meça o trecho antes de preparar o prompt. |
| Anúncio da Shopee | Reaproveite os IDs e fotos retornados pela busca. Use o link confirmado ou a rota pública de produto com os IDs observados. Procure mídia exposta pela página ou por um conector autorizado. Se houver só player, registre o que conseguiu observar e procure um arquivo apenas por meios permitidos. |
| Link de arquivo direto autorizado | Verifique se o arquivo contém uma faixa de vídeo que pode ser decodificada. Um URL que leva a HTML, player, login ou página do YouTube requer o fluxo adequado a essa fonte. |
| Página indisponível ou mídia protegida | Registre a indisponibilidade ou a limitação observada. Siga pelas fotos e fatos confirmados. Peça um recorte autorizado somente se o gesto não puder ser substituído por uma opção já comprovada. |

## Medir e inspecionar

Para mídia no fluxo Higgsfield, use `sandbox_exec`: FFprobe mede o arquivo e FFmpeg extrai quadros. Retorne os quadros em `image_paths` e inspecione as imagens antes de registrar o veredito. Use arquivos temporários gerados pela própria execução. Use o sandbox do Higgsfield quando trabalhar com um ativo hospedado no fluxo dessa plataforma. Se o sandbox devolver imagens para inspeção, respeite o limite agregado publicado pela ferramenta e solicite poucos quadros por chamada. Registre o timestamp real quando a ferramenta o informar. Caso use amostragem de taxa fixa, identifique os horários como posições aproximadas e confira o ponto preciso no arquivo original.

```bash
ffprobe -v error -select_streams v:0 \
  -show_entries stream=width,height,avg_frame_rate,r_frame_rate,duration:format=duration \
  -of json "$video_source"
ffmpeg -v error -i "$video_source" \
  -vf 'fps=1/2,scale=320:-2' -frames:v 12 "$work_dir/amostra-%02d.jpg"
```

Faça a varredura em janelas se o clipe exceder o trecho coberto pela primeira amostra. Inspecione em maior frequência no gesto crítico. Compare os quadros antes, durante e depois. Reconheça mudanças por corte, repetição, FPS variável e oclusão. Use uma amostra mais densa apenas onde isso muda a decisão. Registre o ponto de partida, a duração útil e o contexto mínimo para ler início e fim.

Para um recorte a partir de um arquivo decodificável, defina `clip_start` e `clip_duration` em segundos a partir do gesto observado. Preserve a velocidade de ação e o aspecto do vídeo. Se o objetivo for só demonstrar o movimento, remova o áudio incidental, como música ou fala de terceiros.

```bash
ffmpeg -v error -i "$video_source" -ss "$clip_start" -t "$clip_duration" \
  -map 0:v:0 -vf 'pad=ceil(iw/2)*2:ceil(ih/2)*2' \
  -an -c:v libx264 -pix_fmt yuv420p -movflags +faststart "$work_dir/gesto.mp4"
ffprobe -v error -show_entries stream=codec_type,width,height:format=duration \
  -of json "$work_dir/gesto.mp4"
```

Reabra o recorte e confira primeiro e último estados. Meça-o no arquivo produzido. Quando a referência precisar de áudio autorizado, defina isso no plano e preserve a faixa necessária. Para enviar arquivo produzido no sandbox do Higgsfield, reserve um slot com `media_upload`, envie o MP4 na chamada de produção do recorte e confirme com `media_confirm` após resposta HTTP 200. Filme de terceiros pode ser observado como evidência quando acessível. Para envio como referência ao gerador ou inclusão no vídeo final, confirme o uso autorizado correspondente.

## Passagem ao modelo

Consulte `models_get` e o esquema de geração em uso. Escolha o menor trecho que preserve o movimento dentro dos limites do modelo. Quando o mínimo exigir contexto, use quadros adjacentes reais. Se isso não for possível, avalie fotos dos estados ou outra referência autorizada que caiba.

| Destino | Como passar |
| --- | --- |
| Seedance 2.5 Omni Reference | Use `model: seedance_2_5`, `mode: omni_reference`. No conector, use `video` para o recorte e `image` para fotos separadas que ancoram o SKU. O guia documenta até dez vídeos e até 30 s somados. Confira a janela e o formato aceitos pela rota vigente. |
| Seedance 2.0 | A ficha consultada aceita até três referências em vídeo, de 2 a 15 segundos cada. Aplique os papéis da interface em uso. |
| Modelo sem referência de vídeo | Use fotos comprovadas ou quadros avulsos com papéis de aparência ou ancoragem, se aceitos. Para mostrar o gesto real, considere uso do take autorizado na edição. |
| Preset nativo | Consulte o token e a ficha exata. Use o slot de vídeo especificado pela receita. Uma página pública de anúncio não equivale a uma mídia que o preset pode carregar. |

No Omni Reference, deixe as fotos reais governarem cor, rótulo, escala, forma e encaixes. Indique no prompt o que `@Video 1` comprova, como a ordem do contato e o sentido da peça móvel, e a janela da cena onde deve ser usado. Preserve a ordem real dos ativos ao numerar as tags. Passe apenas as mídias relevantes para o plano.

Exemplo de nota interna: “De 2,1 a 4,7 s no original, a mão pressiona a trava lateral e o cabo estende no eixo. O fim do curso é visível, mas a face oposta do botão não aparece. Use o recorte como referência do percurso e a foto lateral como referência da trava e da cor.”

O Prompt Mãe reaproveita a análise, consulta o ilimitado e cota o pedido final com as referências confirmadas antes de gerar.
