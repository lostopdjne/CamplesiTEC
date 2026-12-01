# Relatórios 3D — ocupação e produtividade das impressoras


**Package:** `packages/relatorios.yaml` (v3.0 — 15/11/2026) — nome do arquivo como está no HA.
**Dashboard:** `dashboards/dashboard_relatorios_3d.yaml` (título "Relatórios 3D"; views Principal, Gráficos e Detalhado).

## O que faz

Mede **quanto tempo cada impressora passou em cada estado** e **quantos trabalhos terminaram**, para a frota e por impressora (IMP01–IMP05), sem criar automações, scripts, comandos nem notificações.

### Estados (mutuamente exclusivos)
`imprimindo`, `preparando`, `pausada`, `ociosa`, `erro`, `offline`, `sem_dados`.

- **Ocupação** = imprimindo ÷ tempo classificado (inclui offline, exclui `sem_dados`). A ocupação da **frota** é ponderada pelos segundos conhecidos de cada máquina, não é média simples.
- **Meta de impressão** editável (`input_number.r3d_meta_imprimindo`); a meta de ociosidade é derivada (100 − meta).

### Períodos
Últimas **24 h** (janela móvel, v3.0), **dia**, **semana** (começa na segunda), **mês** e **acumulado** (desde a instalação). O filtro `input_select.r3d_periodo` e a escolha de equipamento `input_select.r3d_equipamento` (Frota/Imp01…Imp05) são compartilhados entre abas e dispositivos.

### Contagens
Concluídas, falhas/interrupções, canceladas explícitas, ocorrências de erro (episódios `off→on` do HMS/erro) e término não identificado (ociosa por 120 s após trabalho aberto). `idle`/`stop` ou 100% de progresso nunca são tratados como conclusão ou cancelamento.

## Como funciona

- Cinco sensores template com gatilho — `sensor.r3d_imp01_controle` … `r3d_imp05_controle` — mantêm um "livro de registros" restaurável por impressora; atualizam a cada minuto e a cada mudança das fontes.
- Sensores derivados por impressora: totais por estado e contagens (`r3d_impNN_<estado>_total`, `r3d_impNN_concluidas_total` etc., `state_class: total_increasing`), ocupação hoje/semana/mês/acumulado/24 h/período.
- Tempos das 24 h: **35 sensores `history_stats`** sobre `r3d_impNN_controle` (dependem do Recorder; retenção padrão de 10 dias basta). Contagens das 24 h usam a lista `eventos24` no próprio livro e ficam completas 24 h após a atualização.
- Sensores da frota: `r3d_frota_*` (período, dia, semana, mês, total, 24 h) e `sensor.r3d_meta_ocioso`.
- Intervalos do HA maiores que 90 s e reinícios entram como `sem_dados` (não prolongam estado anterior).

## Fontes

Bambu A1 (IMP01–IMP04): `sensor.impNN_a1_print_status`, `binary_sensor.*_online`, `*_hms_errors`. Snapmaker U1 (IMP05): `sensor.imp05_print_state`, `binary_sensor.imp05_printing/_paused`, etc.

## Dashboard — dependências (HACS)

- **ApexCharts Card**
- **History Explorer Card** (v2)
- Cards nativos: conditional, statistics-graph, entities, tile, markdown.

- **Principal:** gráficos de pizza da distribuição do tempo (Últimas 24 h, Semanal, Mensal e Acumulado) para a frota e para cada impressora, exibidos conforme o período/equipamento escolhidos, mais tiles e a linha do tempo (History Explorer).
- **Gráficos:** evolução dos acumuladores (`statistics-graph`) e linha do tempo, conforme o período escolhido.
- **Detalhado:** um bloco por impressora (Imp01–Imp04 Bambu A1 e Imp05 Snapmaker U1) com os valores do período e os critérios de contagem.

## Observações

- **Não renomear** os `entity_id` `r3d_*` nem apagar os sensores (perde o restore state): dashboard e sensores se referenciam.
- Para os gráficos, os sensores numéricos `r3d_*_total` não podem estar excluídos do Recorder.
- Impressões inteiras ocorridas com o HA offline não são recuperáveis; resultados vistos após o retorno entram no período em que foram observados.
- Não substitui os packages de filamento, consumo ou controle.

## Instalação

1. Integre as impressoras e confira em Ferramentas do desenvolvedor → Estados quais entidades fornecem os estados de trabalho. Projetos de referência: [Bambu Lab](https://github.com/greghesp/ha-bambulab) e [Moonraker](https://github.com/marcolivierarsenault/moonraker-home-assistant).
2. Abra [o package](packages/relatorios.yaml). Para cada A1, substitua em todo o arquivo as três entradas por impressora (estado, online e HMS). Para a U1, mapeie estado, online, erro, imprimindo e pausada. Use os estados brutos da integração. Os IDs começam com imp01 até imp05 e são exemplos. Preserve os identificadores derivados r3d. Esta edição contempla quatro A1 e uma U1.
3. Habilite [packages](https://www.home-assistant.io/docs/configuration/packages/) e copie o arquivo para a pasta de packages. Valide a configuração, reinicie e confira sensor.r3d_imp01_controle em Estados. Mantenha o Recorder ativo para as entidades r3d.
4. Instale [ApexCharts Card](https://github.com/RomRider/apexcharts-card) e [History Explorer Card v2](https://github.com/christoftaylor/history-explorer-card-v2). Crie um painel vazio, abra o editor de configuração bruta e cole [o YAML completo](dashboards/dashboard_relatorios_3d.yaml).
5. Durante uma impressão, confira se o equipamento muda para imprimindo, se a linha do tempo acompanha a mudança e se o contador de horas avança. Se um cartão personalizado não carregar, confira seu recurso de frontend e atualize o navegador.

## Funcionamento e integração

Acumule tempo por estado e impressora, excluindo intervalos sem dados do denominador. Compare a ocupação ponderada da frota com os tempos individuais.

**Tecnologias:** Recorder, history_stats, ApexCharts Card, History Explorer Card.

## Verificação funcional

Comparar horas produzindo, ociosidade e ocorrências por equipamento e na frota.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `dashboard_relatorios_3d.yaml` | views, history-explorer-card, apexcharts-card, tempo |
| `relatorios.yaml` | input_select, template, sensor, input_number |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/22)
