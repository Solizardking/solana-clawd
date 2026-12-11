import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { randomBytes } from "node:crypto";
import { createVaultApp } from "../dist/server.js";

const rows = (await readFile(process.argv[2], "utf8")).trim().split(/\r?\n/);
const routes = {
  metadata: ["GET", "/api/wallets"],
  mutate: ["POST", "/api/wallets/synthetic/pause"],
  exportKey: ["GET", "/api/wallets/synthetic/private-key"],
  exportVault: ["GET", "/api/vault/export"],
};
assert.equal(rows.length, 16);
const token = randomBytes(32).toString("hex");
let mutations = 0, exports = 0, reads = 0;
const vault = {
  listWallets() { reads++; return []; },
  async pauseWallet() { mutations++; },
  getPrivateKey() { exports++; throw Error("unexpected export"); },
  async exportVault() { exports++; throw Error("unexpected export"); },
};
const app = createVaultApp(vault, {apiToken:token, host:"127.0.0.1", cors:true, allowedOrigins:["https://allowed.invalid"]});
const server = app.listen(0,"127.0.0.1");
try {
  await new Promise((resolve,reject)=>{server.once("listening",resolve);server.once("error",reject);});
  const address = server.address();
  const seen = new Set();
  for (const row of rows) {
    const [auth, origin, action, expected] = row.split(",");
    assert.ok([auth,origin,expected].every(v=>v==="true"||v==="false"));
    assert.ok(Object.hasOwn(routes,action));
    const key = [auth,origin,action].join(",");
    assert.ok(!seen.has(key)); seen.add(key);
    const [method,path] = routes[action];
    const headers = {Origin:origin==="true"?"https://allowed.invalid":"https://denied.invalid"};
    if(auth==="true") headers.Authorization="Bearer "+token;
    const before = {mutations,reads,exports};
    const response = await fetch("http://127.0.0.1:"+address.port+path,{method,headers});
    await response.arrayBuffer();
    assert.equal(response.ok,expected==="true",key);
    assert.equal(mutations-before.mutations,action==="mutate"&&expected==="true"?1:0,key);
    assert.equal(reads-before.reads,action==="metadata"&&expected==="true"?1:0,key);
    assert.equal(exports,before.exports,key);
  }
  assert.equal(seen.size,16);
  assert.equal(exports,0);
  console.log("16/16 Lean-generated policy cases agree with representative HTTP routes; no export calls.");
} finally {
  server.closeAllConnections();
  await new Promise((resolve,reject)=>server.close(err=>err?reject(err):resolve()));
}
