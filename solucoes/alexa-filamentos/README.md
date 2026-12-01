# Registrar a troca de carretel no Spoolman por voz com Alexa

## Funcionamento e integração

Modele a frase em português com slots para impressora, posição e carretel. O handler valida os números, chama o script de associação e devolve confirmação de voz. Confira o rolo no Spoolman após repetir a mesma solicitação.

**Tecnologias:** Alexa Skills Kit, AWS Lambda, Spoolman, Home Assistant.

## Verificação funcional

Reconhecer número do rolo, impressora e slot em português e confirmar a associação.

## Componentes da implementação de origem

| Arquivo lógico | Componentes |
|---|---|
| `alexa_filamentos_v1_0.yaml` | rest_command, script |

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/2)
