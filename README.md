# Python Programming – Theory Notes

## 1. Functions

**Definition:** A function is a reusable block of code that performs a specific task.

**Why are functions used?**
- To avoid code repetition.
- To improve readability.
- To make programs easier to maintain.

**Important terms:**
- **Function Definition:** Creating a function using `def`.
- **Function Call:** Executing a function.
- **Parameters:** Variables that receive values.
- **Arguments:** Actual values passed to a function.
- **Return:** Sends a result back from a function.

**Example:** A greeting function that displays "Hello" whenever it is called.

## 2. Lists

**Definition:** A list stores multiple values in a single variable. Lists are ordered and mutable (changeable).

**Why are lists used?**
- To store multiple values.
- To process data using loops.
- To manage collections of information.
- Commonly used in DSA, AI/ML, web development and data science.

**Important operations:**
- **Indexing:** Accessing an element using its position.
- **Slicing:** Extracting a portion of a list.
- **append():** Adds an element at the end.
- **insert():** Adds an element at a specified position.
- **remove():** Removes a specified value.
- **pop():** Removes an element by position or removes the last element by default.
- **sort():** Arranges elements in ascending order by default.
- **count():** Counts occurrences of an element.
- **len():** Finds the number of elements.

**Negative Indexing:** Accesses elements from the end of a list. For example, -1 refers to the last element.

**Applications:**
- Finding highest, second-highest and lowest marks.
- Calculating total and average marks.
- Counting elements.
- Storing student records.
- Finding toppers and low scorers.

## 3. Strings

**Definition:** A string is a sequence of characters enclosed in single or double quotation marks.

**Important operations:**
- **Indexing:** Accesses individual characters.
- **Slicing:** Extracts part of a string.
- **upper():** Converts text into uppercase.
- **lower():** Converts text into lowercase.
- **capitalize():** Converts the first character to uppercase.
- **len():** Counts the number of characters.
- **replace():** Replaces specified text.
- **startswith():** Checks whether a string starts with specific text.
- **endswith():** Checks whether a string ends with specific text.
- **in operator:** Checks whether a word or character exists in a string.

**Example:** Storing a student's name, converting it to uppercase and checking whether a particular word exists.

## 4. Dictionaries

**Definition:** A dictionary stores data in key-value pairs.

**Example:** Storing student names as keys and their marks as values.

**Important points:**
- Keys must be unique.
- Values can be repeated.
- Keys and values are separated by a colon.
- String keys require quotation marks.
- Integer keys do not require quotation marks.
- Dictionaries are mutable.

**Important methods:**
- **keys():** Returns all keys.
- **values():** Returns all values.
- **items():** Returns key-value pairs.
- **get():** Retrieves a value using a key.
- **update():** Updates existing data or adds new data.
- **pop():** Removes a specified key-value pair.

**Applications:**
- Finding student toppers and low scorers.
- Calculating average marks.
- Finding student details using names or marks.
- Identifying distinction students.
- Updating and deleting student records.
- Displaying student names and marks using loops.

## 5. File Handling
Definition: File handling is used to create, read, write and modify files using Python.

File modes:

r (Read): Reads existing file content without modifying it.

w (Write): Writes content and replaces existing content.

a (Append): Adds new content at the end without deleting existing content.

x (Create): Creates a new file and raises an error if the file already exists.

Important methods:

read(): Reads the entire file content.

readline(): Reads one line at a time.

readlines(): Reads all lines and returns them as a list.

write(): Writes content into a file.

Other important points:

Files can contain multiple lines.

Lines can be counted by reading the file and counting line entries.

Character counting includes letters, spaces and newline characters when they are present in the data.

The with statement helps manage files and closes them automatically.

Applications: Storing student details, reading records, writing reports and saving program results.

6. Exception Handling

Definition: Exception handling is used to manage runtime errors and prevent unexpected program termination.

Important keywords:

try: Contains code that may generate an error.

except: Handles the error if an exception occurs.

else: Executes when no exception occurs in the try block.

finally: Executes whether an exception occurs or not.

raise: Manually generates an exception when a specific condition is not satisfied.

Example: If a program expects an integer but the user enters text such as "abc", exception handling can manage the ValueError instead of allowing the program to terminate unexpectedly.

7. Object-Oriented Programming (OOP)

Definition: OOP is a programming approach based on classes and objects.

Important concepts:

Class: A blueprint used to create objects.

Object: An instance of a class.

Attribute: A variable belonging to a class or object.

Method: A function defined inside a class.

init(): A special method used to initialize objects.

self: Refers to the current object.

pass: An empty placeholder statement.

Example: A Student class containing student name, age, marks and a method to display student details.

Four Pillars of OOP

1. Encapsulation

Wrapping data and methods together inside a class and controlling access to the data.

Example: A set_marks() method validates student marks before updating them.

2. Inheritance

