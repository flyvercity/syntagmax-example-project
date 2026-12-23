Verification cases for search, security and data retention.

# Search, Security and Retention Tests

## TC-SRCH-001

[TEST] Load 10,000 items, run 100 searches, and check that the 95th percentile of result time is below 500 ms and that the loading indicator appears after 200 ms.
```yaml
attrs:
  id: TC-SRCH-001
  parent:
    - SCHED-SRS-012
  method: test
  status: planned
```n
## TC-SEC-001

[TEST] Review the database encryption design and attempt to open the database file without credentials.
```yaml
attrs:
  id: TC-SEC-001
  parent:
    - SCHED-SRS-013
  method: analysis
  status: planned
```n
## TC-SEC-002

[TEST] Review the sync protocol and capture its traffic to confirm that the service receives ciphertext only and that the Argon2id parameters meet the minimum.
```yaml
attrs:
  id: TC-SEC-002
  parent:
    - SCHED-SRS-014
  method: analysis
  status: planned
```n
## TC-SEC-003

[TEST] Inspect the sync service purge job schedule and the sync settings screen for the retention notice.
```yaml
attrs:
  id: TC-SEC-003
  parent:
    - SCHED-SRS-017
    - SCHED-SRS-018
  method: inspection
  status: planned
```n