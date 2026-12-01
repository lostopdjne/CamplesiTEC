# Controlar estoque de acessórios e componentes da impressão 3D

## Funcionamento e integração

Cadastre componentes comprados e sua unidade. Relacione cada produto à quantidade de componentes consumida e registre entradas e baixas. Confira o saldo após produzir duas unidades da mesma composição.

**Tecnologias:** Home Assistant, Jinja, Lovelace.

## Verificação funcional

Registrar uma entrada e uma baixa fictícias e conferir o saldo no painel.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `estoque_acessorios.jinja` | num, faixa, resolver, aplicar, ultimo |
| `view_estoque_acessorios.yaml` | cards |
| `estoque_acessorios.yaml` | input_boolean, input_select, input_text, input_number, script, template, automation |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/8)

## Arquivos e instalação

- [custom_templates/estoque_acessorios.jinja](custom_templates/estoque_acessorios.jinja)
- [dashboards/view_estoque_acessorios.yaml](dashboards/view_estoque_acessorios.yaml)
- [packages/estoque_acessorios.yaml](packages/estoque_acessorios.yaml)

Confira as referências externas nas entidades da sua integração e substitua os IDs de exemplo em todos os arquivos. Copie packages para a pasta de [packages do Home Assistant](https://www.home-assistant.io/docs/configuration/packages/) e macros para custom_templates. Valide a configuração antes de reiniciar. Quando houver YAML de painel, use o editor de cartão para um arquivo com type no nível principal, ou o editor de view para uma página inteira.

O cálculo integrado aos filamentos usa as ações de autenticação e leitura do Spoolman do módulo de estoque de filamentos. Configure essa dependência antes da consulta integrada.
