# Unit 41 – Exam IV Mock Practical Exam

## Overview

This mock practical exam will help you prepare for the final exam by applying the Python programming concepts learned throughout NACA-120.

## Competencies Assessed

- Implement and call functions.
- Use conditional statements and loops.
- Store and manipulate records using lists and dictionaries.
- Validate input using regular expressions (Regex).
- Implement recursive functions with an appropriate base case.
- Handle exceptions using `try` and `except`.
- Verify program correctness using provided automated unit tests.

## Important Instructions

- Read all instructions carefully before beginning.
- Test your code every time you make a meaningful change.
- Only validate input when instructed. There are no extra points for additional validation.
- Only re-prompt the user when instructed to do so.
- Do not modify or delete predefined code or functions.

## Introduction

Electronic Arts (EA), a gaming company, is launching a game store on the RIT campus. The store will sell games to students, faculty, and alumni. EA would like to track all game sales made at the store.

Your professor has recommended you to EA's CEO to develop a Python application that manages these sales records.

## Getting Started

1. Accept the mock exam through Classroom50 using the link provided in myCourses.
2. Clone the mock exam repository to your local machine.
3. Open the repository in Visual Studio Code.
4. Review the provided code and comments in `ea_rit.py`.
5. Install pytest using the instructions in the Automated Testing with pytest section below.
6. Complete the required functions in the areas marked for student code.
7. Run the provided tests as you complete each function.

## Provided Files

| File | Description |
|---|---|
| `README.md` | Mock practical exam instructions. |
| `ea_rit.py` | Python starter file containing predefined code and functions to complete. |
| `test_ea_rit.py` | Provided pytest test suite containing 37 test cases covering all nine functions, including the predefined functions. |

## Predefined Code

The following code is provided for you. Do not modify it.

| Variable or Function | Description |
|---|---|
| `games_records` | A list that stores all game sales records. |
| `display_menu()` | Displays the available menu options. |
| `menu_selection()` | Displays the menu, prompts the user for a choice, validates the choice, and returns it. |

### Menu Options

```text
Menu Options:
1. Create a new sale
2. Remove a record
3. Show all sales
4. Filter sale by platform
5. Exit
```

## Implementation Requirements

Complete all seven functions in `ea_rit.py`.

### 1. `is_valid_date(date)`

- Use regular expressions to determine whether the provided date matches the `MM-DD-YYYY` format.
- Return `True` if the date matches the required format; otherwise, return `False`.
- You are only required to validate the format, not whether the date exists on a calendar.

### 2. `create_sale()`

1. Prompt the user for the name of the game, game platform, date of sale, and cost of the game.
2. Use `is_valid_date(date)` to validate the date. If invalid, re-prompt for the date until it matches the required format.
3. Create a dictionary representing the sale using the following keys:

   | Key | Description |
   |---|---|
   | `name` | Name of the game |
   | `platform` | Game platform |
   | `date` | Date of sale |
   | `cost` | Cost of the game (numeric value) |

4. Add the dictionary to `games_records`.
5. Display a confirmation message.

**Sample Output**

```text
Enter your choice (1-5): 1
Enter the name of the game: Cyberpunk 2077
Enter the platform of the game: PC
Enter the date of sale (MM-DD-YYYY): 12-15-2022
Enter the cost of the game: 49.99
Sale record created successfully.
```

### 3. `remove_record()`

- Prompt the user for the name and platform of the game sale to remove.
- Remove a record that matches both the name and platform from `games_records`.
- Inform the user if no matching record is found.

**Sample Output**

```text
Enter your choice (1-5): 2
Enter the name of the game to remove: Fifa
Enter the platform of the game to remove: XBOX
Record removed successfully.
```

### 4. `show_sales()`

- Display all records in `games_records`.
- If the list is empty, display `The list is currently empty.`

**Sample Output**

```text
Enter your choice (1-5): 3
{'name': 'Cyberpunk 2077', 'platform': 'PC', 'date': '12-15-2022', 'cost': 49.99}
{'name': 'Fifa', 'platform': 'XBOX', 'date': '12-12-2023', 'cost': 50.99}
```

### 5. `filter_by_platform_rec(record_list, target, filtered_list)`

This function accepts three parameters:

| Parameter | Description |
|---|---|
| `record_list` | List of game sales records to search. |
| `target` | Target platform to search for. |
| `filtered_list` | List that collects records matching the target platform. |

