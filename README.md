# Smart Canteen Order and Stock Management

## Problem statement
Process customer orders, calculate bills, update inventory, reject unavailable quantities and summarize sales and remaining stock.

## Objectives
- Understand the problem and identify its inputs and outputs.
- Apply basic Python variables, data types, operators, conditions and loops.
- Use lists, nested lists, strings or tuples where appropriate.
- Produce a clear result and test normal and invalid cases.

## Assumptions
- This is an educational simulation, not a live institutional or commercial system.
- The program stores menu names, prices and stock counts in parallel lists and uses tuples for order lines. Initial sample stock and prices are illustrative. Repeated product lines are counted cumulatively during validation so the same stock cannot be oversold.
- Inputs are entered in the format requested by the program.
- The program uses only core Python; no external packages are required.

## Algorithm
1. Start the program.
2. Read the required input values.
3. Validate the values where applicable.
4. Process the data using the stated rules.
5. Display the calculated result or detected issues.
6. End.

## Pseudocode
```text
START
READ required input
VALIDATE input
IF input is valid
    PROCESS using conditions, loops and collections
    DISPLAY result
ELSE
    DISPLAY an error message
END IF
STOP
```

## Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Read input]
    B --> C[Validate input]
    C --> D[Process using Python conditions and loops]
    D --> E[Display result]
    E --> F([End])
```

## Python source code
Run `main.py`. The program is interactive and asks for its input.

## Test cases
Automated checks are included in `test_cases.py`. Run:
```bash
python test_cases.py
```

## Conclusion
This project demonstrates how a real-world style problem can be represented as inputs, rules, decisions and outputs using introductory Python programming concepts. Review the assumptions and sample test results before submission.
