# Dashboard Lovelace para Bambu Lab e Snapmaker U1

Edição comunitária básica para acompanhar uma impressora. Mostra estado em português, nome do arquivo, progresso e temperaturas, com histórico de quatro horas. Usa cartões nativos.

1. Adicione a impressora ao HA por [Bambu Lab](https://github.com/greghesp/ha-bambulab) ou [Moonraker](https://github.com/marcolivierarsenault/moonraker-home-assistant), conforme o equipamento e o firmware. Veja em Ferramentas do desenvolvedor → Estados os cinco sensores que representam estado, arquivo, progresso, bico e mesa.
2. Em [package.yaml](package.yaml), substitua sensor.impressora_estado pela entidade que informa o estado do trabalho. Habilite [packages](https://www.home-assistant.io/docs/configuration/packages/), coloque o arquivo nessa pasta, valide e reinicie. Confira o texto de sensor.painel_3d_estado em Estados.
3. Baixe [lovelace.yaml](lovelace.yaml). Substitua os quatro IDs que começam por sensor.impressora_ pelos respectivos sensores, inclusive nas duas linhas do gráfico. Em Configurações → Painéis, crie um painel vazio. No editor de configuração bruta desse painel, cole o YAML completo.
4. Abra uma impressão e compare arquivo, progresso e temperaturas com o visor. Para o gráfico, permita que o Recorder registre os dois sensores de temperatura. Para outra impressora, duplique a definição de sensor com nome e unique_id próprios e a view com outro path e as entidades correspondentes.
