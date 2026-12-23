Verification cases for the Reminder module.

# Reminder Tests

## TC-REM-001

[TEST] Attach reminders of minutes, hours and days to an event and to a task, and check the computed trigger times.
```yaml
attrs:
  id: TC-REM-001
  parent:
    - SCHED-SRS-008
  method: test
  status: planned
```n
## TC-REM-002

[TEST] On each mobile and desktop platform, close the application and check that the reminder notification is delivered at the scheduled time.
```yaml
attrs:
  id: TC-REM-002
  parent:
    - SCHED-SRS-009
  method: demonstration
  status: planned
```n
## TC-REM-003

[TEST] Snooze a notification with each interval, dismiss another, and check that the default snooze interval setting is applied.
```yaml
attrs:
  id: TC-REM-003
  parent:
    - SCHED-SRS-010
  method: test
  status: planned
```n
## TC-REM-004

[TEST] Deny notification permission on a fresh install, check that the banner links to device settings and that all other functions work.
```yaml
attrs:
  id: TC-REM-004
  parent:
    - SCHED-SRS-016
  method: demonstration
  status: planned
```n
## TC-REM-005

[TEST] Measure idle memory on the reference mobile device for one hour and check that it stays below 50 MB with no persistent background process.
```yaml
attrs:
  id: TC-REM-005
  parent:
    - SCHED-SRS-015
  method: test
  status: planned
```n