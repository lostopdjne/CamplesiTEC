# WhatsApp Gateway CAMPLESI — fork 1.1 (`2.3.1-camplesi1.1`)

Fork do add-on **WhatsApp Gateway** do FaserF ([FaserF/hassio-addons](https://github.com/FaserF/hassio-addons), pasta `whatsapp/`, licença MIT — cópia em `LICENSE_FaserF_MIT`), mantido no HA 205 enquanto a correção não sai na versão oficial.

| Item | Valor |
|---|---|
| Base | FaserF `whatsapp` **2.3.1**, commit `217841a` de FaserF/hassio-addons (18/12/2026) |
| Versão do fork | `2.3.1-camplesi1.1` (1.0 em 19/12/2026 não compilava no Pi; 1.1 corrige o build) |
| Slug | `whatsapp_camplesi` |
| Repositório de add-ons | `https://github.com/lostopdjne/CamplesiTEC#addon-whatsapp` (branch pública `addon-whatsapp`) |
| Integração | a mesma do FaserF (`custom_components/whatsapp`), instalada/atualizada pelo próprio add-on — **nenhum fluxo muda** |
| Porta | 8066 (a mesma do original): **os dois add-ons não podem rodar ao mesmo tempo** |
| Build | local no Raspberry Pi (sem imagem pronta); a 1ª instalação leva vários minutos |

## O que mudou em relação ao original

Só quatro pontos. O resto é idêntico ao 2.3.1.

1. **`/mark_as_read` corrigido** (`app/src/routes/api/contacts.js`) — [FaserF/hassio-addons#1571](https://github.com/FaserF/hassio-addons/issues/1571):
   - com `messageId`: usa a chave completa guardada no `messageStore` (que tem o `participant`, o autor da mensagem). Em grupo, o WhatsApp exige o autor no recibo de leitura; o original mandava só `{ remoteJid, id }` e o recibo era ignorado;
   - mensagem fora do `messageStore` (mais de 7 dias ou mais de 5000 mensagens): monta a chave e aceita `participant` opcional no corpo;
   - sem `messageId`: marca o chat inteiro como lido (`chatModify({ markRead: true })`), espelhando `/mark_as_unread`. O original enviava um ID vazio, sem efeito;
   - a resposta agora informa `mode` (`stored_key`, `participant`, `bare_key` ou `chat`).
   Efeito: o ramo de leitura do fluxo Ofertas 3D V16.1 passa a funcionar sem mudança. A leitura automática da integração também passa a valer em grupo, porque ela usa a mesma rota.
2. **Importação única da sessão** (`rootfs/.../scripts/05-migracao.sh` + opções `importar_sessao` e `importar_de_slug` + `map: backup:ro`): na 1ª partida, se este add-on ainda não tem sessão, copia a pasta `data/` do backup parcial **sem senha** do add-on original (`605cee21_whatsapp`): as duas contas, o token da API que a integração usa e os caches. Nunca sobrescreve uma sessão existente, não copia `options.json` e grava `/data/.camplesi_importado`. Backup com senha não é lido: o log avisa e o pareamento passa a ser por QR.
3. **Opções padrão iguais às do HA 205**: `mask_sensitive_data: true` e `admin_notifications_enabled: false`. Nome, slug, versão e painel identificam o fork; não há `image:`, então o build é local.

4. **Build local** (1.1): a interface web usa uma UI compartilhada que, no repositório do FaserF, fica fora da pasta do add-on (`.shared/addon_ui`) e não vai junto num add-on local. Ela foi copiada para `web/shared_ui/` (MIT, `LICENSE_FaserF_MIT`), e `vite.config.ts`, `tsconfig.json` e `src/styles/whatsapp-theme.css` apontam para ela.

Teste automatizado: `app/tests/test-mark-as-read-camplesi.js` (5 cenários, sessão falsa). Passou no fork; falha no código original, como esperado. Na 1.1 também foram reproduzidos fora do Pi os passos de build do Dockerfile (`npm install` + `tsc -b && vite build` da interface; `npm install` + `patch-baileys` do app) e o app subiu respondendo em `/health`. O build dentro do Supervisor do Pi não foi reproduzido aqui.

## Instalação e troca

O add-on original continua no ar até o passo 3, então o WhatsApp fica parado só durante os passos 3 a 5 (poucos minutos).

1. **Adicionar o repositório.** Configurações → Apps → **Loja de apps** → ⋮ → **Repositórios** → cole `https://github.com/lostopdjne/CamplesiTEC#addon-whatsapp` → **Adicionar**. Feche e recarregue a loja: aparece **CAMPLESI — Home Assistant Apps** com **WhatsApp Gateway CAMPLESI**.
2. **Instalar, sem iniciar.** Abra o add-on → **Instalar**. O build é feito no próprio aparelho e leva vários minutos. Não inicie ainda.
3. **Parar o original.** WhatsApp Gateway → **Parar**, e desligar **Iniciar na inicialização** e **Watchdog**. Não desinstale: ele é o rollback. Parar antes do backup garante que a sessão copiada é a última.
4. **Backup parcial do original, sem senha.** No add-on **Terminal & SSH**:
   ```bash
   ha backups new --name "whatsapp-migracao" --app 605cee21_whatsapp
   ```
   O backup fica em `/backup`. Sem `--password`, sai sem criptografia, que é o formato que a importação lê.
5. **Iniciar o novo.** Na aba Configuração, confira `importar_sessao: true` (e `ui_auth_mode`/`ui_auth_password`, se o painel do original usava senha). **Iniciar**, e ligar **Iniciar na inicialização** + **Watchdog**. No log, procure `[CAMPLESI] Sessão importada` e as contas conectadas.
6. **Integração:** as entradas da integração WhatsApp devem voltar sozinhas, porque o endereço (`localhost:8066`) e o token são os mesmos. Se alguma pedir reconfiguração, use o token mostrado no painel do add-on novo.
7. **Teste:** mande uma mensagem num grupo e veja no celular se ela fica lida.

Atualizações do fork chegam pela própria loja, quando a versão em `config.yaml` sobe.

Se o log mostrar `backup parece criptografado` ou `Nenhum backup`, o add-on sobe sem sessão. Pareie as duas contas pelo QR no painel e depois reconfigure as duas entradas da integração com o token novo.

## Rollback

1. Parar o **WhatsApp Gateway CAMPLESI** e desligar o início automático.
2. Ligar e iniciar o **WhatsApp Gateway** original.

O original volta com a sessão do momento da troca. Como o WhatsApp avança as chaves de criptografia a cada mensagem, pode ser preciso parear de novo se o fork tiver rodado por muito tempo.

## Quando o FaserF corrigir

Quando sair uma versão oficial com a correção da #1571, volte ao original (rollback acima, atualizando-o antes) e desinstale o fork. Para trazer outra versão do FaserF para o fork: copiar a pasta `whatsapp/` nova sobre esta, reaplicar os três pontos acima, subir `version` para `<nova>-camplesi1.0` e rodar o teste.
