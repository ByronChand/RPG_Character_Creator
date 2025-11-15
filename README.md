⭐ RPG Character Creator

A Python function that builds a formatted character sheet for a role-playing game.
The function validates player input, enforces stat rules, and outputs a clean stat display using special dot symbols.

📘 Overview

This project reinforces core Python fundamentals:

Functions

Conditional logic

Lists and iteration

Type validation

String formatting

Working with automated tests (TDD)

🧩 Function Description
Function Name

create_character

Parameters
Parameter	Type	Description
name	str	Character name (no spaces, ≤10)
strength	int	Strength stat (1–4)
intelligence	int	Intelligence stat (1–4)
charisma	int	Charisma stat (1–4)

✔️ Validation Rules

Name Validation

The function returns an error message if:

❌ Name is not a string
"The character name should be a string"

❌ Name is longer than 10 characters
"The character name is too long"

❌ Name contains spaces
"The character name should not contain spaces"

Stat Validation

Each stat must follow these rules:

❌ One or more stats is not an integer
"All stats should be integers"

❌ One or more stats is less than 1
"All stats should be no less than 1"

❌ One or more stats is greater than 4
"All stats should be no more than 4"

❌ The total stat points is not exactly 7
"The character should start with 7 points"

🖨️ Output Format

If all validations pass, the function returns a formatted 4-line character sheet:

<name>
STR ●●●●○○○○○○
INT ●●○○○○○○○○
CHA ●○○○○○○○○○


● (full dot) = stat points

○ (empty dot) = empty points to reach 10

📘 Example
Code
create_character("ren", 4, 2, 1)

Output
ren
STR ●●●●○○○○○○
INT ●●○○○○○○○○
CHA ●○○○○○○○○○

🎯 Purpose of the Project

This lab helps build confidence with:

Crafting clean, structured conditional logic

Handling multiple validation paths

Using list operations (all, any) effectively

Building multi-line formatted strings

Understanding autograded testing environments