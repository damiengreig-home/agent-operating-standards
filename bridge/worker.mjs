/**
 * Cloudflare Worker: poll upstream main and dispatch only after a revision change.
 * No public HTTP handler. Deployment is a separately authorised owner action.
 */
const UPSTREAM = 'softaworks/agent-toolkit';
const TARGET = 'damiengreig-home/agent-operating-standards';
const KEY = 'softaworks-main-last-dispatched';
const API_HEADERS = {
  Accept: 'application/vnd.github+json',
  'X-GitHub-Api-Version': '2022-11-28',
  'User-Agent': 'aos-softaworks-skill-watcher',
};

export async function checkForChange(env, fetcher = fetch) {
  if (!env.SYNC_STATE || !env.GITHUB_DISPATCH_TOKEN) {
    throw new Error('SYNC_STATE KV binding and GITHUB_DISPATCH_TOKEN are required');
  }
  const response = await fetcher(`https://api.github.com/repos/${UPSTREAM}/commits/main`, {
    headers: API_HEADERS,
  });
  if (!response.ok) throw new Error(`Upstream read failed: HTTP ${response.status}`);
  const data = await response.json();
  const sha = data.sha;
  if (typeof sha !== 'string' || !/^[0-9a-f]{40}$/.test(sha)) {
    throw new Error('GitHub returned an invalid upstream SHA');
  }
  const previous = await env.SYNC_STATE.get(KEY);
  if (!previous) {
    await env.SYNC_STATE.put(KEY, sha);
    console.log(`Initial baseline recorded: ${sha}`);
    return 'baselined';
  }
  if (previous === sha) return 'unchanged';
  const dispatch = await fetcher(`https://api.github.com/repos/${TARGET}/dispatches`, {
    method: 'POST',
    headers: {
      ...API_HEADERS,
      Authorization: `Bearer ${env.GITHUB_DISPATCH_TOKEN}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      event_type: 'softaworks-toolkit-updated',
      client_payload: {
        source_repository: UPSTREAM,
        source_ref: 'refs/heads/main',
        before: previous,
        after: sha,
      },
    }),
  });
  if (dispatch.status !== 204) {
    throw new Error(`GitHub dispatch failed: HTTP ${dispatch.status}`);
  }
  // Persist only after GitHub accepts dispatch. A failed dispatch retries.
  await env.SYNC_STATE.put(KEY, sha);
  console.log(`Dispatched upstream change ${previous} -> ${sha}`);
  return 'dispatched';
}

export default {
  async scheduled(_controller, env, ctx) {
    ctx.waitUntil(checkForChange(env));
  },
};