- Use recursion to search `record_list` for records matching `target`.
- Add each matching record to `filtered_list`.
- Implement an appropriate base case to terminate the recursion.
- Do not permanently remove records from `games_records` when filtering.

### 6. `filter_by_platform()`

- Prompt the user for the target platform.
- Initialize an empty list to store matching records.
- Call `filter_by_platform_rec(record_list, target, filtered_list)` to recursively search the game sales records.
- Display the matching records.

**Sample Output**

```text
Enter your choice (1-5): 4
Enter the name of the target platform to filter by: XBOX
Filtered records for platform 'XBOX':
{'name': 'Fifa', 'platform': 'XBOX', 'date': '12-12-2023', 'cost': 50.99}
```

### 7. `main()`

- Remove the `pass` statement if present.
- Use `try` and `except` for exception handling. Display `Invalid action!` in the exception handler.
- Within the `try` section, call `menu_selection()` and perform the appropriate action based on the returned choice.

| Choice | Action |
|---|---|
| 1 | Call `create_sale()`. |
| 2 | Call `remove_record()`. |
| 3 | Call `show_sales()`. |
| 4 | Call `filter_by_platform()`. |
| 5 | Display an appropriate exit message and terminate the program. |

- Continue displaying the menu until the user selects Exit.

## Program Entry Point

Ensure that `main()` is called only when the Python file is executed directly. Retain the predefined main check if it is already provided.

```python
if __name__ == "__main__":
    main()
```

## Manual Testing

Run your program using:

```bash
python ea_rit.py
```

Before submitting, verify that you can:

- [ ] Create multiple game sales records.
- [ ] Reject an incorrectly formatted date and re-prompt for it.
- [ ] Display all sales, including the empty-list case.
- [ ] Filter sales recursively by platform without losing original records.
- [ ] Remove a matching record and handle a record that does not exist.
- [ ] Handle exceptions and exit the program correctly.

## Automated Testing with pytest

The provided `test_ea_rit.py` file contains 37 automated test cases to help you verify your entire mock practical exam. You are not required to write your own unit tests. Do not modify or delete the provided test file.

Run the following commands in the Visual Studio Code terminal from the root of your mock exam repository.

### 1. Install pytest

```bash
python -m pip install pytest
```

Verify that pytest is installed:

```bash
python -m pytest --version
```

### 2. Run the Entire Test Suite

```bash
python -m pytest -v
```

The `-v` option displays the name and result of each test. For a shorter report with abbreviated failure details, use:

```bash
python -m pytest -v --tb=short
```

### 3. Test Individual Functions

You do not need to complete the entire exam before running tests. Use the `-k` option to select tests by name as you complete each function.

| Function | Command |
|---|---|
| `is_valid_date()` | `python -m pytest -v -k "valid_date"` |
| `create_sale()` | `python -m pytest -v -k "create_sale"` |
| `remove_record()` | `python -m pytest -v -k "test_remove"` |
| `show_sales()` | `python -m pytest -v -k "show_sales"` |
| `filter_by_platform_rec()` | `python -m pytest -v -k "recursive_filter"` |
| `filter_by_platform()` | `python -m pytest -v -k "filter_by_platform or filter_no_matches"` |
| `main()` | `python -m pytest -v -k "test_main"` |

The `-k` option matches test names, which may differ from the names of the functions being tested. Tests that depend on other functions may require those functions to be completed first.

### 4. Understand Your Test Results

- `PASSED`: The implementation satisfies the condition being tested.
- `FAILED`: The implementation does not satisfy the condition being tested. Review the failure details, correct your code, and run the tests again.
- `deselected`: The test was not selected by your `-k` filter. This is not a failure.

Some tests will pass even before you begin because predefined functions are already implemented and some empty functions satisfy particular test conditions. Other tests will fail until you complete the required functions.

Your goal is to have all 37 tests pass before submitting:

```text
37 passed
```

Passing all tests does not replace reviewing the exam requirements or manually testing your program. You must still use the required programming concepts, including regular expressions and recursion.

## Submission

1. Save your completed `ea_rit.py` file.
2. Run the entire pytest suite and manually test your program against the requirements and sample outputs.
3. Commit and push your changes to your mock exam repository.
4. Verify that your latest changes are available in the remote repository.
