# Prever a reposição de filamentos por consumo, cor e prazo de entrega

## Funcionamento e integração

Agrupe rolos equivalentes por produto, variação e cor. Estime consumo durante o prazo de entrega usando uma janela de mesmo tamanho. Compare saldo atual, previsão na entrega e mínimos do grupo.

**Tecnologias:** Spoolman, Jinja, Lovelace.

## Verificação funcional

Agrupar rolos equivalentes e demonstrar como o prazo altera a recomendação de compra.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `estoque_filamentos.jinja` | normalizar, cor_hex, cores_nome, classificar, calcular |
| `estoque_filamentos_compras.jinja` | preparar, transito, abertos, pagina, projetar, rolos, linha_comprar, bloco_coberto, rodape_pedidos, mensagem, mensagem_compacta |
| `view_estoque.yaml` | cards, fold-entity-row, bola |
| `view_estoque_filamentos.yaml` | cards, fold-entity-row, bola |
| `estoque_filamentos.yaml` | input_boolean, input_number, input_select, input_datetime, input_button, rest_command, script, template, automation |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/9)
