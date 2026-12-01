# Pausar, continuar e diagnosticar falhas em impressoras 3D

## Funcionamento e integração

Converta os estados e os diagnósticos HMS ou Moonraker em um texto por máquina. Separe os scripts de pausa, continuação e cancelamento por integração. Confira as entidades e o estado da máquina antes de comandá-la.

**Tecnologias:** Bambu Lab, Moonraker, scripts YAML.

## Verificação funcional

Mapear ações por fabricante e distinguir pausa manual, falta de filamento e erro.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `impressoras_3d_alertas_controles.yaml` | template, script, rest_command |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/4)

## Arquivos e instalação

- [packages/impressoras_3d_alertas_controles.yaml](packages/impressoras_3d_alertas_controles.yaml)

Confira as referências externas nas entidades da sua integração e substitua os IDs de exemplo em todos os arquivos. Copie packages para a pasta de [packages do Home Assistant](https://www.home-assistant.io/docs/configuration/packages/) e macros para custom_templates. Valide a configuração antes de reiniciar. Quando houver YAML de painel, use o editor de cartão para um arquivo com type no nível principal, ou o editor de view para uma página inteira.

Em secrets.yaml, configure moonraker_url_resume, moonraker_url_pause e moonraker_url_cancel com a URL completa de cada ação Moonraker. Confira os atalhos das A1 e associe cada máquina antes de habilitar comandos.
