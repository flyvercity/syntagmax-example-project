Verification cases for the Task module.

# Task Tests

## TC-TASK-001

[TEST] Create a task with every optional attribute and one with only a title, and check the default priority is Normal.
```yaml
attrs:
  id: TC-TASK-001
  parent:
    - SCHED-SRS-005
  method: test
  status: planned
```n
## TC-TASK-002

[TEST] Create, rename, reorder and delete lists. Delete a non-empty list once by moving its tasks to Inbox and once by deleting them. Check that Inbox cannot be renamed or deleted.
```yaml
attrs:
  id: TC-TASK-002
  parent:
    - SCHED-SRS-006
  method: test
  status: planned
```n
## TC-TASK-003

[TEST] Complete a task, check that it appears in the archived view, restore it, and check that it is pending again.
```yaml
attrs:
  id: TC-TASK-003
  parent:
    - SCHED-SRS-007
  method: test
  status: planned
```n
## TC-TASK-004

[TEST] Inspect the database schema for the reserved parent_id field and the user interface for the absence of any subtask control.
```yaml
attrs:
  id: TC-TASK-004
  parent:
    - SCHED-SRS-019
  method: inspection
  status: planned
```n