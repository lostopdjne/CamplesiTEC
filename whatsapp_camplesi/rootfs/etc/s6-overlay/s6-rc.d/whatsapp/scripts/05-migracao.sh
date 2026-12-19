#!/usr/bin/with-contenv bashio
# shellcheck shell=bash
# ============================================================================
# CAMPLESI fork 1.0 (18/12/2026) — importação única da sessão do add-on original
# ----------------------------------------------------------------------------
# Objetivo: trocar o add-on do FaserF por este fork SEM parear de novo as contas.
# Como: lê o backup parcial (local, sem senha) do add-on original em /backup,
# extrai a pasta data/ dele e copia para /data deste add-on (sessões das contas,
# token da API usado pela integração, caches). Roda antes do 00-env.sh.
#
# Proteções:
#  - só roda com a opção importar_sessao ligada;
#  - só roda se /data ainda NÃO tem sessão (auth_info_baileys) — nunca sobrescreve;
#  - grava /data/.camplesi_importado para não repetir;
#  - nunca copia options.json (as opções deste add-on são do Supervisor);
#  - backup criptografado (com senha) não é lido: registra aviso e segue para QR.
# ============================================================================

_camplesi_importar_sessao() {
	local slug_origem backup inner tmp origem n
	if ! bashio::config.true 'importar_sessao'; then
		bashio::log.info "[CAMPLESI] Importação de sessão desligada (importar_sessao: false)."
		return 0
	fi
	if [ -d /data/auth_info_baileys ] || [ -f /data/.camplesi_importado ]; then
		bashio::log.info "[CAMPLESI] Sessão já existe neste add-on; importação não é necessária."
		return 0
	fi

	slug_origem=$(bashio::config 'importar_de_slug')
	[ -z "$slug_origem" ] || [ "$slug_origem" = "null" ] && slug_origem="605cee21_whatsapp"
	inner="${slug_origem}.tar.gz"

	# Backup mais recente (por data do arquivo) que contém o add-on de origem.
	backup=""
	for f in $(ls -1t /backup/*.tar 2>/dev/null); do
		if tar -tf "$f" 2>/dev/null | grep -qx "\(\./\)\?${inner}"; then
			backup="$f"
			break
		fi
	done
	if [ -z "$backup" ]; then
		bashio::log.warning "[CAMPLESI] Nenhum backup em /backup contém ${inner}. Faça um backup parcial do add-on original (sem senha) ou pareie por QR."
		return 0
	fi
	bashio::log.info "[CAMPLESI] Importando sessão de $(basename "$backup") (${inner})..."

	tmp=$(mktemp -d)
	if ! tar -xf "$backup" -C "$tmp" "$inner" 2>/dev/null && ! tar -xf "$backup" -C "$tmp" "./${inner}" 2>/dev/null; then
		bashio::log.warning "[CAMPLESI] Não consegui extrair ${inner} do backup."
		rm -rf "$tmp"
		return 0
	fi
	mkdir -p "$tmp/x"
	if ! tar -xzf "$tmp/${inner}" -C "$tmp/x" 2>/dev/null; then
		bashio::log.warning "[CAMPLESI] O backup parece criptografado (com senha). Crie um backup parcial SEM senha ou pareie por QR."
		rm -rf "$tmp"
		return 0
	fi

	origem="$tmp/x/data"
	[ -d "$origem" ] || origem="$tmp/x/./data"
	if [ ! -d "$origem/auth_info_baileys" ]; then
		bashio::log.warning "[CAMPLESI] O backup não tem data/auth_info_baileys; nada importado."
		rm -rf "$tmp"
		return 0
	fi

	n=0
	for item in "$origem"/* "$origem"/.[!.]*; do
		[ -e "$item" ] || continue
		[ "$(basename "$item")" = "options.json" ] && continue
		cp -a "$item" /data/ && n=$((n + 1))
	done
	date -Iseconds >/data/.camplesi_importado
	echo "$(basename "$backup")" >>/data/.camplesi_importado
	rm -rf "$tmp"
	bashio::log.info "[CAMPLESI] Sessão importada (${n} itens). As contas e o token da API do add-on original foram preservados."
}

_camplesi_importar_sessao
