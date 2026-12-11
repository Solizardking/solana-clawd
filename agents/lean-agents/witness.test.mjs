import test from 'node:test';
import assert from 'node:assert/strict';
import { actionDigest, makeOfflineReceipt } from './witness.mjs';

const h = 'a'.repeat(64);
const intent = { agent_id: 'lean-trader', action_id: 'test-1', nonce: 'n1',
  expires_at: 1800000000, kind: 'paper_trade', scope_digest: h,
  parameters_digest: h, policy_digest: h, input_digest: h, spec_digest: h };
const observation = { action_digest: actionDigest(intent), outcome: 'simulated', result_digest: h };

test('stable commitment independent of object key order', () => {
  assert.equal(actionDigest(intent), actionDigest(Object.fromEntries(Object.entries(intent).reverse())));
  assert.match(actionDigest(intent), /^[0-9a-f]{64}$/);
});
test('commitment binds every action field', () => {
  for (const [k, v] of Object.entries(intent)) {
    const changed = typeof v === 'number' ? v + 1 : k.endsWith('_digest') ? 'b'.repeat(64)
      : k === 'kind' ? 'sandbox_code' : v + '-changed';
    assert.notEqual(actionDigest({...intent, [k]: changed}), observation.action_digest);
  }
});
test('offline receipt never claims proof or chain verification', () => {
  const receipt = makeOfflineReceipt(intent, observation);
  assert.equal(receipt.authorizes_execution, false);
  assert.equal(receipt.proof_status, 'not_checked');
  assert.equal(receipt.attestation_status, 'not_submitted');
  assert.notEqual(receipt.commitment, makeOfflineReceipt(intent, {...observation, outcome:'denied'}).commitment);
});
test('reject mismatched action, invalid digest, extra fields and execution claims', () => {
  assert.throws(() => makeOfflineReceipt({...intent, nonce:'n2'}, observation));
  assert.throws(() => makeOfflineReceipt(intent, {...observation, result_digest:'invalid'}));
  assert.throws(() => makeOfflineReceipt(intent, {...observation, proof_status:'verified'}));
  assert.throws(() => makeOfflineReceipt(intent, {...observation, outcome:'executed'}));
  assert.throws(() => actionDigest({...intent, expires_at:1.5}));
  assert.throws(() => actionDigest({...intent, kind:'live_trade'}));
});
