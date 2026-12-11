// Unsigned wire encoding only. No wallet, RPC, fee payer, or submission.
import { actionDigest, makeOfflineReceipt } from './witness.mjs';

const OUTCOME = Object.freeze({denied: 0, simulated: 1, failed: 2, unknown: 3});

export function intentInstructionData(intent) {
  return Buffer.concat([Buffer.from([0]), Buffer.from(actionDigest(intent), 'hex')]);
}

export function receiptInstructionData(intent, observation) {
  const receipt = makeOfflineReceipt(intent, observation);
  return Buffer.concat([
    Buffer.from([1]),
    Buffer.from(receipt.action_digest, 'hex'),
    Buffer.from(receipt.result_digest, 'hex'),
    Buffer.from([OUTCOME[receipt.outcome]])
  ]);
}
