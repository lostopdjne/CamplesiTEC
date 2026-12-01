# Monitorar uma instalação remota de Home Assistant via Tailscale

## Funcionamento e integração

A instalação de suporte consulta a API da instalação atendida via rede privada. Mapeie indicadores de disponibilidade e recursos. Simule perda de conexão e confira o estado indisponível. Módulo histórico removido da instalação pessoal.

**Tecnologias:** Tailscale, REST, Home Assistant.

## Verificação funcional

Consultar indicadores de uma instalação de demonstração mediante autenticação e exibir disponibilidade. Referência histórica de suporte remoto.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `suporte_vmware.yaml` | rest, rest_command, script |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/26)
