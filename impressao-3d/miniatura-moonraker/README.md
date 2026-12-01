# Consultar miniaturas do G-code na Snapmaker U1

O Moonraker informa quais miniaturas o fatiador gravou. O sensor consulta os metadados a cada minuto.

1. Configure [Moonraker](https://github.com/marcolivierarsenault/moonraker-home-assistant) e identifique o sensor com o caminho do G-code relativo à pasta dos trabalhos. O servidor precisa aceitar consultas locais do Home Assistant.
2. No [package](package.yaml), substitua sensor.imp05_filename pela sua entidade. Copie o arquivo para a pasta de [packages](https://www.home-assistant.io/docs/configuration/packages/), valide e reinicie.
3. Preencha o helper **URL local do Moonraker** com a URL base do seu servidor, incluindo protocolo e porta. Carregue um arquivo e aguarde uma atualização.
4. Abra sensor.imp05_metadados_miniatura em Ferramentas do desenvolvedor → Estados. O atributo filename identifica o arquivo e thumbnails contém a lista de miniaturas. Se a lista estiver vazia, confira se o fatiador exportou imagens. O resultado deste package são metadados para uso no painel.

5. No painel Lovelace, adicione um cartão manual e cole [cartao.yaml](cartao.yaml). A imagem é carregada pelo navegador. Ele precisa alcançar a URL do Moonraker e permitir o protocolo da imagem. O cartão seleciona a maior largura disponível e mantém a subpasta do G-code.

## Funcionamento e integração

Use o nome relativo do G-code para consultar metadados. Leia as miniaturas exportadas pelo fatiador e componha o caminho da imagem respeitando subpastas.

**Tecnologias:** Snapmaker U1, Moonraker, REST, Lovelace.

## Verificação funcional

Abrir um trabalho com miniatura e verificar também o comportamento quando ela está ausente.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `imp05_miniatura.yaml` | sensor |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/13)
