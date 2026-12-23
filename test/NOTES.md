# Lab 3 - Task 2 Notes

## (a) GET /students/NOPE

Command:
```powershell
curl.exe -i localhost:8000/students/NOPE

## Lab 09 - SOLID Principles

### Task 2: Single Responsibility Principle (SRP)

The original export_report() function had four responsibilities:

1. Selecting the requested export format.
2. Generating CSV content.
3. Generating JSON content.
4. Writing content to a file.

I separated CSV generation into to_csv() and JSON generation into
to_json(). This makes each function responsible for one task.
