# Evitar vibração entre impressoras Bambu A1 durante a preparação

## Funcionamento e integração

Associe pares de impressoras da mesma bancada. Reserve o par durante a preparação na camada zero e registre quem foi pausado pela automação. Libere ao entrar na primeira camada, verificando se surgiu erro durante a pausa.

**Tecnologias:** Bambu Lab, automações YAML, Lovelace.

## Verificação funcional

Simular duas vizinhas iniciando juntas e comprovar que apenas a pausa causada pela automação permite retomada automática.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `antivibracao_card.yaml` | cards, texto |
| `antivibracao.yaml` | input_boolean, input_select, input_datetime, script, automation |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/3)

## Arquivos e instalação

- [dashboards/antivibracao_card.yaml](dashboards/antivibracao_card.yaml)
- [packages/antivibracao.yaml](packages/antivibracao.yaml)

Confira as referências externas nas entidades da sua integração e substitua os IDs de exemplo em todos os arquivos. Copie packages para a pasta de [packages do Home Assistant](https://www.home-assistant.io/docs/configuration/packages/) e macros para custom_templates. Valide a configuração antes de reiniciar. Quando houver YAML de painel, use o editor de cartão para um arquivo com type no nível principal, ou o editor de view para uma página inteira.

Configure os controles de pausa e retomada, os avisos e o estado de energia antes de habilitar o intertravamento. Confira o pareamento de máquinas em bancada.
