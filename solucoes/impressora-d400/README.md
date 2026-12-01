# Imprimir etiquetas PDF por Bluetooth na D400 com Home Assistant

## Funcionamento e integração

Receba a etiqueta PDF, converta para a largura da mídia e envie à impressora Bluetooth. Valide escala, contraste e leitura do código com uma etiqueta fictícia.

**Tecnologias:** D400, Bluetooth, Python, add-on Home Assistant, PDF.

## Verificação funcional

Enviar uma etiqueta fictícia e confirmar orientação, dimensões e legibilidade.

[Acompanhar a solução no GitHub](https://github.com/lostopdjne/CamplesiTEC/issues/14)

## Instalar no HA OS (aarch64)

Copie a pasta [impressora_d400](addon/impressora_d400) para a pasta de apps locais do Supervisor. Recarregue a loja de apps locais e instale **Impressora D400**. Nas opções, substitua o MAC zerado pelo endereço Bluetooth da sua impressora, defina o token de sua instalação e ajuste largura, altura e intervalo das etiquetas. Inicie o app e confira os logs antes de enviar uma página de teste. As opções de mídia padrão são 100 × 150 mm.
