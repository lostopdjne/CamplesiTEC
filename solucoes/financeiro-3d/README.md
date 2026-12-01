# Gerenciar pedidos de impressão 3D pelo WhatsApp e Trello

## Funcionamento e integração

Interprete a mensagem em ação, número de pedido e valores. Persista o pedido e vincule o cartão pelo identificador. Trate pagamento e produção como estados independentes. Confira custo e divisão do lucro usando uma venda fictícia.

**Tecnologias:** Node-RED, WhatsApp, Trello, OpenAI.

## Verificação funcional

Criar pedido fictício, alterar preço pelo número, acompanhar produção e conferir repasse.

O arquivo [topologia.json](topologia.json) registra os tipos dos nós e as ligações de cada saída por posição. IDs são locais a esse diagrama. A topologia serve para reconstrução e revisão do fluxo.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `financeiro_3d.yaml` | packages |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/12)
