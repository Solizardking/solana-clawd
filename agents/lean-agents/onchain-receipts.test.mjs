import test from 'node:test';
import assert from 'node:assert/strict';
import { actionDigest } from './witness.mjs';
import { intentInstructionData, receiptInstructionData } from './onchain-receipts.mjs';

const h = 'ab'.repeat(32);
const intent = {agent_id:'lean-coder', action_id:'local-test', nonce:'n1',
  expires_at:1800000000, kind:'sandbox_code', scope_digest:h, parameters_digest:h,
  policy_digest:h, input_digest:h, spec_digest:h};

test('encode intent and receipt without signing', () => {
  const digest = actionDigest(intent);
  const a = intentInstructionData(intent);
  assert.equal(a.length, 33);
  assert.equal(a[0], 0);
  assert.equal(a.subarray(1).toString('hex'), digest);
  for (const [i, outcome] of ['denied','simulated','failed','unknown'].entries()) {
    const b = receiptInstructionData(intent, {action_digest:digest, result_digest:h, outcome});
    assert.equal(b.length, 66);
    assert.equal(b[0], 1);
    assert.equal(b.subarray(1,33).toString('hex'), digest);
    assert.equal(b.subarray(33,65).toString('hex'), h);
    assert.equal(b[65], i);
  }
});
test('reject unsupported or mismatched receipt', () => {
  assert.throws(() => receiptInstructionData(intent, {action_digest:h,result_digest:h,outcome:'executed'}));
  assert.throws(() => receiptInstructionData(intent, {action_digest:h,result_digest:h,outcome:'simulated'}));
});
