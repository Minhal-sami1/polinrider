# artifacts

These are the PolinRider files we captured on 2026-12-23 (UTC). They came from `95.135.181.103` unless the table says otherwise.

To check them, run `sha256sum -c MANIFEST.sha256` in this folder.

> ⚠️ **WARNING: every captured file in this folder is real, working malicious code.** Nothing has been defanged. It is built to steal passwords, crypto wallets and SSH keys, and to stay on your machine.
>
> **Do not run, import or `eval` any of these files.** If you need to analyse them, use an isolated sandbox with no personal data or credentials in it.

| file | bytes | sha256 | source / notes |
|---|---|---|---|
| `cls.js` | 4,746 | `dc45f264c338c024b67c666cea25ffb247e0e4261cf40af6a4ddd2627ccc722f` | client loader (/0x/cls) - XOR key q4FZkxX{!h,Sr3=@ |
| `ls.js` | 1,845 | `228f3c5924325161c398a6c2b66334397b850b6d9248fd1a6ccd65ba1b567eda` | boot loader (/0x/ls) - XOR key y-p_>d$0B&@^1aQk |
| `clb.js` | 158,403 | `42335b1f9392ad306eefa6529987ea61c0763c597eaa0ff449092a438d2971c1` | client body (/0x/clb) - decoded from base64+XOR |
| `inz.js` | 1,403,145 | `3bdf6e07bd7dabaf1d00fe9e7338ca5446dee9d55c802015922e1319e8da946a` | initialiser (/0x/js) - marker /*RS260605*/ |
| `npm-migrate.js` | 6,490 | `c78d2fc2020fb9445958be0c3da53c18c83a40d7d7d186cc974b109d13279598` | npm persistence (/0x/npm-migrate) - marker /*M260630A*/ |
| `boot.js` | 71,136 | `a4a9426cea9670d1acc19f263f874fb486c8650540392a517f2d431f0ce94609` | boot stage (/$/boot on :80) - XOR key ThZG+0jfXE6VAGOJ |
| `python-wrapper.txt` | 39,221 | `b0ecee6f7a977129dc7da1e41499e4c44aee4dbaaba5a7f808d33dc4e49f8434` | /$/1 as served (zlib+base64 wrapper) |
| `python-stage.py` | 97,481 | `63bfed0df3e2e4535bf0e0553310453f48473f764a8c85aac4569ae25e33cbd0` | /$/1 decompressed - Python stealer |
| `chain-0x87ee-stage.js` | 21,267 | `fa7d97d3e52e4cfd24fb85cbb35f6447c7aa5b40f73f825d312ca9375fd24f67` | JS stage stored in 0x87ee... tx 0x1f2f7d0d... calldata (21,267 B) |

`clb.js` is the decoded `body` field of the JSON that `/0x/clb` returns (base64, then XOR). `/0x/cb` serves the same 158,403 bytes with only the XOR applied.

`chain-0x87ee-stage.js` comes from the second dead-drop wallet `0x87eeaf7a915e82e91c206a8d27621ae8f63eb1da` (tx `0x1f2f7d0d524556dc49d015d596e607b3d966e1442f46e0acd94f0ec3ee315af7`).
