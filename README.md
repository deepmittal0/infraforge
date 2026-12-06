# InfraForge — Infrastructure Drift Lab

![Project illustration](assets/project-illustration.jpg)

## Problem and solution
Compares desired and observed replica configurations and reports service-level drift.

## Quick start
Python 3.11+; standard library only.

```bash
python drift.py
python -m unittest discover -s tests
```

## Limitations
No Terraform provisioning or AWS deployment is performed by this baseline.

All bundled examples are synthetic.
