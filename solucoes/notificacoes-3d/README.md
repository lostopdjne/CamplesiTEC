# Escolher quais alertas de impressão 3D cada celular recebe

## Funcionamento e integração

Cadastre preferências por destinatário e categoria. Ao receber o evento da impressora, determine os celulares elegíveis e encaminhe o aviso. Teste duas preferências opostas para o mesmo evento.

**Tecnologias:** Home Assistant Companion, notificações móveis, YAML.

## Verificação funcional

Ativar um tipo de aviso para um destinatário e confirmar que a preferência é respeitada.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `notificacoes_3d.yaml` | input_boolean, input_text, script, automation |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/18)

## Arquivos e instalação

- [packages/notificacoes_3d.yaml](packages/notificacoes_3d.yaml)

Confira as referências externas nas entidades da sua integração e substitua os IDs de exemplo em todos os arquivos. Copie packages para a pasta de [packages do Home Assistant](https://www.home-assistant.io/docs/configuration/packages/) e macros para custom_templates. Valide a configuração antes de reiniciar. Quando houver YAML de painel, use o editor de cartão para um arquivo com type no nível principal, ou o editor de view para uma página inteira.

Mapeie os dois serviços notify.mobile_app_operador_N para os dispositivos cadastrados no Companion App. Teste cada categoria separadamente.
