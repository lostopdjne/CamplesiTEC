# Widget Android de impressão 3D

Mostra status, arquivo, previsão e temperaturas. Uma pausa comum fica amarela. A falta de filamento durante a pausa fica vermelha quando a integração informa o motivo.

1. Conecte o [aplicativo Android](https://companion.home-assistant.io/docs/integrations/android-widgets/) ao HA. Configure [Bambu Lab](https://github.com/greghesp/ha-bambulab) ou [Moonraker](https://github.com/marcolivierarsenault/moonraker-home-assistant).
2. Abra [widget.jinja](widget.jinja). O exemplo percorre quatro A1 e uma U1. Ajuste o intervalo do laço, a condição u1 e o total no cabeçalho para os equipamentos presentes. Em Ferramentas do desenvolvedor → Estados, localize suas entidades.

| Entrada | Uso |
|---|---|
| print_status / print_state | Estado da A1 / U1 |
| current_stage | Motivo da pausa da A1 |
| print_progress, gcode_filename / filename | Progresso e arquivo |
| remaining_time / time_remaining, end_time | Tempo restante e previsão |
| nozzle_temperature, bed_temperature | Temperaturas |
| active_tool, e0_filament a e3_filament | Ferramenta ativa e falta de filamento na U1. Confira se ligado significa falta no seu sensor. |
| sensor.impNN_erro_descricao | Diagnóstico opcional. O estado descreve a ocorrência e o atributo ativo indica se ela continua presente. |

3. Cole o template em Ferramentas do desenvolvedor → Modelo. Compare o progresso e o arquivo com a impressora. Na tela inicial do Android, escolha Widgets → Home Assistant → Template e cole o conteúdo. Habilite HTML se essa opção estiver disponível.
4. Verifique o widget durante uma pausa. Se o motivo de uma pausa por filamento ficar ausente, confira a ferramenta ativa, o sensor do slot e a etapa da impressão no momento da ocorrência.

## Funcionamento e integração

Renderize o estado resumido no widget e inclua o motivo quando houver falha. Teste pausa manual e falta de filamento na ferramenta ativa.

**Tecnologias:** Home Assistant Companion, Android, Jinja.

## Verificação funcional

Exibir a diferença entre pausa comum, filamento esgotado e falha em espaço compacto.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `dashboard_impressoras_3d.yaml` | views, grid-layout, layout-card, stack-in-card, template-entity-row, fold-entity-row, f, texto, bola |
| `view_central_3d.yaml` | sections, fold-entity-row, template-entity-row, f, texto |
| `view_central_ml.yaml` | sections, fold-entity-row, template-entity-row |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/21)
