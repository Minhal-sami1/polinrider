# Investigating a North Korean Malware Campaign (PolinRider)

**By [Minhal Abdul Sami](https://github.com/minhal-sami1) and [Abdul Rehman](https://github.com/AbdulRKB)**

PolinRider is one of the biggest software supply-chain campaigns of the year. Apiiro's estimate, reported by The Hacker News, is **7,609 GitHub repositories across roughly 2,330 accounts**. It has been attributed to a North Korean cluster, and may go back as far as early 2025.

The campaign finds its command-and-control server through an Ethereum "dead drop", and public coverage of what that server actually delivers has been patchy. Abnormal published an analysis of a live variant on 12 November 2026, including a boot stage and a Python stealer captured on 5 November. Later that month, The Hacker News wrote:

> *"The precise nature of these payloads remains undetermined, as no live copies of the scripts have been captured."*

On **23 December 2026** we followed the dead drop from the blockchain to the live server and downloaded every stage we found there. We also fingerprinted the machine from the outside and read the wallet's transactions to confirm which server it was pointing to.

The raw files are in this repository with their hashes. We didn't execute any of the payloads. The work was static analysis, public chain data, and light network probing of the C2 (section 7 says exactly what we sent it).

---

## TL;DR

- The dead drop is an Ethereum wallet, **`0x1eEf0849EDa15d87f64e51C73C8442Cf3c8bCEF3`**. Its outgoing transactions carry no ETH. The 20-byte `to` field is really **two IPv4 addresses followed by the ASCII string `helloipbot!!`**.
- In our 24 December snapshot, the latest heartbeat (block **26,702,000**, 18:24 UTC) points at **`95.135.181.103`**. The wallet first pointed there on 10 December and was still pointing there on 27 December (block **26,722,000**, 13:36 UTC).
- The wallet's history from **4 September** to **24 December 2026** contains **586 heartbeat transactions**.
- We pulled **seven live stages** from the current C2: `/0x/cls`, `/0x/ls`, `/0x/clb`, `/0x/js`, `/0x/npm-migrate`, `/$/boot` and `/$/1`. The last one is a 97 KB Python stealer.
- The server is a **Windows Server 2022 (build 20348)** machine called **`WIN-NIH6BJQDDFR`**. It runs nginx 1.31.4 and Express, exposes **RDP on 3389**, and has a Socket.IO endpoint that completes a handshake without authentication.
- A **second dead-drop wallet** (`0x87eeaf7a915e82e91c206a8d27621ae8f63eb1da`) holds a 21,267-byte JavaScript stage in a transaction's calldata.

---

## 1. How the dead drop works

We started from the loader that PolinRider plants in infected repositories. The files are in [`loader/`](loader/), with notes on how they decode.

OpenSourceMalware calls this technique [NullReceiver](https://opensourcemalware.com/blog/nullreceiver-dprk-c2-technique). There's no domain name involved. The loader finds the operator wallet's most recent transaction and reads the **`to` field as IP addresses**:

```
to = 0x5F87B567 5f87b567 68656C6c6F6970626F742121      (20 bytes, spaces added)
       │        │        └── "helloipbot!!"   (12 bytes)
       │        └─────────── 95.135.181.103   (4 bytes)
       └──────────────────── 95.135.181.103   (4 bytes)
```

To find that transaction, the loader takes the latest block, rounds it down to a multiple of 1,000, and looks for a transaction **from** the wallet in that block and its neighbours (± 1), then does the same for the previous thousand. If that fails, it binary-searches the wallet's nonce to find the latest transaction.

[`scripts/nullreceiver.py`](scripts/nullreceiver.py) reimplements the block-window lookup, and [`scripts/watch_heartbeat.py`](scripts/watch_heartbeat.py) uses the nonce search.

For the operator, moving every victim to a new server takes one ordinary Ethereum transaction. Defenders have no domain to seize and no DNS lookup to watch for.

The newest heartbeat in our snapshot (`0xa31a47b0…`, block **26,702,000**, 2026-12-24 18:24:35 UTC) has `95.135.181.103` in both IP fields.

The loader also sends the victim's campaign tag to the C2 in an HTTP header called `Sec-V`. Ours was **`A8-nVV`**.

## 2. Following the wallet to the current C2

We pulled the wallet's transactions from the public Routescan API. There are 589 unique ones (the raw pull has 590 rows because one repeats across a page boundary). **586 are outbound heartbeats and 3 are inbound transfers.**

Decoding the `to` field of the newest heartbeat gives the server the loader will contact: **`95.135.181.103`** (Virtuo.Host, AS399486, Paris).

Most heartbeats are about **1,000 blocks apart (roughly 3 h 20 min)**, so a change of server shows up in the wallet's next transaction.

- We hadn't seen `.103` in any published PolinRider IP list.
- Our export shows only **three** incoming transfers: 0.0207 ETH from `0x4E5B2e1d…` (14 Oct), 0.06 ETH from `0xf97062cb…` (11 Nov) and 0.0000119 ETH of dust from `0x6a38b82d…` (21 Dec). The first two senders look like bot wallets with heavy DeFi activity, not exchange withdrawal addresses.
- The heartbeats start on 4 September, before the first of those transfers. The wallet's original gas money must have come from somewhere our export doesn't show.

The second wallet, `0x87eeaf7a915e82e91c206a8d27621ae8f63eb1da`, works differently. It received 0.002 ETH from `0x33faa2f2…` on 27 November. Its second transaction, `0x1f2f7d0d524556dc49d015d596e607b3d966e1442f46e0acd94f0ec3ee315af7` (28 Nov), carries a **21,267-byte JavaScript stage in its calldata**. The Python loader ([`utils/session.py`](loader/utils-session.py.txt)) fetches and runs that stage straight from the chain. We saved a copy of it too.

## 3. What we took off the server

These are the stages we retrieved from `95.135.181.103`, plus the on-chain one. Full hashes are in [`artifacts/`](artifacts/).

| stage | endpoint | encoding | size | sha256 (prefix) |
|---|---|---|---|---|
| client loader | `:443/0x/cls` | XOR `q4FZkxX{!h,Sr3=@` | 4,746 B | `dc45f264c338c024…` |
| boot loader | `:443/0x/ls` | XOR `y-p_>d$0B&@^1aQk` | 1,845 B | `228f3c5924325161…` |
| client body | `:443/0x/clb` (`/0x/cb`) | base64 → XOR | 158,403 B | `42335b1f9392ad30…` |
| initialiser | `:443/0x/js` | plain | 1,403,145 B | `3bdf6e07bd7dabaf…` |
| npm persistence | `:80/0x/npm-migrate` | plain | 6,490 B | `c78d2fc2020fb944…` |
| boot stage | `:80/$/boot` | XOR `ThZG+0jfXE6VAGOJ` | 71,136 B | `a4a9426cea9670d1…` |
| Python stealer | `:80/$/1` | zlib + base64 | 97,481 B | `63bfed0df3e2e453…` |
| on-chain stage | tx calldata (wallet `0x87ee…`) | — | 21,267 B | `fa7d97d3e52e4cfd…` |

Sizes and hashes are for the decoded files. Some notes from reading them:

- `cls` and `clb` use the same 16-byte XOR key. `clb` arrives as JSON, `{"inz": "...", "body": "<base64>"}`. `/0x/cb` returns the same 158,403 bytes with only the XOR applied, and the loader falls back to it if `clb` fails.
- The client loader **evals the body in-process**. The chain also pipes code into a detached, window-hidden `node -i` (a Node REPL reading from stdin). For that process, the process list shows only `node -i`, and the piped code isn't written to disk.
- The `ls` boot loader requests `/$/boot` with an extra header, **`id: <hostname>$<username>`**, which identifies the victim's machine.
- `/0x/npm-migrate` is the persistence step, and it does write to disk. It creates `.npm-ws-runner.js`, `.npm-ws.json` and `.npm-ws.pid` in `~/.node_modules/`. It then patches npm's own `lib/cli.js`, hiding its code behind 200 spaces and a `/*M260630A*/` marker, so running npm restarts the malware. On Windows it can also drop a fake `npm-cli.js` under `%APPDATA%\npm\`, marked `/*NPM_WS_SHIM*/`.
- The Python stealer (`/$/1`) sends status messages to `/verify-human/{channel}`, posts host details to `/u/e`, and uploads files to `/u/f`. If the C2's reply to `/u/e` includes a Telegram bot token and a target chat, it uploads through Telegram's `sendDocument` as well.
- `cls` and `ls` use a Chrome 131 User-Agent. The npm runner sends a bare `Mozilla/5.0`, so don't rely on the Chrome string alone. All three send the campaign tag in `Sec-V`.
- The C2 serves **plain HTTP on port 443**. A firewall rule that allows 443 by port number, without checking for TLS, will let it through.

## 4. The operator's box

A light connect scan of the top 1,000 ports on `95.135.181.103` found three open:

```
80/tcp    open  nginx 1.31.4          (fronts Express + a Socket.IO server)
443/tcp   open  Node.js Express       (plain HTTP; serves the /0x/ endpoints above)
3389/tcp  open  ms-wbt-server         (RDP, NLA; runs on Windows Server 2022)
```

The RDP negotiation gave away the hostname and OS build, as it often does:

```
Target_Name:      WIN-NIH6BJQDDFR
Product_Version:  10.0.20348          → Windows Server 2022
```

The Socket.IO endpoint completes a handshake with anyone:

```
GET /socket.io/?EIO=4&transport=polling   → 200
0{"sid":"…","upgrades":["websocket"],"pingInterval":25000,"pingTimeout":60000}
```

This is the channel PolinRider's RAT uses. We stopped at the handshake.

## 5. What defenders can do

- **Search for the markers:** `helloipbot!!`, `/*RS260605*/`, `/*M260630A*/`, `/*NPM_WS_SHIM*/` and the XOR keys. They're listed in [`iocs/iocs.json`](iocs/iocs.json). The YARA rules in [`detections/`](detections/) cover them, along with exact hashes for the nine captured files.
- **Check the filesystem** for:
  - `~/.node_modules/.npm-ws-runner.js`, `.npm-ws.json` and `.npm-ws.pid`
  - an npm `cli.js` containing `/*M260630A*/`
  - an `npm-cli.js` containing `/*NPM_WS_SHIM*/`
  - `.vscode/ini`, with a `.vscode/tasks.json` that contains `workspace:run-ini`
  - an unexpected `utils/session.py`
- **Search your repositories for the wallets:** `0x1eEf0849EDa15d87f64e51C73C8442Cf3c8bCEF3` and `0x87eeaf7a915e82e91c206a8d27621ae8f63eb1da`.
- **Block the current IP, and watch for the next one.** `scripts/watch_heartbeat.py` checks the wallet's nonce and decodes any new heartbeat, so you can see when the operator moves.
- **Look for uploads** to `/u/f` (multipart file uploads) and POSTs to `/u/e`.
- **If a machine was infected, rotate what the stealer goes after:** browser credentials and cookies, wallet extensions, SSH keys, Git credentials, the GitHub CLI's `hosts.yml`, and anything held in VS Code's storage.

## 6. Verify it yourself

- Run `sha256sum -c MANIFEST.sha256` from inside `artifacts/`. All nine files should match.
- Look up `0x1eEf0849EDa15d87f64e51C73C8442Cf3c8bCEF3` on Etherscan. Up to block 26,702,000 there are 586 outbound transactions, and the `to` field of the one in that block starts `0x5F87B5675f87b567…`.
- `python scripts/nullreceiver.py 0x1eEf0849EDa15d87f64e51C73C8442Cf3c8bCEF3` resolves the C2 again from public RPC endpoints. `python scripts/watch_heartbeat.py` tells you if it has moved since your last run. Neither script contacts the C2.
- [`wallet-history/txs.csv`](wallet-history/txs.csv) has all 589 transactions.

## 7. What we did, what we didn't, and what's new

We sent the server plain HTTP GETs, one connect scan, an RDP negotiation and a Socket.IO handshake. We didn't log in or change anything on it, and we **didn't execute** the payloads on our machines.

We aren't the first to look at this malware. JFrog recovered the chain from npm packages in June 2026. Abnormal's analysis of a live variant came out on 12 November. Earlier C2 addresses were already public, and Anas Khan had named the second wallet in [public GitHub alerts](https://github.com/tamadoge-max/challenge/issues/1) by mid-December.

Our claim is narrower. To our knowledge, this is **the first public, hashed release of all seven stages from one C2**. We're also adding the server's fingerprint, the current `95.135.181.103`, and a copy of the stage stored through the second wallet. If someone published any of this before us, tell us and we'll credit them.

OpenSourceMalware named PolinRider in March 2026 and documented the NullReceiver dead-drop technique in August. JFrog, StepSecurity, Abnormal, SafeDep, Apiiro and others have published on the campaign since, and this work builds on theirs.

## Credits & prior work

- OpenSourceMalware, who named the campaign and the NullReceiver technique: [*Hundreds of GitHub Repos Compromised By DPRK's PolinRider Campaign*](https://opensourcemalware.com/blog/polinrider-dprk-compromised-hundreds-of-github-repos) (8 Mar 2026) and [*NullReceiver's Blank Crypto Transfers Solves the Challenges of EtherHiding*](https://opensourcemalware.com/blog/nullreceiver-dprk-c2-technique) (2 Aug 2026)
- JFrog: [*Hijacked npm Packages Use Novel VSCode Autorun and Blockchain Dead Drops to Deploy a Credential/Crypto Stealer*](https://research.jfrog.com/post/hijacked-npm-vscode-tasks-blockchain/) (24 Jun 2026)
- StepSecurity: [*Compromised npm Packages: @joyfill/components and @joyfill/layouts Ship an Obfuscated Remote Access Trojan*](https://www.stepsecurity.io/blog/joyfill-npm-supply-chain-compromise) (28 Jul 2026)
- Abnormal: [*PolinRider: How Malicious Coding Assignments Steal Developer Secrets and Backdoor Their Tools*](https://abnormal.ai/blog/polinrider-fake-coding-assignments) (12 Nov 2026)
- Jay Maier ([@jaym2026](https://github.com/jaym2026)), credited by SafeDep with the first report of the Python loader: [polinrider-scanner issue 96](https://github.com/meSingh/polinrider-scanner/issues/96) (24 Nov 2026)
- SafeDep: [*PolinRider Moves to Python with an Ethereum Calldata Loader*](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata) (24 Nov 2026)
- Apiiro: forged-commit research, including the 7,609-repository estimate (as reported by The Hacker News)
- The Hacker News: [*North Korea-Linked PolinRider Poisons Over 7,600 GitHub Repositories to Spread Malware*](https://thehackernews.com/2026/11/north-korea-linked-polinrider-poisons.html) (Nov 2026)
- ThreatDefence: [*PolinRider Malware: IOCs, Repo Checks and Hunting*](https://threatdefence.com/article/polinrider-north-korea-github-npm-malware-hunting) (27 Nov 2026)
- Anas Khan ([@anxkhn](https://github.com/anxkhn)), whose public alerts to affected repositories named the second wallet: [example](https://github.com/tamadoge-max/challenge/issues/1) (16 Dec 2026)