#!/usr/bin/env python3
"""PolinRider heartbeat watcher — detect the operator's next C2 move.

The operator wallet sends one transaction per ~1,000 blocks (~3 h 20 m).
The `to` field of each is: ip1(4 B) | ip2(4 B) | "helloipbot!!".

Each run:
  1. reads the wallet's tx count (nonce) at the latest block,
  2. compares it with the stored state (state.json next to this script),
  3. if there are new transactions: binary-searches the block, decodes the
     `to` field and prints the IP pair as JSON; updates state.

Usage:   python watch_heartbeat.py [--wallet 0x1eEf...] [--state state.json]
Cron:    */20 * * * *  python /path/to/watch_heartbeat.py
"""
import argparse
import json
import os
import sys
import time
import urllib.request

DEFAULT_WALLET = "0x1eEf0849EDa15d87f64e51C73C8442Cf3c8bCEF3"
RPCS = [
    "https://ethereum-rpc.publicnode.com",
    "https://1rpc.io/eth",
    "https://eth.drpc.org",
    "https://eth-mainnet.public.blastapi.io",
    "https://eth.llamarpc.com",
]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131.0.0.0 Safari/537.36"


def rpc(method, params):
    last = None
    for ep in RPCS:
        try:
            body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
            req = urllib.request.Request(ep, data=body,
                                         headers={"content-type": "application/json", "user-agent": UA})
            with urllib.request.urlopen(req, timeout=25) as r:
                d = json.loads(r.read())
            if d.get("result") is not None:
                return d["result"]
            last = d.get("error")
        except Exception as e:  # rotate endpoint on 403 / timeout
            last = repr(e)[:120]
        time.sleep(0.3)
    raise RuntimeError("RPC failed %s: %s" % (method, last))


def ip_of(addr_hex):
    b = bytes.fromhex(addr_hex[2:])
    return ".".join(map(str, b[:4])), ".".join(map(str, b[4:8])), b[8:].decode("utf-8", "replace")


def nonce_at(wallet, block):
    return int(rpc("eth_getTransactionCount", [wallet, hex(block)]), 16)


def find_block_for_nonce(wallet, nonce, latest):
    """first block where the wallet's nonce is > `nonce` (i.e. where tx nonce is mined)"""
    lo, hi = 0, latest
    while lo < hi:
        mid = (lo + hi) // 2
        if nonce_at(wallet, mid) > nonce:
            hi = mid
        else:
            lo = mid + 1
    return lo


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--wallet", default=DEFAULT_WALLET)
    ap.add_argument("--state", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "state.json"))
    a = ap.parse_args()
    w = a.wallet.lower()

    latest = int(rpc("eth_blockNumber", []), 16)
    count = nonce_at(a.wallet, latest)
    state = {"nonce": None}
    try:
        state = json.load(open(a.state))
    except Exception:
        pass

    if state.get("nonce") is None:
        state["nonce"] = count
        json.dump(state, open(a.state, "w"))
        print(json.dumps({"new": False, "first_run": True, "nonce": count}))
        return 0

    if count <= state["nonce"]:
        print(json.dumps({"new": False, "nonce": count}))
        return 0

    newest_nonce = count - 1
    block = find_block_for_nonce(a.wallet, newest_nonce, latest)
    blk = rpc("eth_getBlockByNumber", [hex(block), True]) or {}
    tx = next((t for t in blk.get("transactions", [])
               if (t.get("from") or "").lower() == w and int(t.get("nonce", "0x0"), 16) == newest_nonce), None)
    out = {"new": True, "block": block, "new_nonce": newest_nonce}
    if tx:
        ip1, ip2, marker = ip_of(tx["to"])
        out.update({"tx": tx["hash"], "to": tx["to"], "ip1": ip1, "ip2": ip2, "marker": marker})
    state["nonce"] = count
    json.dump(state, open(a.state, "w"))
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
