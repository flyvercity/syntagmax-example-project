Design elements of the Reminder module.

# Reminder Module

## ARCH-REM-001 Reminder scheduler

[ARCH] The reminder scheduler **shall** compute trigger times from reminder offsets and register them with the native scheduling API of each platform through a platform adapter. It **shall not** run a persistent background service.
```yaml
attrs:
  id: ARCH-REM-001
  parent:
    - SCHED-SRS-008
    - SCHED-SRS-009
    - SCHED-SRS-015
  component: Reminder Module
  status: approved
```n
## ARCH-REM-002 Notification action handler

[ARCH] The notification action handler **shall** attach the Snooze and Dismiss actions to every delivered notification and re-register a snoozed reminder with the configured interval.
```yaml
attrs:
  id: ARCH-REM-002
  parent:
    - SCHED-SRS-010
  component: Reminder Module
  status: approved
```n
## ARCH-REM-003 Permission manager

[ARCH] The permission manager **shall** request notification permission when the first reminder is created, and **shall** expose a denied state that the interface renders as a banner linking to the device settings.
```yaml
attrs:
  id: ARCH-REM-003
  parent:
    - SCHED-SRS-016
  component: Reminder Module
  status: approved
```n