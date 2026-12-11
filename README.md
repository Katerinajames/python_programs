**first.py**


This Python program begins by displaying the message "Hello world". 
Afterwards, it prompts the user to enter their name and greets them with a personalized message.


**dark_outside.py**


This program prompts the user to answer if it’s dark outside and then, 
according to their answer, a message is printed on the screen.


**age.py**

This is a simple Python script that prompts the user to enter their age, tries to convert the input to an integer, checks whether the age is between 18 and 22 (inclusive), prints an appropriate message, and catches non-numeric input with an error message.


**print message**


This Python program prints the message   "Emma's room!!!Keep out!!" ten times 

**while_loop.py**

This is a classic  while loop demo. Here’s what it does, step by step:

1.hippos starts at 0 and answer is initialized to "y" so the loop runs at least once.

2.Every time the loop body executes:

    It adds 1 to the hippo count.
    It prints the current total (e.g. 1 balancing hippos!, 2 balancing hippos!, …).
    It asks the user whether to continue.

3.The loop keeps repeating only while the user types exactly "y".
4.Any other input (n, no, empty string, etc.) makes the condition answer == "y" false and the loop ends.

**animal_quiz.py**

A simple Python quiz game where users guess the correct animal based on the given questions.

**seconds_per_day.py**

A simple Python program that calculates and prints the number of  seconds in a day 



**seconds_function_parameter.py**

A simple Python program that calculates the total number of seconds for a given number of days, using the function `seconds(days)`.




**password_picker.py**

 A simple Python program that generates random, human-readable passwords by combining adjectives, nouns, numbers, and special characters.

## Features

- Generates easy-to-remember passwords
- Uses random adjectives and nouns
- Includes a number and a special character
- Simple and lightweight



**Parking Charging Place Checker**

A simple Python program that checks whether a parking space is a charging place based on a specific rule.

## Description

The program asks the user for two positive integers:
- `k`
- the parking place number (`parking_place`)

It then checks if the parking place satisfies the following condition:

- The place number is divisible by `k`
- **and** it is **not** divisible by `k + 1`

If the condition is true, the program prints `Yes`, otherwise it prints `No`.



# Employee Payroll Hierarchy (Python OOP Example)

A classic object-oriented programming example demonstrating **inheritance**, **polymorphism**, and **abstract methods** in Python.

## Class Hierarchy

Employee (abstract base) ├── SalariedEmployee ├── HourlyEmployee ├── CommissionEmployee │ └── BasePlusCommissionEmployee


### Classes

| Class                        | Description                                      | Earnings Calculation                  |
|-----------------------------|--------------------------------------------------|---------------------------------------|
| `Employee`                  | Abstract base class                              | Not implemented                       |
| `SalariedEmployee`          | Fixed weekly salary                              | `salary`                              |
| `HourlyEmployee`            | Paid by the hour (with overtime)                 | wage × hours (1.5× after 40 hours)    |
| `CommissionEmployee`        | Paid by commission on sales                      | `gross_sales × commission_rate`       |
| `BasePlusCommissionEmployee`| Base salary + commission                         | `base_salary + (sales × rate)`        |

## Features

- Proper inheritance and method overriding
- Input validation with clear error messages
- Polymorphism (processing different employee types uniformly)
- Clean getters / setters
- Readable string representation (`__str__`)


Requirements

    Python 3.6+

License

Free to use for educational purposes.









