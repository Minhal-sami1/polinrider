# PolinRider live capture (23/12/2026)

> ⚠️ **WARNING: `artifacts/` and `loader/` contain real, working malicious code.** These are not samples we wrote or defanged; they are the JavaScript and Python files we found in an infected repository or downloaded from the attackers' server and the blockchain. They are built to steal passwords, crypto wallets and SSH keys, and to stay on your machine.
>
> **Do not run, import or `eval` any of these files.** If you need to analyse them, use an isolated sandbox with no personal data or credentials in it.


PolinRider is a North Korea-linked supply-chain worm that has poisoned more than 7000 GitHub repositories. What got our attention is how it finds its command-and-control server: it looks it up in an Ethereum wallet's transactions. Those are public, so we could look it up too.

On 23 December 2026 we followed the wallet to a live server at `95.135.181.103` and downloaded seven payload stages from it.

This repository has the captured files, their hashes, the IOCs, detection rules and the wallet's transaction history: **586 heartbeat transactions** between 4 September and 24 December 2026. The full story is in [`WRITEUP.md`](WRITEUP.md).

## What's in this repository

| path | what |
|---|---|
| [`WRITEUP.md`](WRITEUP.md) | the full write-up |
| [`loader/`](loader/) | the malicious code from an infected repository that led us to the wallets and the server |
| [`artifacts/`](artifacts/) | the 9 captured files and `MANIFEST.sha256` |
| [`iocs/`](iocs/) | `iocs.json` / `iocs.csv`: wallets, IPs, paths, keys, markers |
| [`wallet-history/`](wallet-history/) | all 589 unique transactions (`txs.csv`) |
| [`scripts/`](scripts/) | `nullreceiver.py` (finds the current C2) and `watch_heartbeat.py` (tells you when it changes) |
| [`detections/`](detections/) | YARA and Sigma rules |

## Current C2

**`95.135.181.103`** (Virtuo.Host, AS399486, Paris). The wallet has pointed there since 10 December 2026 and was still doing so on 27 December (block 26,722,000, 13:36 UTC).

## Verify it yourself

- Run `sha256sum -c MANIFEST.sha256` from inside `artifacts/`. All nine files should match.
- Look up the wallet on Etherscan: <https://etherscan.io/address/0x1eEf0849EDa15d87f64e51C73C8442Cf3c8bCEF3>. Up to block 26,702,000 it has 586 outgoing transactions. The `to` field of the one in that block starts `0x5F87B5675f87b567…`, which is `95.135.181.103` twice.
- `python scripts/nullreceiver.py 0x1eEf0849EDa15d87f64e51C73C8442Cf3c8bCEF3` looks up the current C2 from public RPC endpoints, and `watch_heartbeat.py` tells you when it moves. The scripts don't contact the C2 at all.
- The full transaction data is in [`wallet-history/txs.csv`](wallet-history/txs.csv).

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

## Cite

> Minhal Abdul Sami and Abdul Rehman. *PolinRider live capture (23 Dec 2026).* GitHub. https://github.com/Minhal-sami1/polinrider-live-capture

## License

MIT (text, scripts, rules). Captured malware artefacts are provided as-is for research.
