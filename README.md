# Prompt Mãe · Shopee Vídeo

Produza um anúncio por vez no ChatGPT Work. Use a Shopee para identificar o SKU e o Higgsfield para preparar imagens com GPT Image 2.6 Sunburst e animar com Seedance 2.5 Omni Reference. O projeto usa o ilimitado e exige cotação exata zero antes de cada geração.

## Instalar no ChatGPT Work

1. Abra o ChatGPT no workspace que vai produzir os anúncios. No diretório **Plugins**, selecione **Shopee** e **Higgsfield**, confira os apps incluídos e clique em **Instalar plugin**, quando disponível. Se o ChatGPT pedir, clique em **Conectar** para autorizar a conta correspondente. [Instruções oficiais de plugins](https://help.openai.com/pt-br/articles/20001256-plugins-in-chatgpt)
2. Em **Plugins → Skills (Habilidades) → Adicionar → Carregar do computador**, importe, separadamente, `analisar-video-de-produto-work.zip` e `interpretar-presets-higgsfield-work.zip` da mesma versão. Se você baixou o ZIP do projeto, extraia-o primeiro e selecione os dois ZIPs internos. Se as skills já estiverem instaladas, use a versão revisada no workspace. A opção pode depender do plano e das permissões. [Instruções oficiais de skills](https://help.openai.com/pt-br/articles/20001066-skills-in-chatgpt)
3. Abra uma conversa no **Work**. No compositor, use `@` para selecionar a skill **Interpretar presets do Higgsfield**. Se precisar indicar as integrações explicitamente, selecione **Shopee** e **Higgsfield** pelo menu do compositor. O ChatGPT também pode ativar uma skill ou plugin instalado quando o pedido for relevante.
4. Antes do primeiro anúncio, teste o acesso com o pedido abaixo. Se a interface solicitar autorização ou se alguma ferramenta estiver indisponível, identifique a conexão ou permissão que falta e prossiga com o planejamento que os acessos atuais permitirem.

> Use Interpretar presets do Higgsfield para seguir o Prompt Mãe. Confirme se consegue consultar a Shopee, analisar as referências do produto e ler o catálogo do Higgsfield. Sugira até três produtos de organização de cozinha. Depois que eu escolher o anúncio e a variação, pergunte o que quero revisar e me apresente as opções de cena. Leve até o roteiro em texto.

## Usar no Codex

Abra a raiz do [repositório](https://github.com/VNCRIBEIRO1/prompt-mae) em uma tarefa do Codex. O [AGENTS.md](AGENTS.md) indica o fluxo e as duas skills estão em `.agents/skills/`. Na visualização que oferece plugins, abra **Sources → Use plugins** e selecione os plugins instalados. O roteiro pode avançar com os materiais que você fornecer se os conectores não estiverem expostos. [Instruções para skills no Codex](https://learn.chatgpt.com/docs/build-skills)

## Consultar e empacotar

| Para | Consulte |
| --- | --- |
| Conduzir um anúncio da escolha à entrega | [Prompt Mãe](Prompt_Mae.md) e [Orquestração no Work](docs/orquestracao.md) |
| Escolher apresentação, cenas e efeitos | [Escolhas no chat](docs/escolhas-no-chat.md), [opções](docs/opcoes-do-chat.json) e [matriz](docs/cruzamentos-de-presets.md) |
| Cotejar limites, montar prompts e preparar a produção | [Adaptação por modelo](.agents/skills/interpretar-presets-higgsfield/references/adaptacao.md) e [ferramentas por etapa](.agents/skills/interpretar-presets-higgsfield/references/producao.md#ferramentas-por-etapa) |
| Adaptar os formatos oficiais de UGC | [Perfis e ordem do UGC](.agents/skills/interpretar-presets-higgsfield/references/ugc.md) e [refinamento com Sunburst](docs/refinamento-storyboard.md) |
| Registrar briefing e entrega | [Briefing e roteiro](modelos/briefing-e-roteiro.md) e [revisão e entrega](modelos/revisao-e-entrega.md) |
| Conferir decisões e verificação | [Decisões do fluxo](docs/decisoes.md) e [auditoria](docs/auditoria-orquestracao.md) |

Para reconstruir os dois ZIPs da mesma revisão, execute `python3 scripts/empacotar-work.py <diretório-de-saída>` a partir da raiz do repositório. O script usa a biblioteca padrão do Python 3. Guarde mídias do produto, credenciais, resultados e IDs de execução no ambiente privado do anúncio.
