#!/usr/bin/env python3
"""NullReceiver dead-drop resolver (Ethereum).

Usage: python nullreceiver.py <wallet_address>

- Latest heartbeat: latest block -> multiple of 1000 -> tx from == wallet in
  target +/-1 and (target-1000) +/-1 -> `to` = ip1(4B) | ip2(4B) | marker(12B).
- Full history via routescan (no API key): items[] + relative link.next.
"""
import collections
import json
import sys
import time
import urllib.parse
import urllib.request

RPCS = [
    "https://ethereum-rpc.publicnode.com",
    "https://1rpc.io/eth",
    "https://eth.drpc.org",
    "https://eth-mainnet.public.blastapi.io",
    "https://eth.llamarpc.com",
]
ORIGIN = "https://api.routescan.io"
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
    raise RuntimeError(f"RPC failed {method}: {last}")


def ip_of(addr_hex):
    b = bytes.fromhex(addr_hex[2:])
    return ".".join(map(str, b[:4])), ".".join(map(str, b[4:8])), b[8:].decode("utf-8", "replace")


def latest_heartbeat(wallet):
    w = wallet.lower()
    latest = int(rpc("eth_blockNumber", []), 16)
    target = latest - (latest % 1000)
    for b in (target, target - 1, target + 1, target - 1000, target - 1001, target - 999):
        if b < 0:
            continue
        blk = rpc("eth_getBlockByNumber", [hex(b), True]) or {}
        for t in blk.get("transactions", []):
            if (t.get("from") or "").lower() == w:
                return b, t
    return None, None


def history(wallet, max_pages=15):
    url = f"{ORIGIN}/v2/network/mainnet/evm/1/address/{wallet}/transactions?limit=100"
    items, pages = [], 0
    while url and pages < max_pages:
        req = urllib.request.Request(url, headers={"user-agent": UA, "accept": "application/json"})
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.loads(r.read())
        items += d.get("items", [])
        nxt = (d.get("link") or {}).get("next")  # RELATIVE path
        url = urllib.parse.urljoin(ORIGIN, nxt) if nxt else None
        pages += 1
        if nxt:
            time.sleep(1.0)
    return items


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    w = sys.argv[1]
    b, tx = latest_heartbeat(w)
    if tx:
        ip1, ip2, marker = ip_of(tx["to"])
        print(f"latest heartbeat: block {b} tx {tx['hash']}\n  -> {ip1} / {ip2}  marker={marker!r}")
    else:
        print("no heartbeat from wallet in the current 1000-block window")
    items = history(w)
    print(f"history: {len(items)} txs")
    wins = collections.OrderedDict()
    for t in sorted(items, key=lambda x: int(x["blockNumber"])):
        if t["from"].lower() != w.lower():
            print(f"  incoming {t['timestamp'][:16]} from {t['from']} value {t['value']}")
            continue
        ip1, ip2, _ = ip_of(t["to"])
        k = (ip1, ip2)
        wins.setdefault(k, [t["timestamp"], t["timestamp"], 0])
        wins[k][1] = t["timestamp"]
        wins[k][2] += 1
    for k, v in wins.items():
        print(f"  {v[0][:16]} -> {v[1][:16]}  {k[0]:>16} {k[1]:>16}  n={v[2]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
