# loader

This is the code we started from: the files PolinRider plants in an infected GitHub repository. They contain both wallets, and following those led us to the server. Everything in [`artifacts/`](../artifacts/) is what comes later in the chain.

> ⚠️ **WARNING: these are real, working malicious files.** Nothing has been defanged. We only renamed them and added `.txt`, so that no editor or tool starts them by accident.
>
> **Do not run, import or `eval` them, and do not put them back under their original names.** Opening a folder that contains the original `.vscode` files can be enough to get infected.

| file | path in the infected repository | bytes | sha256 |
|---|---|---|---|
| `vscode-tasks.json.txt` | `.vscode/tasks.json` | 891 | `4a2c37f10998d86992da9aa23cc378b5e96aa616383dc57843e57bdd63852719` |
| `vscode-ini.txt` | `.vscode/ini` | 32,960 | `4b2749f729e2f0cbebfc3c5521cdd4f87ad0e9f1043c9a7252c6b7fdaf178807` |
| `utils-session.py.txt` | `utils/session.py` | 1,926 | `70d455ff8fdecf2265c4251f7ccc50b46d6387c5547eb16cdd1e36a70275d12d` |

To check them, run `sha256sum -c MANIFEST.sha256` in this folder. The contents are byte for byte as we found them.

## How they led us to the server

**The JavaScript route**

1. `tasks.json` defines a hidden task that runs when the folder is opened in VS Code or a compatible editor. It starts `node .vscode/ini` with no visible terminal. The same commit also set `task.allowAutomaticTasks` to `true` in `.vscode/settings.json`.
2. `ini` is a single line of obfuscated JavaScript that starts with 262 tabs, which push the code off the side of the screen.
3. Decoded, it contains the wallet `0x1eEf0849EDa15d87f64e51C73C8442Cf3c8bCEF3`. It finds that wallet's latest transaction and reads two IP addresses from the `to` field ([section 1 of the write-up](../WRITEUP.md#1-how-the-dead-drop-works)).
4. It requests `/0x/cls` and `/0x/ls` from the first address, on port 443 over plain HTTP, and decodes them with the XOR keys in [`iocs/`](../iocs/). It runs `cls` with `eval` and in a hidden `node -i` process, and `ls` in a hidden `node -i` process only.

**The Python route**

1. The attackers added `import utils.transport` and `import utils.session` to existing Python files, so `session.py` runs when the application starts. `transport.py` is empty.
2. `session.py` is not obfuscated. It looks up a transaction sent by the second wallet, `0x87eeaf7a915e82e91c206a8d27621ae8f63eb1da`, and reads JavaScript from its input data.
3. It writes that to a temporary `.js` file, runs it with Node, and deletes it. Our copy of that script is [`chain-0x87ee-stage.js`](../artifacts/chain-0x87ee-stage.js).

## How `ini` decodes

We decoded it with static analysis only, without running any of it.

1. A table of 31 hex strings, each byte XORed with `0x34`. The table is rotated until a checksum matches.
2. A keyed character shuffle, which unscrambles the two largest strings: a small unpacker and a packed script of about 10 KB.
3. The unpacker is a dictionary substitution. Applied to the packed script, it gives the readable loader (15,883 bytes, sha256 `3093667bf460b6a079263fca0607b7688cd3e971e389875757bdf1fdf40bf638`).

The readable loader isn't included as a file because Microsoft Defender blocks it (`Trojan:VBS/Cryxos.PI!MTB`).
