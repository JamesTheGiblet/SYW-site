# SYW-site ledger

Append-only, hash-chained, Ed25519-signed build-session records for this site, written with the SYW repo's [syw_ledger](https://github.com/JamesTheGiblet/SYW/blob/f8047a1af80db67dd88588deaf4c7b08b76973dc/tools/syw_ledger/README.md) tool.

| Row | use_id | Decision |
|---|---|---|
| 1 | syw-use-2026-12-04-0001 (build session: first version and publish) | approved |
| 2 | syw-use-2026-12-04-0002 (follow-up: row 1 and conformance, commit df319ef) | approved |
| 3 | syw-use-2026-12-04-0003 (follow-up: Jekyll workflow removed, re-pinned to SYW 1.1.2) | approved |
| 4 | syw-use-2026-12-04-0004 (follow-up: both manual checks automated, verify-live job) | approved |
| 5 | syw-use-2026-12-04-0005 (follow-up: actions moved off Node 20; first row written by ledger 0.2.0) | approved |

**Verify it yourself:**

```text
python ../SYW/tools/syw_verify/verify.py --ledger ledger/syw-site-ledger.jsonl --trusted-key-hex $(cat ledger/ledger-public-key.txt) --checkpoint $(cat ledger/CHECKPOINT)
```

- **Trusted key:** `ledger-public-key.txt`, a demo key generated on 2026-12-04. The private key stays in `.keys/` and is never committed. It is **not** a verified human identity.
- **Checkpoint:** `CHECKPOINT` holds the seq and hash of the last row. Keep your own copy somewhere else.
- Never edit rows. A correction is a new row.
