---
name: analisar-video-de-produto
description: >-
  Analise o vídeo de um produto Shopee para confirmar o SKU, verificar um gesto
  ou estado e selecionar evidência para o Prompt Mãe e o Higgsfield. Use com
  anúncios, anexos, mídia confirmada, links de vídeo ou dúvidas sobre o produto.
---

# Analisar vídeo de produto

1. **Defina a prova.** Reaproveite o anúncio, SKU, variação e fotos. Identifique a ação ou o estado que precisa comprovar antes de recomendar a cena.
2. **Localize a mídia.** Priorize anexo, ativo confirmado ou arquivo direto autorizado. Se a Shopee devolver só fotos e IDs, consulte a página pública quando acessível. Um player pode sustentar observação. Prepare um recorte somente quando houver acesso autorizado ao arquivo. [Captura, inspeção e envio](references/captura-e-envio.md)
3. **Confira o gesto.** Compare o vídeo com o SKU. Observe estado inicial, contato, partes fixa e móvel, percurso, parada, estado final e oclusões. Use timestamps e quadros mais próximos quando isso esclarecer a ação.
4. **Recomende o uso.** Use recorte para ação contínua comprovada, quadros para estados e fotos para aparência. Quando a ação só estiver visível no player, passe a evidência ao roteiro e marque a mídia como pendente se for indispensável à geração. Peça só o trecho que falta.
5. **Entregue à etapa seguinte.** Registre fonte, variante, timestamps, fatos, incertezas, cenas sustentadas, mídia e papel recomendado. Separe autorização para enviar como referência da autorização para reutilizar no MP4. Marque no questionário apenas os critérios comprovados.

Na rota de zero créditos, use a inspeção da referência por player ou pelo `sandbox_exec` do Higgsfield. A análise dedicada em `video_analysis_create` consome créditos e exige autorização fora dessa rota. Quando autorizada, acompanhe-a em `video_analysis_status`. O fluxo de produção recebe somente a mídia autorizada.
