# Defect Log

## Project: Student Task Manager

## Objective

Record identified defects, corrective actions, and retesting results.

## Identified Defects

| Defect ID | Description | Severity | Status |
|---|---|---|---|
| D001 | Incorrect application file path in system and acceptance tests caused seven GitHub Actions test failures. | High | Fixed locally |

## Corrective Action

Updated test_system.py and test_acceptance.py to use an absolute application path with pathlib.

## Retesting Results

- Total tests: 22
- Passed: 22
- Failed: 0
- Statement coverage: 100%
- Branch coverage: 100%
- Local retesting: Successful
- GitHub Actions retesting: Pending

## Conclusion

The file-path issue was corrected and all 22 automated tests passed locally. Remote verification is pending.
