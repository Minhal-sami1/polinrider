# wallet-history

Transactions of the PolinRider operator wallet, `0x1eEf0849EDa15d87f64e51C73C8442Cf3c8bCEF3`, on Ethereum mainnet.
We pulled them from the public Routescan API. The snapshot was taken on 2026-12-24 at 21:30 UTC and has 589 unique transactions. The raw pull had 590 rows because one repeated across a page boundary.

- `txs.csv`: 586 outgoing "heartbeat" transactions and 3 incoming transfers
- `ip-timeline.csv`: the six C2 IPs found in the `to` field, with the first and last heartbeat for each

## Heartbeat windows (UTC)

| C2 IP | first seen | last seen | heartbeat txs | provider |
|---|---|---|---|---|
| `166.88.134.75` | 2026-09-04 05:18:35 | 2026-09-12 11:21:23 | 61 | Evoxt (AS149440, London) |
| `103.179.143.219` | 2026-10-14 01:52:11 | 2026-10-16 02:07:47 | 28 | Evoxt (AS149440, London) |
| `23.27.13.72` | 2026-10-14 04:52:35 | 2026-10-14 04:52:35 | 1 | Evoxt (AS149440, London) |
| `95.135.181.151` | 2026-10-16 05:00:23 | 2026-11-12 22:57:47 | 194 | Virtuo.Host (AS399486, Paris) |
| `95.135.181.84` | 2026-11-12 23:44:23 | 2026-12-09 23:49:11 | 195 | Virtuo.Host (AS399486, Paris) |
| `95.135.181.103` | 2026-12-10 00:11:47 | 2026-12-24 18:24:35 | 107 | Virtuo.Host (AS399486, Paris) |

## Incoming transfers

| time (UTC) | from | value (wei) | tx |
|---|---|---|---|
| 2026-10-14 01:47:35 | `0x4E5B2e1dc63F6b91cb6Cd759936495434C7e972F` | 20670600000000000 | `0xd1f09aa1a5fd50ce291a6e9a0784613df927f806e807949e05e9de05d1ddd06a` |
| 2026-11-11 03:34:35 | `0xf97062cb1B6FFa18b88e9Faea373Ed288a87Ecd0` | 60000000000000000 | `0x47d8e6eb99887cb4be2f2d9162fe57a233b68e195dd83fbb72845369f1ef2502` |
| 2026-12-21 03:14:47 | `0x6a38b82d64b51183AA702c0e49181F79b1DE209b` | 11905286119671 | `0xa9a57c6eda8fffa399455e1385e55744f275a298815ef17ca2fb166af6190c6b` |

## Decoding the `to` field

The field is 20 bytes: `ip1(4 bytes) | ip2(4 bytes) | "helloipbot!!"(12 bytes)`.

For example, the latest heartbeat in the snapshot (block 26,702,000, 2026-12-24 18:24:35 UTC) was sent to `0x5F87B5675f87b56768656C6c6F6970626F742121`. That decodes to `95.135.181.103`, `95.135.181.103` and `helloipbot!!`.