# Acompanhar perguntas e mensagens de compradores pelo WhatsApp

## Funcionamento e integração

Associe cada pergunta ou conversa à conta e ao pedido. Direcione avisos conforme as assinaturas por pessoa e conta. Trate conversas bloqueadas e evite reenviar a confirmação ao próprio respondente.

**Tecnologias:** Mercado Livre, Node-RED, WhatsApp, OpenAI.

## Verificação funcional

Encaminhar uma pergunta fictícia, registrar a resposta e conferir os destinatários.

O arquivo [topologia.json](topologia.json) registra os tipos dos nós e as ligações de cada saída por posição. IDs são locais a esse diagrama. A topologia serve para reconstrução e revisão do fluxo.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `mercadolivre_mensagens_card.yaml` | cards, fold-entity-row |
| `ha_voz.yaml` | packages |
| `mercadolivre_mensagens.yaml` | input_boolean, input_button, input_text, automation |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/17)
