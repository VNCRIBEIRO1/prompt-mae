# Auditoria da orquestração

Revisão de 30/11/2026. A consulta do Higgsfield abrangeu as fichas de Sunburst e Seedance 2.5, o inventário de 80 receitas fixas, o comando UGC e seus seis perfis, as referências de duração e prancha e exemplos de galeria, imagem, movimento e montagem. Foram usados o conector e os guias oficiais.

| Ponto | Verificação |
| --- | --- |
| Instalação no Work | O README registra instalação e conexão de Shopee e Higgsfield, importação dos dois ZIPs e teste de acesso em conversa Work. |
| Catálogo e execução | Efeitos do questionário remetem às fichas de origem. Presets nativos usam dependências e slots próprios. O esquema consultado do Canvas exige vídeo. |
| Duração | Seedance 2.5 Omni admite 4–30 s no catálogo do conector. Cada clipe da receita UGC tem 4–15 s. |
| Imagem e passagem | O UGC físico nativo cria em Sunburst, refina em Seedream 5.5 e inspeciona. A adaptação faz criação e refinamento em chamadas Sunburst distintas. A versão inspecionada segue ao próximo estágio. Fotos e quadros avulsos podem entrar diretamente no Omni. |
| Áudio | O UGC nativo usa fala nativa do Seedance. A skill decide tom, cadência e rota quando delegados. A locução avulsa reutiliza voz autorizada ou pede seleção no conector quando faltar o par de voz. |
| Orçamento | Catálogo e saldo foram consultados. A produção continua condicionada ao ilimitado ativo e à cotação com as entradas reais. |

## Conferência do pacote

Foram conferidos os arquivos, links internos, opções do questionário, inventário e pacotes de importação. A verificação foi documental e estrutural, sem instalação de plugins ou skills na conta, sem submissão de mídia e sem geração de imagens ou vídeo.

## Verificação do conector no Work

- As ferramentas de resolução de preset, catálogo, mídia, cotação, geração, acompanhamento, edição e entrega estão indexadas no [mapa por etapa](../.agents/skills/interpretar-presets-higgsfield/references/producao.md#ferramentas-por-etapa).
- O catálogo retornou 80 presets fixos. A ficha do Canvas confirmou o slot `media.source_video`. O resolvedor confirmou as 26 consultas dos presets do questionário, dos seis perfis UGC, do planejador e das referências de legendas. As receitas de UGC e montagem foram lidas com suas instruções para OpenAI.
- Uma chamada diagnóstica ao sandbox confirmou FFmpeg, FFprobe, Pillow e o planejador UGC. O planejador dividiu 31 s em 15 + 12 + 4 s. O catálogo consultado anunciou suporte ao ilimitado para Sunburst, Seedance 2.5, Seed Audio e Text to Speech V2.
- As cotações diagnósticas, sem mídias, retornaram zero para Sunburst 21:9, 2K, qualidade média e Seedance Omni 9:16, 720p, 8 s. As cotações reais dependem dos parâmetros finais, das referências e do benefício ativo. Nenhum job de geração foi submetido.
