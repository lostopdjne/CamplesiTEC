# CAMPLESI — Home Assistant Apps

Repositório de add-ons (apps) do Home Assistant mantido por Anderson Camplesi.

| App | Versão | O que é |
|---|---|---|
| [WhatsApp Gateway CAMPLESI](whatsapp_camplesi/CAMPLESI.md) | `2.3.1-camplesi1.1` | Fork do [WhatsApp Gateway do FaserF](https://github.com/FaserF/hassio-addons/tree/master/whatsapp) 2.3.1 (MIT) com `whatsapp.mark_as_read` corrigido para **grupos** ([FaserF/hassio-addons#1571](https://github.com/FaserF/hassio-addons/issues/1571)). Usa a mesma integração [FaserF/ha-whatsapp](https://github.com/FaserF/ha-whatsapp). |

## Instalação

Configurações → Apps → Loja de apps → ⋮ → **Repositórios** → adicione:

```
https://github.com/lostopdjne/CamplesiTEC#addon-whatsapp
```

O add-on não tem imagem pronta: o build é feito no próprio aparelho (aarch64 ou amd64) e leva alguns minutos. Ele usa a porta 8066, a mesma do original, então **não rode os dois ao mesmo tempo**. Troca, migração da sessão e rollback: [`whatsapp_camplesi/CAMPLESI.md`](whatsapp_camplesi/CAMPLESI.md).

## Créditos e licença

Todo o código do gateway é de **Fabian Seitz (FaserF)**, sob licença MIT ([`whatsapp_camplesi/LICENSE_FaserF_MIT`](whatsapp_camplesi/LICENSE_FaserF_MIT)). As mudanças deste fork estão descritas em [`CAMPLESI.md`](whatsapp_camplesi/CAMPLESI.md) e no [`CHANGELOG.md`](whatsapp_camplesi/CHANGELOG.md). Quando a correção sair na versão oficial, a recomendação é voltar para o add-on do FaserF.
