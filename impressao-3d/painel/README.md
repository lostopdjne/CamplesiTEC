# Dashboard Lovelace para Bambu Lab e Snapmaker U1

Edição comunitária básica para acompanhar uma impressora. Mostra estado em português, nome do arquivo, progresso e temperaturas, com histórico de quatro horas. Usa cartões nativos.

1. Adicione a impressora ao HA por [Bambu Lab](https://github.com/greghesp/ha-bambulab) ou [Moonraker](https://github.com/marcolivierarsenault/moonraker-home-assistant), conforme o equipamento e o firmware. Veja em Ferramentas do desenvolvedor → Estados os cinco sensores que representam estado, arquivo, progresso, bico e mesa.
2. Em [package.yaml](package.yaml), substitua sensor.impressora_estado pela entidade que informa o estado do trabalho. Habilite [packages](https://www.home-assistant.io/docs/configuration/packages/), coloque o arquivo nessa pasta, valide e reinicie. Confira o texto de sensor.painel_3d_estado em Estados.
3. Baixe [lovelace.yaml](lovelace.yaml). Substitua os quatro IDs que começam por sensor.impressora_ pelos respectivos sensores, inclusive nas duas linhas do gráfico. Em Configurações → Painéis, crie um painel vazio. No editor de configuração bruta desse painel, cole o YAML completo.
4. Abra uma impressão e compare arquivo, progresso e temperaturas com o visor. Para o gráfico, permita que o Recorder registre os dois sensores de temperatura. Para outra impressora, duplique a definição de sensor com nome e unique_id próprios e a view com outro path e as entidades correspondentes.

## Funcionamento e integração

Normalize o estado de impressão e reúna progresso, arquivo e temperaturas por equipamento. Confira as dependências de cada cartão antes de duplicar a view.

**Tecnologias:** Bambu Lab, Moonraker, Lovelace.

## Verificação funcional

Entregar o painel com os packages, cartões e mapa de entidades que ele consome.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `dashboard_impressoras_3d.yaml` | views, grid-layout, layout-card, stack-in-card, template-entity-row, fold-entity-row, f, texto, bola |
| `view_central_3d.yaml` | sections, fold-entity-row, template-entity-row, f, texto |
| `view_central_ml.yaml` | sections, fold-entity-row, template-entity-row |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/20)
