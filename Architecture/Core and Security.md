Design elements shared by all modules and the security layer.

# Core and Security

## ARCH-CORE-001 Search index

[ARCH] The search index **shall** be a full-text index over event and task titles, descriptions and notes, updated incrementally on every write, queried asynchronously with a loading indicator after 200 ms.
```yaml
attrs:
  id: ARCH-CORE-001
  parent:
    - SCHED-SRS-012
  component: Core / UI
  status: draft
```n
## ARCH-SEC-001 Encrypted local store

[ARCH] The local store **shall** be an AES-256 encrypted SQLite database whose key is derived from the device authentication credential and released only after successful PIN, password or biometric unlock.
```yaml
attrs:
  id: ARCH-SEC-001
  parent:
    - SCHED-SRS-013
  component: Security Layer
  status: approved
```n
## ARCH-SEC-002 End-to-end encrypted sync client

[ARCH] The sync client **shall** encrypt every record with XChaCha20-Poly1305 using a key derived from the user passphrase with Argon2id before it leaves the device, so that the sync service stores ciphertext only.
```yaml
attrs:
  id: ARCH-SEC-002
  parent:
    - SCHED-SRS-014
  component: Sync Service / Security Layer
  status: draft
```n
## ARCH-SEC-003 Sync retention policy

[ARCH] The sync service **shall** schedule a purge of all stored ciphertext 30 days after sync is disabled or the account is deleted, and the settings screen **shall** show this policy before sync is activated.
```yaml
attrs:
  id: ARCH-SEC-003
  parent:
    - SCHED-SRS-017
    - SCHED-SRS-018
  component: Sync Service
  status: approved
```n