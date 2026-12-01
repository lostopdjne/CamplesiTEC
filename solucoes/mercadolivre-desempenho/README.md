# Acompanhar o desempenho dos anúncios do Mercado Livre no Home Assistant

## Funcionamento e integração

Colete métricas por anúncio, preserve o período da consulta e publique o resultado em sensores. Compare duas coletas e verifique o tratamento de anúncio sem dados.

**Tecnologias:** API Mercado Livre, Node-RED, Home Assistant.

## Verificação funcional

Coletar indicadores de um anúncio de exemplo e conferir a atualização dos sensores.

O arquivo [topologia.json](topologia.json) registra os tipos dos nós e as ligações de cada saída por posição. IDs são locais a esse diagrama. A topologia serve para reconstrução e revisão do fluxo.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `mercadolivre_desempenho.yaml` | input_boolean, input_button, input_text, automation |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/15)
