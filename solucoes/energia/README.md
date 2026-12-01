# Coordenar pausa e retomada de impressoras após queda de energia

## Funcionamento e integração

Detecte a mudança de fornecimento e registre quais máquinas estavam trabalhando. Controle as fases de pausa e recuperação e escalone a retomada. Exercite a sequência com sensores e serviços simulados.

**Tecnologias:** Home Assistant, sensores de energia, scripts de impressora.

## Verificação funcional

Demonstrar a sequência com entidades simuladas e verificar se a retomada respeita o estado anterior.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `energia_gestao.yaml` | input_boolean, input_select, input_datetime, script, automation |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/7)

## Arquivos e instalação

- [packages/energia_gestao.yaml](packages/energia_gestao.yaml)

Confira as referências externas nas entidades da sua integração e substitua os IDs de exemplo em todos os arquivos. Copie packages para a pasta de [packages do Home Assistant](https://www.home-assistant.io/docs/configuration/packages/) e macros para custom_templates. Valide a configuração antes de reiniciar. Quando houver YAML de painel, use o editor de cartão para um arquivo com type no nível principal, ou o editor de view para uma página inteira.

Configure primeiro os scripts de controle e notificação e mapeie a origem de presença de energia. Valide com entidades simuladas antes de habilitar as automações.
