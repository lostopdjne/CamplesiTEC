# Conferir comprovantes de postagem do Mercado Livre recebidos no Exchange

## Funcionamento e integração

Leia o comprovante de postagem e extraia os identificadores de pacotes. Cruze-os com a relação prevista para a agência. Separe coincidências, faltantes e dados exclusivos do e-mail e teste com comprovante repetido.

**Tecnologias:** Microsoft Exchange, Node-RED, Home Assistant.

## Verificação funcional

Usar um e-mail fictício para comparar os pacotes previstos com os recebidos pela agência.

O arquivo [topologia.json](topologia.json) registra os tipos dos nós e as ligações de cada saída por posição. IDs são locais a esse diagrama. A topologia serve para reconstrução e revisão do fluxo.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `card_exchange_conferencia.yaml` | entities |
| `exchange_conferencia.yaml` | input_boolean, input_button, automation |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/6)
