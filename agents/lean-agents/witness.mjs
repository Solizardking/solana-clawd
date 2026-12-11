import { createHash } from 'node:crypto';

// Offline commitment format only. Never authorizes execution or claims
// that a proof was checked, an action ran, or a receipt reached a chain.
const ACTION_FIELDS = ['agent_id', 'action_id', 'nonce', 'expires_at', 'kind',
  'scope_digest', 'parameters_digest', 'policy_digest', 'input_digest', 'spec_digest'];
const RECEIPT_FIELDS = ['action_digest', 'outcome', 'result_digest'];
const HEX = /^[0-9a-f]{64}$/;
const ID = /^[a-zA-Z0-9_-]{1,128}$/;

function exactFields(record, fields) {
  if (!record || Object.getPrototypeOf(record) !== Object.prototype ||
      Object.keys(record).length !== fields.length ||
      fields.some(k => !Object.hasOwn(record, k))) {
    throw new TypeError('unexpected or missing fields');
  }
}

function digest(value) {
  if (typeof value !== 'string' || !HEX.test(value)) throw new TypeError('invalid digest');
  return value;
}

function id(value) {
  if (typeof value !== 'string' || !ID.test(value)) throw new TypeError('invalid identifier');
  return value;
}

function commit(domain, values) {
  return createHash('sha256').update(domain + '\n', 'ascii')
    .update(JSON.stringify(values), 'utf8').digest('hex');
}

export function actionDigest(intent) {
  exactFields(intent, ACTION_FIELDS);
  for (const k of ['agent_id', 'action_id', 'nonce']) id(intent[k]);
  if (!Number.isSafeInteger(intent.expires_at) || intent.expires_at <= 0) {
    throw new TypeError('expiry must be positive integer Unix seconds');
  }
  if (!['paper_trade', 'sandbox_code'].includes(intent.kind)) throw new TypeError('unsupported action');
  for (const k of ACTION_FIELDS.filter(k => k.endsWith('_digest'))) digest(intent[k]);
  return commit('clawd.lean.action.v1', ACTION_FIELDS.map(k => intent[k]));
}

export function makeOfflineReceipt(intent, observation) {
  exactFields(observation, RECEIPT_FIELDS);
  const action = actionDigest(intent);
  if (digest(observation.action_digest) !== action) throw new TypeError('action mismatch');
  if (!['denied', 'simulated', 'failed', 'unknown'].includes(observation.outcome)) {
    throw new TypeError('unsupported offline outcome');
  }
  digest(observation.result_digest);
  const commitment = commit('clawd.lean.offline-receipt.v1',
    [action, observation.outcome, observation.result_digest]);
  return {
    schema: 'clawd.lean.offline-receipt.v1',
    action_digest: action,
    outcome: observation.outcome,
    result_digest: observation.result_digest,
    commitment,
    proof_status: 'not_checked',
    attestation_status: 'not_submitted',
    authorizes_execution: false
  };
}
