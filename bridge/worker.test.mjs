import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { checkForChange } from './worker.mjs';
const A = 'a'.repeat(40);
const B = 'b'.repeat(40);

function fixture(initial, upstream) {
  const state = new Map(initial ? [['softaworks-main-last-dispatched', initial]] : []);
  const calls = [];
  const env = {
    SYNC_STATE: {
      get: async key => state.get(key) ?? null,
      put: async (key, value) => state.set(key, value),
    },
    GITHUB_DISPATCH_TOKEN: 'dummy-test-token',
  };
  const fetcher = async (url, options) => {
    calls.push({ url, options });
    if (url.endsWith('/commits/main')) {
      return { ok: true, status: 200, json: async () => ({ sha: upstream }) };
    }
    return { ok: true, status: 204 };
  };
  return { env, calls, state, fetcher };
}

test('first observation only baselines', async () => {
  const f = fixture(null, A);
  assert.equal(await checkForChange(f.env, f.fetcher), 'baselined');
  assert.equal(f.calls.length, 1);
  assert.equal(f.state.get('softaworks-main-last-dispatched'), A);
});
test('same SHA does not dispatch', async () => {
  const f = fixture(A, A);
  assert.equal(await checkForChange(f.env, f.fetcher), 'unchanged');
  assert.equal(f.calls.length, 1);
});
test('new SHA dispatches once and persists', async () => {
  const f = fixture(A, B);
  assert.equal(await checkForChange(f.env, f.fetcher), 'dispatched');
  assert.equal(f.calls.length, 2);
  const body = JSON.parse(f.calls[1].options.body);
  assert.equal(body.client_payload.after, B);
  assert.equal(body.client_payload.source_repository, 'softaworks/agent-toolkit');
  assert.equal(f.state.get('softaworks-main-last-dispatched'), B);
});
test('failed dispatch leaves checkpoint for retry', async () => {
  const f = fixture(A, B);
  const failing = async (url, opt) => {
    const result = await f.fetcher(url, opt);
    if (url.endsWith('/dispatches')) return { status: 403 };
    return result;
  };
  await assert.rejects(checkForChange(f.env, failing), /403/);
  assert.equal(f.state.get('softaworks-main-last-dispatched'), A);
});

test('external watcher is scheduled daily, not every fifteen minutes', () => {
  const wrangler = readFileSync(new URL('./wrangler.toml', import.meta.url), 'utf8');
  assert.match(wrangler, /^crons\s*=\s*\["0 0 \* \* \*"]\s*$/m);
});
