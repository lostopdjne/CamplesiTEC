// CAMPLESI fork 1.0 — teste da rota /mark_as_read (correção de FaserF/hassio-addons#1571).
// Executar: DATA_DIR=/tmp/wa-test-data node tests/test-mark-as-read-camplesi.js
// Usa uma sessão falsa (sem conexão real ao WhatsApp) e captura o que seria enviado ao Baileys.
import assert from 'node:assert/strict';
import fs from 'node:fs';

process.env.DATA_DIR = process.env.DATA_DIR || '/tmp/wa-test-data';
fs.mkdirSync(process.env.DATA_DIR, { recursive: true });

const { registerContactRoutes } = await import('../src/routes/api/contacts.js');
const { getSession } = await import('../src/session.js');

const routes = {};
const fakeApp = {
  get: (p, ...h) => (routes[`GET ${p}`] = h),
  post: (p, ...h) => (routes[`POST ${p}`] = h),
  put: (p, ...h) => (routes[`PUT ${p}`] = h),
  delete: (p, ...h) => (routes[`DELETE ${p}`] = h),
  patch: (p, ...h) => (routes[`PATCH ${p}`] = h),
  use: () => {},
};
registerContactRoutes(fakeApp);
const handler = routes['POST /mark_as_read'].at(-1); // pula o authMiddleware

const session = getSession('default');
const calls = [];
session.isConnected = true;
session.sock = {
  ws: { isClosed: false },
  readMessages: async (keys) => calls.push({ fn: 'readMessages', keys }),
  chatModify: async (mod, jid) => calls.push({ fn: 'chatModify', mod, jid }),
};

const GROUP = '120000000000000001@g.us';
const AUTHOR = '111111111111111:19@lid';
session.messageStore.set('MSGGROUP1', {
  key: { remoteJid: GROUP, fromMe: false, id: 'MSGGROUP1', participant: AUTHOR },
  messageTimestamp: 1797598500,
});

async function call(body) {
  // asyncHandler não devolve a Promise: espera o res.json() ser chamado.
  return new Promise((resolve, reject) => {
    let status = 200;
    const res = {
      headersSent: false,
      status(c) {
        status = c;
        return this;
      },
      json(j) {
        this.headersSent = true;
        resolve({ status, json: j });
        return this;
      },
    };
    handler({ method: 'POST', path: '/mark_as_read', body, query: {}, headers: {} }, res, reject);
    setTimeout(() => reject(new Error('timeout sem resposta')), 5000);
  });
}

// 1) Mensagem de grupo conhecida: usa a chave guardada, com participant
calls.length = 0;
let r = await call({ number: GROUP, messageId: 'MSGGROUP1' });
assert.equal(r.status, 200);
assert.equal(r.json.mode, 'stored_key');
assert.equal(calls[0].fn, 'readMessages');
assert.equal(calls[0].keys[0].participant, AUTHOR);
assert.equal(calls[0].keys[0].remoteJid, GROUP);

// 2) Mensagem desconhecida com participant explícito
calls.length = 0;
r = await call({ number: GROUP, messageId: 'OUTRA', participant: AUTHOR });
assert.equal(r.json.mode, 'participant');
assert.equal(calls[0].keys[0].participant, AUTHOR);

// 3) Conversa direta desconhecida: chave simples (comportamento original)
calls.length = 0;
r = await call({ number: '5500000000000@s.whatsapp.net', messageId: 'DIRETA' });
assert.equal(r.json.mode, 'bare_key');
assert.equal(calls[0].keys[0].participant, undefined);

// 4) Sem messageId: marca o chat inteiro via chatModify
calls.length = 0;
r = await call({ number: GROUP });
assert.equal(r.json.mode, 'chat');
assert.equal(calls[0].fn, 'chatModify');
assert.equal(calls[0].mod.markRead, true);
assert.equal(calls[0].mod.lastMessages[0].key.id, 'MSGGROUP1');

// 5) Sem messageId e chat sem mensagens conhecidas: 404, nada enviado
calls.length = 0;
r = await call({ number: '120000000000000999@g.us' });
assert.equal(r.status, 404);
assert.equal(calls.length, 0);

console.log('OK — mark_as_read CAMPLESI: 5 cenários passaram');
process.exit(0);
