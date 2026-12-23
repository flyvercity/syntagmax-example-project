Design elements of the Task module.

# Task Module

## ARCH-TASK-001 Task and list repository

[ARCH] The task repository **shall** store tasks and named lists in the local database, protect the default Inbox list from deletion and renaming, move completed tasks to an archive flag instead of deleting them, and reserve a nullable `parent_id` column that no user interface exposes in version 1.0.
```yaml
attrs:
  id: ARCH-TASK-001
  parent:
    - SCHED-SRS-005
    - SCHED-SRS-006
    - SCHED-SRS-007
    - SCHED-SRS-019
  component: Task Module
  status: approved
```n