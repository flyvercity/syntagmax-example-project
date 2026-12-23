Deliberately broken design elements.

[ARCH] Design element that points to a requirement that does not exist. Expected: broken reference error.
```yaml
attrs:
  id: ARCH-CAL-099
  parent:
    - SCHED-SRS-999
  component: Calendar Module
  status: draft
```

[ARCH] Design element with no component. Expected: missing mandatory attribute error.
```yaml
attrs:
  id: ARCH-CAL-098
  parent:
    - SCHED-SRS-002
  status: draft
```
