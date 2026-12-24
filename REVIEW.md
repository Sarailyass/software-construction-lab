# Code Review - Task 5

## 1. top_student() - Zero percentage
If all students have 0% marks, the function returns an empty string instead of the student's name.
Fix: Handle the first student correctly, even when the percentage is zero.

## 2. Empty class handling
top_student() returns an empty string and class_average() raises ZeroDivisionError when marks is empty.
Rule 2 requires both functions to raise ValueError.
Fix: Check whether marks is empty before processing.

## 3. honour_list() - Mutable default argument
The default names list is shared between function calls. Names from earlier calls can appear in later results.
Fix: Use None as the default and create a new list inside the function.

## Ruff check
Command: ruff check .
Result: Ruff found 21 issues. It detected the mutable default argument in honour_list() (B006), but did not detect the zero-percentage or empty-class logic problems. The remaining issues were in other existing files.
