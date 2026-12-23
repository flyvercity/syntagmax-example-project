This document lists the stakeholder needs for Personal Scheduler version 1.0. Each need is a parent of one or more system requirements (`SCHED-SRS`) and is written from the viewpoint of the user profiles described in the system specification.

# Calendar

## CAL-STK-001

[STK] As a user, I want to see all my commitments in the view that suits the moment (day, week, month, agenda) and find the same view on next launch.
```yaml
attrs:
  id: CAL-STK-001
  stakeholder:
    - professional
    - student
    - freelancer
    - general
```

## CAL-STK-002

[STK] As a user, I want to quickly record an appointment with just a title and a time.
```yaml
attrs:
  id: CAL-STK-002
  stakeholder:
    - professional
    - student
    - freelancer
    - general
```

## CAL-STK-003

[STK] As a user, I want to describe appointments that repeat (classes, weekly meetings, birthdays) once instead of entering each occurrence.
```yaml
attrs:
  id: CAL-STK-003
  stakeholder:
    - professional
    - student
```

## CAL-STK-004

[STK] As a user, I want to move my calendar in and out of other calendar tools without retyping events or creating duplicates.
```yaml
attrs:
  id: CAL-STK-004
  stakeholder:
    - professional
    - freelancer
```
# Tasks

## TASK-STK-001

[STK] As a user, I want to capture actionable to-do items with a due date, a priority and free-form tags.
```yaml
attrs:
  id: TASK-STK-001
  stakeholder:
    - professional
    - student
    - freelancer
    - general
```

## TASK-STK-002

[STK] As a user, I want to organize tasks into my own named lists, such as one per course or per client.
```yaml
attrs:
  id: TASK-STK-002
  stakeholder:
    - student
    - freelancer
```

## TASK-STK-003

[STK] As a user, I want to check off finished tasks, keep them out of the way, and bring them back if I was wrong.
```yaml
attrs:
  id: TASK-STK-003
  stakeholder:
    - professional
    - student
    - freelancer
    - general
```
# Reminders

## REM-STK-001

[STK] As a user, I want to be reminded about any event or task a chosen amount of time before it happens.
```yaml
attrs:
  id: REM-STK-001
  stakeholder:
    - professional
    - student
    - freelancer
    - general
```

## REM-STK-002

[STK] As a user, I want to receive reminders even when the application is closed.
```yaml
attrs:
  id: REM-STK-002
  stakeholder:
    - professional
    - student
    - general
```

## REM-STK-003

[STK] As a user, I want to postpone a reminder for a short time or dismiss it directly from the notification.
```yaml
attrs:
  id: REM-STK-003
  stakeholder:
    - professional
    - student
    - freelancer
    - general
```

## REM-STK-004

[STK] As a user, I want to keep using the application when I decline notification permission, and be told how to enable it later.
```yaml
attrs:
  id: REM-STK-004
  stakeholder:
    - general
```
# Performance

## PERF-STK-001

[STK] As a user, I want to navigate between calendar months without waiting.
```yaml
attrs:
  id: PERF-STK-001
  stakeholder:
    - professional
    - student
    - freelancer
    - general
```

## PERF-STK-002

[STK] As a user, I want to find any event or task by typing a few letters.
```yaml
attrs:
  id: PERF-STK-002
  stakeholder:
    - professional
    - student
    - freelancer
```

## PERF-STK-003

[STK] As a user, I want to not have the application drain my phone memory or battery while idle.
```yaml
attrs:
  id: PERF-STK-003
  stakeholder:
    - general
```
# Security and Privacy

## SEC-STK-001

[STK] As a user, I want to keep my schedule unreadable to anyone who gets hold of my device.
```yaml
attrs:
  id: SEC-STK-001
  stakeholder:
    - professional
    - freelancer
    - general
```

## SEC-STK-002

[STK] As a user, I want to use cloud sync without trusting the sync provider with readable data.
```yaml
attrs:
  id: SEC-STK-002
  stakeholder:
    - professional
    - freelancer
    - general
```

## SEC-STK-003

[STK] As a user, I want to know what happens to my synchronized data when I stop using sync or delete my account.
```yaml
attrs:
  id: SEC-STK-003
  stakeholder:
    - general
```