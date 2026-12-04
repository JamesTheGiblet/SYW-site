# SYW-site ledger

Append-only, hash-chained, Ed25519-signed build-session records for this site, written with the SYW repo's [syw_ledger](https://github.com/JamesTheGiblet/SYW/blob/f8047a1af80db67dd88588deaf4c7b08b76973dc/tools/syw_ledger/README.md) tool.

| Row | use_id | Decision |
|---|---|---|

No rows yet. The first session record is awaiting James Gilbert's confirmation.

- **Trusted key:** `ledger-public-key.txt`, a demo key generated on 2026-12-04. The private key stays in `.keys/` and is never committed. It is **not** a verified human identity.
- **Checkpoint:** `CHECKPOINT` will hold the seq and hash of the last row once rows exist.
- Never edit rows. A correction is a new row.
