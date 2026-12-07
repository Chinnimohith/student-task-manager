# Control-Flow Testing

## Objective

Control-flow testing verifies the decision paths within the Student Task Manager application.

## Tested Decision Paths

| Decision | True Path | False Path |
|---|---|---|
| Task name is empty | Raise ValueError | Add task |
| Add Task button clicked | Process input | Wait for input |
| Task list is empty | Display information message | Display tasks |
| Task is completed | Display Completed status | Display Pending status |
| Complete button clicked | Complete task | Leave task unchanged |
| Delete button clicked | Delete task | Leave task unchanged |

## Coverage Results

- Total automated tests: 22
- Passed tests: 22
- Total statements: 63
- Statement coverage: 100%
- Total branches: 14
- Branch coverage: 100%
- Missing statements: 0
- Partial branches: 0

## Conclusion

The automated test suite achieved 100% statement and branch coverage across app.py, database.py, and task_manager.py. The results exceed the original coverage target of 85%. Full coverage does not guarantee the absence of defects.
