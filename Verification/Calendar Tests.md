Verification cases for the Calendar module.

# Calendar Tests

## TC-CAL-001

[TEST] Open each of the day, week, month and agenda views, restart the application, and check that the last active view is shown.
```yaml
attrs:
  id: TC-CAL-001
  parent:
    - SCHED-SRS-001
  method: test
  status: planned
```n
## TC-CAL-002

[TEST] Create an event with only a title and a start time, then create one with all optional fields, and check that both are stored.
```yaml
attrs:
  id: TC-CAL-002
  parent:
    - SCHED-SRS-002
  method: test
  status: planned
```n
## TC-CAL-003

[TEST] Create DAILY, WEEKLY, MONTHLY and YEARLY events with UNTIL and COUNT, and check that the displayed instances match the rule.
```yaml
attrs:
  id: TC-CAL-003
  parent:
    - SCHED-SRS-003
  method: test
  status: planned
```n
## TC-CAL-004

[TEST] Import an .ics file twice and check that the second import creates no duplicate events. Export the calendar and re-import it in a third-party tool.
```yaml
attrs:
  id: TC-CAL-004
  parent:
    - SCHED-SRS-004
  method: test
  status: planned
```n
## TC-CAL-005

[TEST] On the reference device, navigate between months 100 times and check that the 95th percentile of rendering time is below 300 ms.
```yaml
attrs:
  id: TC-CAL-005
  parent:
    - SCHED-SRS-011
  method: test
  status: planned
```n