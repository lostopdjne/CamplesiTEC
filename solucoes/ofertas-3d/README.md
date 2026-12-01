# Filtrar ofertas de filamento no WhatsApp pela lista de compras

## Funcionamento e integração

Leia ofertas e extraia material, cor, quantidade e preço. Normalize o custo e cruze com a necessidade de reposição e tolerância de preço. Teste uma oferta abaixo do teto que não corresponda ao material procurado.

**Tecnologias:** WhatsApp, Node-RED, Home Assistant, estoque.

## Verificação funcional

Comparar uma oferta fictícia com material, cor, preço máximo e necessidade de reposição.

O arquivo [topologia.json](topologia.json) registra os tipos dos nós e as ligações de cada saída por posição. IDs são locais a esse diagrama. A topologia serve para reconstrução e revisão do fluxo.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `ofertas3d.yaml` | input_number, input_boolean, automation |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/19)
