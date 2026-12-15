# webhook-payload-parser

## Maintenance & Governance
- **Parser Module:** [parser.py](./parser.py) returns normalized event status with timeout and retry defaults.
- **Dependency Automation:** Configured via `.github/dependabot.yml`for weekly `pip`checks.
- **Code Ownership:** Enforced via `.github/CODEOWNERS`.
- **CI Smoke Test:** Verified on every push via `.github/workflows/check.yml`.