A child class acquires properties and methods from a parent class.

Example: A Student class inherits name and age from a Person class.

super(): Used to access parent-class methods and constructors.

3. Polymorphism

One interface or method can behave differently in different situations.

Example: Different animals produce different sounds, such as a dog barking and a cow mooing.

4. Abstraction

Hiding implementation details and showing only essential features.

Example: Driving a car without needing to understand the internal working of its engine.

Types of Inheritance

Single Inheritance: One child class inherits from one parent class.

Multiple Inheritance: One child class inherits from two or more parent classes.

Multilevel Inheritance: A class inherits from another derived class, forming a chain.

Hierarchical Inheritance: Multiple child classes inherit from one parent class.

Hybrid Inheritance: A combination of two or more types of inheritance.

Other OOP Concepts

Method Overriding: A child class provides its own implementation of a method already defined in its parent class.

Method Overloading: Using the same method name with different parameter combinations. Python does not directly support traditional method overloading, but similar behaviour can be achieved using default arguments and *args.

Method Resolution Order (MRO): The order in which Python searches classes for a method, especially in multiple inheritance.

8. Modules and Packages

Module: A Python file containing functions, classes and variables that can be imported and reused in another Python program.

Example: The math module provides mathematical functions such as square root and power.

Package: A folder containing related Python modules used to organize code.

Uses:

Organizes code neatly.

Improves code reusability.

Makes large projects easier to maintain.

Groups related modules together.

9. Advanced Functions in Python

*1. args

Allows a function to accept any number of positional arguments.

Example: A function that accepts and adds multiple numbers.

**2. kwargs

Allows a function to accept any number of keyword arguments in key-value form.

Example: A function that accepts student name, age and marks as named arguments.

3. Lambda Function

A small anonymous function that can accept multiple arguments but contains only one expression.

Example: Calculating the square of a number.

4. map()

Applies a given function to every element in an iterable.

Example: Doubling the marks of all students in a list.

5. filter()

Selects only those elements that satisfy a given condition.

Example: Selecting students who scored above 80 marks.

6. reduce()

Combines all elements of an iterable into a single result.

Example: Calculating the total of all numbers in a list.

7. Recursion

A technique in which a function calls itself until a stopping condition is met.

Example: Calculating factorial and Fibonacci numbers.

8. Iteration

The process of accessing elements one by one, usually through loops.

Example: Accessing every element in a list using a for loop.

9. Iterator

An object that allows elements to be accessed one at a time.

Example: Lists, tuples and strings can be traversed using iterators.

10. Generator

A special type of function that produces values one at a time using the yield keyword instead of returning all values at once.

Example: Generating a sequence of numbers.

11. Decorator

A function used to modify or extend the behaviour of another function without changing its original code.

Example: Measuring the execution time of a function.

12. Closure

An inner function that remembers variables from its enclosing function even after the outer function has finished executing.

Example: A function that remembers a previously stored value.

10. Comprehensions

Definition: Comprehensions provide a shorter way to create collections using a single expression.

Types:

List Comprehension: A short way to create a list using an iterable.

Conditional List Comprehension: Creates a list containing only elements that satisfy a condition.

Dictionary Comprehension: Creates a dictionary in a single expression.

Set Comprehension: Creates a set containing unique elements.

Generator Expression: Creates a generator using parentheses instead of square brackets.

Examples:

List comprehension: Creating squares of numbers.

Conditional list comprehension: Selecting even numbers.

Dictionary comprehension: Storing numbers and their squares as key-value pairs.

Set comprehension: Extracting unique values.

Generator expression: Generating squares one at a time.

11. Virtual Environment

Definition: A virtual environment is an isolated Python environment that keeps project-specific packages separate from other projects.

Uses:

Prevents package conflicts.

Manages dependencies separately.

Keeps projects organized.

Allows different projects to use different package versions.

12. Basic Python Programs and Concepts

1. Sum of Numbers from 1 to 10

Uses a total variable initialized to zero and a for loop to add numbers from 1 to 10.

Example: The final sum is 55.

2. Multiplication Table

Takes a number as input and uses a for loop to multiply it by numbers from 1 to 10.

Example: The multiplication table of 5 gives results from 5 to 50.

3. Sum of Even Numbers from 1 to 20

Uses a loop with a step of 2 to access even numbers and calculates their total.

Example: The final sum is 110.

4. Sum of Odd Numbers from 1 to 20

Uses a loop with a step of 2, starting from 1, to calculate the sum of odd numbers.

Example: The final sum is 100.

5. Count Even Numbers from 1 to 100

Uses a loop and a counter variable to count numbers divisible by 2.

Example: There are 50 even numbers between 1 and 100.
1. break
- Terminates the entire loop immediately.
- Execution continues after the loop.
- Used when you want to stop looping
2. continue
- Skips the current iteration.
- Moves to the next iteration.
- The loop does not terminate.