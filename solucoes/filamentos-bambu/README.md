# Associar rolos Spoolman aos slots AMS da Bambu Lab e contabilizar consumo

## Funcionamento e integração

Associe cada bandeja a um carretel, sincronize material e cor e vincule o consumo do trabalho ao rolo usado. Os perfis de fatiamento complementam o mapeamento. Teste troca de slot e trabalho com dois materiais.

**Tecnologias:** Spoolman, Bambu Lab, AMS, Jinja, Bambu Studio.

## Verificação funcional

Mapear os slots e comprovar a atualização do rolo correto com uma impressão de exemplo.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `filamentos_bambu.jinja` | filamento_estado, filamento_icone, filamento_atributos, _indice_ativo, filamento_ativo_estado, filamento_ativo_icone, filamento_ativo_atributos |
| `filamentos_bambu_perfis.jinja` | familia_studio, perfil_studio |
| `filamentos_bambu_consumo.yaml` | input_number, input_datetime, input_boolean, template, automation, input_text, rest_command |
| `filamentos_bambu_sincronizacao.yaml` | automation, input_text, script |
| `filamentos_spoolman_temperaturas.yaml` | rest_command, script |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/10)
