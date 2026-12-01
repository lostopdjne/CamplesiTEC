# Organizar produção, etiquetas e prazos de despacho do Mercado Livre

## Funcionamento e integração

Consulte pedidos por conta, agrupe por prazo de despacho e prepare listas de produção e etiquetas. Trate remessas com mais de um item como um pacote. Confira datas relativas e viradas de dia.

**Tecnologias:** API Mercado Livre, Node-RED, PDF, WhatsApp.

## Verificação funcional

Classificar vendas fictícias por data de envio e identificar uma pendência de despacho.

O arquivo [topologia.json](topologia.json) registra os tipos dos nós e as ligações de cada saída por posição. IDs são locais a esse diagrama. A topologia serve para reconstrução e revisão do fluxo.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `mercadolivre_envios.yaml` | input_boolean, input_datetime, input_select, input_number, input_text, input_button, automation |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/16)
