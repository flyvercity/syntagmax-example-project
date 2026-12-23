Design elements of the Calendar module. Each element is a child of the system requirements it implements.

# Calendar Module

## ARCH-CAL-001 View renderer

[ARCH] The view renderer **shall** draw the day, week, month and agenda views from a single virtualized list component, persist the active view in application settings, and prefetch the adjacent month on navigation so that the 300 ms rendering budget is met.
```yaml
attrs:
  id: ARCH-CAL-001
  parent:
    - SCHED-SRS-001
    - SCHED-SRS-011
  component: Calendar Module
  status: approved
```n
## ARCH-CAL-002 Event store and recurrence engine

[ARCH] The event store **shall** keep one row per event with an optional RFC 5545 recurrence rule. A recurrence engine **shall** expand rule instances only for the queried time window and **shall** never persist expanded instances.
```yaml
attrs:
  id: ARCH-CAL-002
  parent:
    - SCHED-SRS-002
    - SCHED-SRS-003
  component: Calendar Module
  status: approved
```n
## ARCH-CAL-003 iCalendar exchange service

[ARCH] The iCalendar service **shall** parse and write .ics files and **shall** merge imported events by UID, updating an existing event instead of creating a duplicate.
```yaml
attrs:
  id: ARCH-CAL-003
  parent:
    - SCHED-SRS-004
  component: Calendar Module
  status: draft
```n