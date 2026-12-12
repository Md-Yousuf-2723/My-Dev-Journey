
# Numbers and Mathematical Operations in Python

> [!abstract] What will we learn?
>
> 1. Python's numerical capabilities
> 2. Different numerical data types
> 3. Arithmetic operators and operator precedence
> 4. Type conversion and operator overloading
> 5. Python's arbitrary-precision integers
> 6. `str()`, `repr()` and `print()`
> 7. Comparison operators and their differences
> 8. Boolean values as numbers
> 9. Logical operators
> 10. Mathematical functions using the `math` module
> 11. Floating-point precision and its limitations
> 12. Complex numbers and their operations
> 13. Binary, octal and hexadecimal number systems
> 14. Bitwise operations, left shift and right shift
> 15. `sqrt()` and `pow()`
> 16. Decimal precision using the `decimal` module
> 17. Fraction arithmetic using the `fractions` module
> 18. Sets, set operations and mathematical relationships
> 19. Difference between lists, tuples, sets and dictionaries

---

# 1. Python and Numerical Capabilities

Python is a general-purpose programming language with powerful numerical and mathematical capabilities.

It is widely used in:

- Scientific computing
- Data science
- Artificial intelligence and machine learning
- Numerical analysis
- Financial calculations
- Engineering simulations
- Statistics
- Research

Python provides several built-in numerical data types.

| Data type | Description | Example |
|---|---|---|
| `int` | Integer numbers | `10`, `-25` |
| `float` | Floating-point numbers | `10.5`, `3.14` |
| `complex` | Complex numbers | `2 + 3j` |
| `bool` | Boolean values | `True`, `False` |

Python also provides additional numerical types through modules.

| Module | Type | Purpose |
|---|---|---|
| `decimal` | `Decimal` | Decimal arithmetic with controlled precision |
| `fractions` | `Fraction` | Exact rational arithmetic |

### What about NumPy?

NumPy is an external Python library used for numerical and scientific computing.

It provides:

- Multidimensional arrays
- Matrix operations
- Vectorized mathematical operations
- Statistical functions
- Linear algebra
- Fourier transforms
- Numerical computations

Example:

```python
import numpy as np

numbers = np.array([10, 20, 30, 40])

print(numbers * 2)
```

Output:

```text
[20 40 60 80]
```

**Important:** NumPy does not automatically provide unlimited integer precision.

For example, NumPy's standard `int64` has a fixed range, whereas Python's built-in `int` can grow to much larger values.

---

# 2. Numerical Data Types in Python

## 2.1 Integer (`int`)

An integer represents a whole number without a decimal component.

Examples:

```python
a = 10
b = -20
c = 0
d = 123456789

print(type(a))
print(type(b))
```

Output:

```text
<class 'int'>
<class 'int'>
```

Python integers support positive and negative values.

Unlike many programming languages, Python's built-in integers do not have a fixed 32-bit or 64-bit size.

We will explore this in detail later.

## 2.2 Floating-point (`float`)

A float represents a number with a fractional component.

Examples:

```python
a = 10.5
b = 3.14159
c = -2.75
d = 5.0

print(type(a))
```

Output:

```text
<class 'float'>
```

Even if a number has `.0`, Python treats it as a float.

```python
a = 10
b = 10.0

print(type(a))
print(type(b))
```

Output:

```text
<class 'int'>
<class 'float'>
```

Python's standard float usually uses IEEE 754 double-precision binary floating-point representation.

This means it generally provides about 15–17 significant decimal digits of precision.

It does not represent every decimal fraction exactly.

We will explore why later.

## 2.3 Complex (`complex`)

A complex number contains two parts:

- Real part
- Imaginary part

Mathematical representation:

\[
z = a + bj
\]

Here:

- `a` = Real part
- `b` = Imaginary part
- `j` = Imaginary unit

In Python, `j` represents the imaginary unit.

Example:

```python
z = 2 + 3j

print(z)
print(type(z))
```

Output:

```text
(2+3j)
<class 'complex'>
```

Python uses `j` instead of the mathematical notation `i`.

Both represent the imaginary unit:

\[
i^2 = j^2 = -1
\]

Python examples:

```python
a = 2 + 3j
b = 5 - 2j

print(a.real)
print(a.imag)
```

Output:

```text
2.0
3.0
```

Notice:

```python
2 - 1j      # Valid
2 + 5j      # Valid
2 - j5      # Invalid
```

Python requires the numerical coefficient before `j`.

## 2.4 Boolean (`bool`)

Boolean values represent logical truth.

There are only two Boolean values:

```python
True
False
```

Example:

```python
x = True
y = False

print(type(x))
print(type(y))
```

Output:

```text
<class 'bool'>
<class 'bool'>
```

An interesting fact:

In Python, `bool` is a subclass of `int`.

Therefore:

```python
print(True + True)
print(True + False)
print(False + False)

print(int(True))
print(int(False))
```

Output:

```text
2
1
0
1
0
```

Why?

Python internally treats:

- `True` as `1`
- `False` as `0`

We will explore this relationship in detail later.

---

# 3. Arithmetic Operators in Python

Arithmetic operators perform mathematical calculations.

| Operator | Name | Example | Result |
|---|---|---|---|
| `+` | Addition | `10 + 5` | `15` |
| `-` | Subtraction | `10 - 5` | `5` |
| `*` | Multiplication | `10 * 5` | `50` |
| `/` | Division | `10 / 5` | `2.0` |
| `//` | Floor division | `10 // 3` | `3` |
| `%` | Modulus | `10 % 3` | `1` |
| `**` | Exponentiation | `2 ** 3` | `8` |

**Important:** Python uses `*` for multiplication and `**` for exponentiation.

## 3.1 Addition (`+`)

```python
x = 10
y = 5

print(x + y)
```

Output:

```text
15
```

## 3.2 Subtraction (`-`)

```python
print(10 - 5)
```

Output:

```text
5
```

## 3.3 Multiplication (`*`)

```python
print(10 * 5)
```

Output:

```text
50
```

## 3.4 Division (`/`)

The `/` operator always produces a floating-point result for ordinary numeric operands.

```python
print(10 / 2)
print(10 / 3)
```

Output:

```text
5.0
3.3333333333333335
```

Even when the result is mathematically a whole number, Python returns a float.

## 3.5 Floor Division (`//`)

Floor division divides two numbers and rounds the result down to the nearest integer value.

```python
print(10 // 3)
print(15 // 4)
print(20 // 5)
```

Output:

```text
3
3
4
```

Important distinction:

Floor division does not always mean simply removing the decimal portion.

For negative numbers, it rounds towards negative infinity.

```python
print(7 // 2)
print(-7 // 2)
```

Output:

```text
3
-4
```

Why?

\[
7/2 = 3.5 \rightarrow 3
\]

\[
-7/2 = -3.5 \rightarrow -4
\]

## 3.6 Modulus (`%`)

The modulus operator returns the remainder of division.

```python
print(10 % 3)
print(20 % 6)
print(15 % 5)
```

Output:

```text
1
2
0
```

Mathematical relationship:

\[
a = (a // b)\times b + (a \% b)
\]

Example:

\[
10 = (3 \times 3) + 1
\]

The remainder is `1`.

## 3.7 Exponentiation (`**`)

The exponentiation operator raises a number to a power.

```python
print(2 ** 3)
print(5 ** 2)
print(10 ** 4)
```

Output:

```text
8
25
10000
```

Mathematical representation:

\[
2^3 = 2 \times 2 \times 2 = 8
\]

**Remember:**

```python
2 * 3      # Multiplication = 6
2 ** 3     # Power = 8
```

---

# 4. Operator Precedence and Parentheses

Python follows operator precedence rules.

This determines which operation is performed first when an expression contains multiple operators.

Example:

```python
result = 5 + 3 * 2

print(result)
```

Output:

```text
11
```

Why?

Multiplication has higher precedence than addition.

Therefore:

\[
5 + (3 \times 2) = 11
\]

## 4.1 Important Operator Precedence

From higher precedence to lower precedence:

| Priority | Operators | Meaning |
|---|---|---|
| 1 | `()` | Grouping |
| 2 | `**` | Exponentiation |
| 3 | `+x`, `-x`, `~x` | Unary operators |
| 4 | `*`, `/`, `//`, `%`, `@` | Multiplication and division |
| 5 | `+`, `-` | Addition and subtraction |
| 6 | `<<`, `>>` | Bitwise shifts |
| 7 | `&` | Bitwise AND |
| 8 | `^` | Bitwise XOR |
| 9 | `\|` | Bitwise OR |
| 10 | Comparisons | `<`, `>`, `==`, `is`, etc. |
| 11 | `not` | Logical NOT |
| 12 | `and` | Logical AND |
| 13 | `or` | Logical OR |

This is a simplified table of the commonly used operators.

## 4.2 Why Parentheses Matter in Production Code

Consider:

```python
x = 5
y = 3
z = 2

result = x + y * z

print(result)
```

Output:

```text
11
```

A developer who understands precedence knows that multiplication happens first.

However, in a professional codebase, readability is important.

You can explicitly write:

```python
result = x + (y * z)
```

Or:

```python
result = (x + y) * z
```

These expressions have different meanings.

**Best practice:**

- Use parentheses when they improve readability.
- Use parentheses to make non-obvious calculations explicit.
- Do not add unnecessary parentheses everywhere.
- Follow the existing codebase's style.

Parentheses are a readability tool, not a replacement for understanding precedence.

---

# 5. Type Conversion and Mixed Numerical Operations

Python supports operations between compatible numerical types.

Example:

```python
x = 40
y = 2.23

result = x + y

print(result)
print(type(result))
```

Output:

```text
42.23
<class 'float'>
```

Why?

Python automatically converts the integer into a compatible floating-point value during this operation.

This is called **implicit type conversion** or **type coercion**.

Conceptually:

\[
40 + 2.23
\]

Becomes:

\[
40.0 + 2.23 = 42.23
\]

## 5.1 Explicit Type Conversion

Sometimes we want to convert a value ourselves.

Python provides:

- `int()`
- `float()`
- `complex()`
- `str()`
- `bool()`

Example:

```python
x = 40
y = 2.23

result = float(x) + y

print(result)
```

Output:

```text
42.23
```

Convert a float to an integer:

```python
x = 42.99

print(int(x))
```

Output:

```text
42
```

Important:

`int()` truncates the decimal portion. It does not round to the nearest integer.

```python
print(int(3.9))
print(int(-3.9))
```

Output:

```text
3
-3
```

## 5.2 Python Does Not Use C-Style Casting

In C, we may write:

```c
(float)40
```

But Python does not use this syntax.

Instead:

```python
float(40)
```

Similarly:

```python
int(42.9)
```

**Professional coding principle:**

Use explicit conversions when they make the intended data type clearer or are required by an API.

However, do not unnecessarily convert every numerical value.

Python's automatic numerical type handling is intentional.

## 5.3 Incompatible Types

Consider:

```python
x = 10
y = "20"

print(x + y)
```

Output:

```text
TypeError
```

Why?

Python does not automatically convert a string containing a number into an integer during addition.

We must explicitly convert:

```python
print(x + int(y))
```

Output:

```text
30
```

---

# 6. Operator Overloading

Operator overloading means allowing operators to perform different operations depending on the types of their operands.

Consider:

```python
print(10 + 20)
print("chai" + "code")
```

Output:

```text
30
chaicode
```

The same `+` operator behaves differently.

For integers:

```python
10 + 20
```

Means numerical addition.

For strings:

```python
"chai" + "code"
```

Means string concatenation.

This behavior is called **operator overloading**.

## 6.1 How Does Python Implement It?

Python objects can define special methods called dunder methods (double underscore methods).

For addition, Python uses:

```python
__add__()
```

Example:

```python
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value


a = Number(10)
b = Number(20)

print(a + b)
```

Output:

```text
30
```

When Python evaluates:

```python
a + b
```

It invokes the appropriate addition method.

Conceptually:

```python
a.__add__(b)
```

There are other special methods:

| Operator | Special method |
|---|---|
| `+` | `__add__()` |
| `-` | `__sub__()` |
| `*` | `__mul__()` |
| `/` | `__truediv__()` |
| `//` | `__floordiv__()` |
| `%` | `__mod__()` |
| `**` | `__pow__()` |
| `==` | `__eq__()` |
| `<` | `__lt__()` |

This is one of the foundations of Python's object-oriented programming model.

---

# 7. Understanding print(), str() and repr()

These three are related but have different purposes.

## 7.1 print()

`print()` displays information to the standard output, usually the terminal.

Example:

```python
name = "Python"

print(name)
```

Output:

```text
Python
```

Important:

`print()` does not return the displayed value.

```python
result = print("Hello")

print(result)
```

Output:

```text
Hello
None
```

Why?

The return value of `print()` is `None`.

## 7.2 str()

`str()` converts an object into a human-readable string representation.

Example:

```python
number = 100

result = str(number)

print(result)
print(type(result))
```

Output:

```text
100
<class 'str'>
```

Another example:

```python
name = "Python"

print(str(name))
```

Output:

```text
Python
```

## 7.3 repr()

`repr()` returns a representation intended to be useful for debugging and inspection.

Example:

```python
name = "Python"

print(str(name))
print(repr(name))
```

Output:

```text
Python
'Python'
```

Notice the quotation marks in the `repr()` output.

Why?

Because it shows that the value is a string.

Another example:

```python
text = "Hello\nWorld"

print(str(text))
print(repr(text))
```

Output:

```text
Hello
World
'Hello\nWorld'
```

`str()` displays the newline as an actual line break.

`repr()` displays the escaped newline character.

## 7.4 Comparison

| Function | Purpose |
|---|---|
| `print()` | Displays information |
| `str()` | Produces a human-readable string |
| `repr()` | Produces a debugging-oriented representation |

Example:

```python
x = "Hello\nPython"

print("Using print:")
print(x)

print("Using str:")
print(str(x))

print("Using repr:")
print(repr(x))
```

Output:

```text
Using print:
Hello
Python
Using str:
Hello
Python
Using repr:
'Hello\nPython'
```

Important:

`print()` generally uses `str()` on the objects it displays.

Also, interactive Python shells often display the `repr()` of an expression's result.

For example, in the Python shell:

```python
"hello"
```

Displays:

```text
'hello'
```

---

# 8. Multiple Arguments in print()

Consider:

```python
x = 2
y = 3
z = 4

print(x, y, z)
```

Output:

```text
2 3 4
```

It does NOT create a tuple.

`print()` accepts multiple positional arguments and separates them using a space by default.

The default separator is:

```python
sep=" "
```

Example:

```python
print(x, y, z, sep=", ")
```

Output:

```text
2, 3, 4
```

Another example:

```python
print(x + 1, y - 1, z / 2)
```

Output:

```text
3 2 2.0
```

## 8.1 How to Actually Create a Tuple

Use parentheses and commas:

```python
result = (x, y, z)

print(result)
print(type(result))
```

Output:

```text
(2, 3, 4)
<class 'tuple'>
```

Remember:

```python
print(x, y, z)    # Multiple print arguments
(x, y, z)         # Tuple
```

---

# 9. Python Integers and Arbitrary Precision

One of Python's most interesting numerical features is its arbitrary-precision integer support.

In many programming languages, integers have fixed sizes.

For example:

| Type | Typical size |
|---|---|
| `int32` | 32 bits |
| `int64` | 64 bits |

A signed 32-bit integer generally supports:

\[
-2^{31} \text{ to } 2^{31}-1
\]

A signed 64-bit integer generally supports:

\[
-2^{63} \text{ to } 2^{63}-1
\]

But Python's built-in `int` behaves differently.

## 9.1 What Is Arbitrary Precision?

Arbitrary precision means Python integers can grow beyond traditional fixed-width integer limits.

Example:

```python
print(2 ** 100)
print(2 ** 1000)
print(2 ** 10000)
```

Python can calculate and store all three results.

It does not automatically produce an integer overflow just because the result exceeds 64 bits.

## 9.2 Why Can Python Handle Such Large Integers?

In CPython, integers are implemented using an internal object representation.

Unlike a typical fixed-width integer, Python can allocate additional memory as an integer becomes larger.

Conceptually:

```text
Small integer
     |
     v
More digits/bits required
     |
     v
More memory allocated
     |
     v
Larger integer represented
```

CPython internally stores large integers using multiple digit-sized units.

Therefore, the integer can grow beyond the size of a normal CPU integer.

This is sometimes called a big integer implementation.

## 9.3 Does Python Have an Integer Limit?

Yes, but it is not a simple fixed numerical limit such as 2^31 or 2^63.

The practical limit depends on:

1. Available RAM
2. Python implementation
3. Maximum object sizes
4. Available system resources
5. Time required for calculations

Python's integer representation has implementation limits, but ordinary applications generally encounter memory or performance limits first.

## 9.4 How to Check the Size of an Integer?

Use:

```python
import sys

x = 2 ** 1000

print(sys.getsizeof(x))
```

Output:

The exact number of bytes depends on the Python implementation and platform.

`sys.getsizeof()` reports the size of the object itself, not every object that might be indirectly referenced by it.

## 9.5 How Many Bits Are Required?

Use:

```python
x = 2 ** 1000

print(x.bit_length())
```

Output:

```text
1001
```

Why 1001?

Because:

\[
2^{1000}
\]

In binary is:

```text
1 followed by 1000 zeros
```

Therefore, it needs 1001 bits.

Another example:

```python
x = 255

print(x.bit_length())
```

Output:

```text
8
```

Because:

\[
255 = 11111111_2
\]

## 9.6 Is Python's Integer Precision Infinite?

Conceptually, Python integers have arbitrary precision.

But they are not literally infinite.

Python cannot allocate infinite memory or perform calculations with unlimited resources.

**Remember:**

- No ordinary fixed 32-bit or 64-bit limit for built-in `int`.
- Integer size grows as needed.
- Memory and implementation limits still exist.
- Very large calculations can become slow.

---

# 10. Comparison Operators in Python

Comparison operators compare two values and produce a Boolean result.

| Operator | Meaning | Example |
|---|---|---|
| `<` | Less than | `5 < 10` |
| `>` | Greater than | `10 > 5` |
| `<=` | Less than or equal | `5 <= 5` |
| `>=` | Greater than or equal | `10 >= 5` |
| `==` | Equal to | `10 == 10` |
| `!=` | Not equal to | `10 != 5` |

Example:

```python
x = 10
y = 20

print(x < y)
print(x > y)
print(x == y)
print(x != y)
```

Output:

```text
True
False
False
True
```

## 10.1 Difference Between = and ==

This is extremely important.

`=` is the assignment operator.

It assigns a value to a variable.

```python
x = 10
```

`==` is the equality comparison operator.

It checks whether two values are equal.

```python
print(x == 10)
```

Output:

```text
True
```

Remember:

```python
x = 10      # Assignment
x == 10     # Comparison
```

## 10.2 Difference Between == and is

These two operators are NOT the same.

`==` checks value equality.

`is` checks object identity.

Example:

```python
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)
print(a is b)
```

Output:

```text
True
False
```

Why?

Both lists contain the same values.

Therefore:

```python
a == b
```

Returns `True`.

But they are two different list objects.

Therefore:

```python
a is b
```

Returns `False`.

Another example:

```python
a = None

print(a is None)
```

Output:

```text
True
```

**Best practice:**

Use `==` when comparing values.

Use `is` when checking object identity, especially:

```python
if value is None:
    ...
```

Do not use `is` as a replacement for numerical equality.

---

# 11. Boolean Values and Their Relationship with Integers

Python's Boolean type is a subclass of the integer type.

Check:

```python
print(issubclass(bool, int))
```

Output:

```text
True
```

This means Boolean values inherit integer-related behavior.

Python represents:

```python
True == 1
False == 0
```

Example:

```python
print(True == 1)
print(False == 0)
```

Output:

```text
True
True
```

## 11.1 Boolean Arithmetic

Because Boolean values behave like integers in numerical operations:

```python
print(True + True)
print(True * 5)
print(False + 10)
```

Output:

```text
2
5
10
```

## 11.2 Why Is This Useful?

One practical example is counting Boolean conditions.

```python
marks = [50, 80, 90, 40, 75]

passed = sum(mark >= 50 for mark in marks)

print(passed)
```

Output:

```text
4
```

Why?

Each comparison produces a Boolean value.

Conceptually:

```text
True + True + True + False + True

1 + 1 + 1 + 0 + 1 = 4
```

This is a useful Python programming technique.

However, use Boolean values for logical meaning rather than treating them as ordinary integers unnecessarily.

---

# 12. Logical Operators

Python provides three main logical operators.

| Operator | Meaning |
|---|---|
| `and` | Logical AND |
| `or` | Logical OR |
| `not` | Logical NOT |

## 12.1 AND

Returns a truthy result only when both operands are truthy.

```python
print(True and True)
print(True and False)
print(False and True)
print(False and False)
```

Output:

```text
True
False
False
False
```

Truth table:

| A | B | A and B |
|---|---|---|
| True | True | True |
| True | False | False |
| False | True | False |
| False | False | False |

## 12.2 OR

Returns a truthy result when at least one operand is truthy.

```python
print(True or True)
print(True or False)
print(False or True)
print(False or False)
```

Output:

```text
True
True
True
False
```

Truth table:

| A | B | A or B |
|---|---|---|
| True | True | True |
| True | False | True |
| False | True | True |
| False | False | False |

## 12.3 NOT

Reverses the truth value.

```python
print(not True)
print(not False)
```

Output:

```text
False
True
```

## 12.4 Important: and and or Do Not Always Return True or False

In Python, logical operators return one of their operands.

Example:

```python
print(10 and 20)
print(0 and 20)

print(10 or 20)
print(0 or 20)
```

Output:

```text
20
0
10
20
```

Why?

- `and` returns the first falsy operand, or the last operand if all are truthy.
- `or` returns the first truthy operand, or the last operand if all are falsy.

This behavior is called short-circuit evaluation.

It is useful for writing concise conditional expressions.

---

# 13. Chained Comparisons in Python

Python supports chained comparisons.

Example:

```python
x = 5
y = 10
z = 20

print(x < y < z)
```

Output:

```text
True
```

This is equivalent to:

```python
x < y and y < z
```

Python evaluates both comparisons while evaluating the middle expression only once.

## 13.1 Is x < y < z Bad Practice?

No!

In fact, chained comparisons are an idiomatic Python feature.

Consider:

```python
if 0 <= age < 18:
    print("Minor")
```

This is perfectly valid and readable Python.

It is equivalent to:

```python
if 0 <= age and age < 18:
    print("Minor")
```

Both are correct.

Do not unnecessarily avoid chained comparisons.

Use whichever form communicates the condition more clearly.

## 13.2 Understanding 1 == 2 < 3

Consider:

```python
print(1 == 2 < 3)
```

Output:

```text
False
```

Why?

Python interprets chained comparisons as:

```python
1 == 2 and 2 < 3
```

Now evaluate:

```text
1 == 2  -> False
2 < 3   -> True
```

Therefore:

```text
False and True = False
```

Final result:

```text
False
```

Important:

Python does not interpret this as:

```python
(1 == 2) < 3
```

Chained comparisons have their own language-level behavior.

---

# 14. The math Module

Python provides a built-in module called `math`.

It contains mathematical functions and constants.

Import it:

```python
import math
```

Some commonly used functions:

| Function | Purpose |
|---|---|
| `math.floor()` | Rounds down |
| `math.ceil()` | Rounds up |
| `math.trunc()` | Removes fractional part |
| `math.sqrt()` | Square root |
| `math.pow()` | Power calculation |
| `math.factorial()` | Factorial |
| `math.gcd()` | Greatest common divisor |
| `math.sin()` | Sine |
| `math.cos()` | Cosine |
| `math.tan()` | Tangent |
| `math.log()` | Natural logarithm |
| `math.log10()` | Base-10 logarithm |

---

# 15. floor(), ceil() and trunc()

These three functions may look similar, but they behave differently.

## 15.1 math.floor()

Floor returns the greatest integer less than or equal to the given number.

Mathematically:

\[
\operatorname{floor}(x) = \lfloor x \rfloor
\]

Examples:

```python
import math

print(math.floor(3.5))
print(math.floor(3.9))
print(math.floor(3.1))
print(math.floor(-2.8))
```

Output:

```text
3
3
3
-3
```

Why does `floor(-2.8)` return `-3`?

Because floor moves towards negative infinity.

On the number line:

```text
-4 ---- -3 ---- -2 ---- -1 ---- 0

          ^
        -2.8 is between -3 and -2
```

The greatest integer less than or equal to `-2.8` is `-3`.

## 15.2 math.ceil()

Ceiling returns the smallest integer greater than or equal to the given number.

Mathematically:

\[
\operatorname{ceil}(x) = \lceil x \rceil
\]

Examples:

```python
print(math.ceil(3.5))
print(math.ceil(3.1))
print(math.ceil(3.9))
print(math.ceil(-2.8))
```

Output:

```text
4
4
4
-2
```

Why?

Ceiling moves towards positive infinity.

## 15.3 math.trunc()

Truncation removes the fractional part.

It moves towards zero.

Examples:

```python
print(math.trunc(2.8))
print(math.trunc(-2.8))
print(math.trunc(3.9))
print(math.trunc(-3.9))
```

Output:

```text
2
-2
3
-3
```

## 15.4 Comparison

| Number | floor() | ceil() | trunc() |
|---|---:|---:|---:|
| `2.8` | 2 | 3 | 2 |
| `2.1` | 2 | 3 | 2 |
| `-2.8` | -3 | -2 | -2 |
| `-2.1` | -3 | -2 | -2 |
| `3.0` | 3 | 3 | 3 |

Remember:

- `floor()` → Towards negative infinity.
- `ceil()` → Towards positive infinity.
- `trunc()` → Towards zero.

---

# 16. Floating-Point Precision

This is one of the most important concepts in numerical programming.

Consider:

```python
print(0.1 + 0.1 + 0.1)
```

Expected:

```text
0.3
```

But Python may display:

```text
0.30000000000000004
```

Now consider:

```python
print(0.1 + 0.1 + 0.1 - 0.3)
```

Output:

```text
5.551115123125783e-17
```

Why does this happen?

## 16.1 How Computers Represent Numbers

Computers work with binary digits:

```text
0 and 1
```

Decimal numbers use base 10.

Binary numbers use base 2.

Some decimal fractions cannot be represented exactly using a finite binary fraction.

For example:

\[
0.1_{10}
\]

Has a repeating binary representation.

Conceptually:

```text
0.1 in decimal

0.000110011001100110011... in binary
```

The pattern repeats indefinitely.

But computers have finite storage.

Therefore, Python stores the nearest representable floating-point value.

When multiple floating-point values are added or subtracted, tiny rounding differences can appear.

## 16.2 Scientific Notation

Consider:

```text
5.551115123125783e-17
```

This is scientific notation.

It means:

\[
5.551115123125783 \times 10^{-17}
\]

It is an extremely small number.

The result is not exactly zero because of floating-point representation and rounding.

## 16.3 How to Compare Floating-Point Values

Avoid relying on exact equality for calculations where rounding differences are expected.

Instead, use:

```python
import math

a = 0.1 + 0.1 + 0.1
b = 0.3

print(math.isclose(a, b))
```

Output:

```text
True
```

`math.isclose()` checks whether two numbers are sufficiently close within specified tolerances.

You can also specify tolerances:

```python
math.isclose(a, b, rel_tol=1e-9, abs_tol=0.0)
```

This is useful for numerical algorithms.

---

# 17. Complex Numbers in Python

A complex number has two components:

\[
z = a + bj
\]

Python supports all basic arithmetic operations on complex numbers.

## 17.1 Addition

```python
a = 2 + 3j
b = 4 + 5j

print(a + b)
```

Output:

```text
(6+8j)
```

Mathematically:

\[
(2+3j)+(4+5j)=6+8j
\]

## 17.2 Subtraction

```python
print((5 + 4j) - (2 + 3j))
```

Output:

```text
(3+1j)
```

## 17.3 Multiplication

```python
print((2 + 3j) * (4 + 5j))
```

Output:

```text
(-7+22j)
```

Mathematically:

\[
(2+3j)(4+5j)
\]

\[
=8+10j+12j+15j^2
\]

Since:

\[
j^2=-1
\]

Therefore:

\[
=8+22j-15
\]

\[
=-7+22j
\]

## 17.4 Division

```python
print((2 + 3j) / (4 + 5j))
```

Output:

```text
(0.5609756097560976+0.0487804878048781j)
```

Python handles complex division automatically.

## 17.5 Accessing Real and Imaginary Parts

```python
z = 2 + 3j

print(z.real)
print(z.imag)
```

Output:

```text
2.0
3.0
```

## 17.6 Complex Conjugate

A complex conjugate changes the sign of the imaginary component.

```python
z = 2 + 3j

print(z.conjugate())
```

Output:

```text
(2-3j)
```

---

# 18. Binary, Octal, Decimal and Hexadecimal

Computers use binary internally, but programmers often work with different number systems.

There are four commonly used number systems.

| Number system | Base | Digits |
|---|---:|---|
| Binary | 2 | 0, 1 |
| Octal | 8 | 0–7 |
| Decimal | 10 | 0–9 |
| Hexadecimal | 16 | 0–9, A–F |

## 18.1 Binary

Binary uses only two digits:

```text
0 and 1
```

Example:

\[
1011_2
\]

Convert it into decimal:

\[
1(2^3)+0(2^2)+1(2^1)+1(2^0)
\]

\[
=8+0+2+1=11
\]

Therefore:

\[
1011_2=11_{10}
\]

In Python:

```python
x = 0b1011

print(x)
```

Output:

```text
11
```

## 18.2 Octal

Octal uses eight digits:

```text
0, 1, 2, 3, 4, 5, 6, 7
```

Python prefix:

```python
0o
```

Example:

```python
x = 0o17

print(x)
```

Output:

```text
15
```

Because:

\[
1(8^1)+7(8^0)=8+7=15
\]

## 18.3 Hexadecimal

Hexadecimal uses sixteen symbols:

```text
0, 1, 2, 3, 4, 5, 6, 7,
8, 9, A, B, C, D, E, F
```

Here:

```text
A = 10
B = 11
C = 12
D = 13
E = 14
F = 15
```

Python prefix:

```python
0x
```

Example:

```python
x = 0x1A

print(x)
```

Output:

```text
26
```

Because:

\[
1(16^1)+10(16^0)=26
\]

## 18.4 Conversion Functions

Python provides three useful functions:

| Function | Purpose |
|---|---|
| `bin()` | Convert integer to binary string |
| `oct()` | Convert integer to octal string |
| `hex()` | Convert integer to hexadecimal string |

Example:

```python
x = 55

print(bin(x))
print(oct(x))
print(hex(x))
```

Output:

```text
0b110111
0o67
0x37
```

Notice:

These functions return strings, not integers.

```python
print(type(bin(55)))
```

Output:

```text
<class 'str'>
```

## 18.5 Converting Strings into Integers

The `int()` function accepts a base.

Syntax:

```python
int(string, base)
```

Examples:

```python
print(int("55", 10))
print(int("110111", 2))
print(int("67", 8))
print(int("37", 16))
```

Output:

```text
55
55
55
55
```

The second argument tells Python which number system the string represents.

Another example:

```python
print(int("1010", 2))
```

Output:

```text
10
```

Important:

```python
int("1010", 2)   # Valid
int(1010, 2)    # Invalid
```

The base argument is used with strings and similar byte representations, not ordinary integer inputs.

---

# 19. Bitwise Operations

Bitwise operators perform operations directly on the binary representation of integers.

They are important in:

- Low-level programming
- Embedded systems
- Microprocessors
- Computer architecture
- Network protocols
- Cryptography
- Performance-oriented algorithms
- Flags and permissions

Python provides the following bitwise operators:

| Operator | Name |
|---|---|
| `&` | Bitwise AND |
| `|` | Bitwise OR |
| `^` | Bitwise XOR |
| `~` | Bitwise NOT |
| `<<` | Left shift |
| `>>` | Right shift |

## 19.1 Bitwise AND (`&`)

A bit becomes 1 only when both corresponding bits are 1.

Example:

```text
  5 = 0101
  3 = 0011
------------
      0001 = 1
```

Python:

```python
print(5 & 3)
```

Output:

```text
1
```

## 19.2 Bitwise OR (`|`)

A bit becomes 1 if either corresponding bit is 1.

```text
  5 = 0101
  3 = 0011
------------
      0111 = 7
```

Python:

```python
print(5 | 3)
```

Output:

```text
7
```

## 19.3 Bitwise XOR (`^`)

XOR means exclusive OR.

A bit becomes 1 when the corresponding bits are different.

```text
  5 = 0101
  3 = 0011
------------
      0110 = 6
```

Python:

```python
print(5 ^ 3)
```

Output:

```text
6
```

## 19.4 Bitwise NOT (`~`)

Bitwise NOT inverts the bits.

Python uses an integer representation with behavior equivalent to two's-complement arithmetic for bitwise operations.

A useful identity is:

\[
\sim x = -x-1
\]

Example:

```python
print(~5)
```

Output:

```text
-6
```

Because:

\[
\sim 5=-5-1=-6
\]

## 19.5 Left Shift (`<<`)

Left shift moves the binary digits towards the left.

Example:

```python
x = 5

print(x << 1)
print(x << 2)
```

Output:

```text
10
20
```

Why?

Binary representation:

```text
5 = 0101
```

Shift left by one:

```text
0101 -> 1010
```

Therefore:

\[
5 \times 2 = 10
\]

Shift left by two:

```text
0101 -> 10100
```

Therefore:

\[
5 \times 4 = 20
\]

For non-negative integers:

\[
x << n = x \times 2^n
\]

## 19.6 Right Shift (`>>`)

Right shift moves the binary digits towards the right.

Example:

```python
x = 20

print(x >> 1)
print(x >> 2)
```

Output:

```text
10
5
```

Binary representation:

```text
20 = 10100
```

Shift right by one:

```text
10100 -> 01010
```

Result:

```text
10
```

Shift right by two:

```text
10100 -> 00101
```

Result:

```text
5
```

For non-negative integers:

\[
x >> n = \lfloor x / 2^n \rfloor
\]

**Important:** Right shift is an arithmetic shift in Python. Negative integers require additional care because Python preserves the sign behavior.

---

# 20. sqrt() and pow()

Python provides different ways to calculate square roots and powers.

## 20.1 Using math.sqrt()

```python
import math

print(math.sqrt(25))
print(math.sqrt(100))
print(math.sqrt(2))
```

Output:

```text
5.0
10.0
1.4142135623730951
```

Mathematically:

\[
\sqrt{25}=5
\]

## 20.2 Using the Power Operator

You can calculate square roots using exponentiation.

```python
print(25 ** 0.5)
print(100 ** 0.5)
```

Output:

```text
5.0
10.0
```

Because:

\[
\sqrt{x}=x^{1/2}
\]

## 20.3 Using pow()

Python provides the built-in `pow()` function.

```python
print(pow(2, 3))
print(pow(5, 2))
```

Output:

```text
8
25
```

Equivalent to:

```python
2 ** 3
5 ** 2
```

## 20.4 Three-Argument pow()

An interesting feature:

```python
pow(base, exponent, modulus)
```

Example:

```python
print(pow(2, 10, 7))
```

Output:

```text
2
```

Why?

First:

\[
2^{10}=1024
\]

Then:

\[
1024 \mod 7=2
\]

This performs modular exponentiation efficiently without needing to construct the entire power first.

It is useful in number theory and cryptographic algorithms.

---

# 21. Decimal Module

The floating-point precision problem can be important in financial and decimal-based calculations.

Python provides the `decimal` module.

Import:

```python
from decimal import Decimal
```

## 21.1 Why Decimal?

Consider:

```python
print(0.1 + 0.1 + 0.1 - 0.3)
```

Output:

```text
5.551115123125783e-17
```

Now use Decimal:

```python
from decimal import Decimal

a = Decimal("0.1")
b = Decimal("0.1")
c = Decimal("0.1")
d = Decimal("0.3")

print(a + b + c - d)
```

Output:

```text
0.0
```

Why?

`Decimal` can represent finite decimal fractions exactly.

Here, we are using decimal values directly rather than approximating them through binary floating-point representation.

## 21.2 Why Use Strings with Decimal?

Prefer:

```python
Decimal("0.1")
```

Instead of:

```python
Decimal(0.1)
```

Why?

The float `0.1` is already an approximation.

When passed into `Decimal`, Python converts that approximation into a decimal representation of the actual floating-point value.

Example:

```python
from decimal import Decimal

a = Decimal("0.1")
b = Decimal(0.1)

print(a)
print(b)
```

Output:

```text
0.1
0.1000000000000000055511151231257827021181583404541015625
```

Therefore:

**Best practice:**

Use strings when constructing Decimal values from decimal literals.

## 21.3 Decimal Arithmetic

```python
from decimal import Decimal

a = Decimal("10.25")
b = Decimal("5.50")

print(a + b)
print(a - b)
print(a * b)
print(a / b)
```

Output:

```text
15.75
4.75
56.3750
1.863636363636363636363636364
```

## 21.4 Decimal Precision

Decimal uses a context to control arithmetic precision.

Import:

```python
from decimal import Decimal, getcontext

print(getcontext().prec)
```

The default precision is normally:

```text
28
```

This means arithmetic operations generally use 28 significant decimal digits by default.

Example:

```python
from decimal import Decimal, getcontext

getcontext().prec = 5

a = Decimal("1")
b = Decimal("7")

print(a / b)
```

Output:

```text
0.14286
```

The result is rounded to five significant digits.

Important:

Precision means the number of significant digits, not the number of decimal places.

## 21.5 What Is localcontext()?

Changing the global Decimal context affects subsequent Decimal operations in that context.

Sometimes we want to change precision temporarily.

For that, use:

```python
from decimal import Decimal, localcontext

a = Decimal("1")
b = Decimal("7")

with localcontext() as ctx:
    ctx.prec = 5
    print(a / b)

print(a / b)
```

Output:

```text
0.14286
0.1428571428571428571428571429
```

What happened?

1. `localcontext()` creates a temporary Decimal context.
2. We set its precision to 5.
3. The calculation inside the `with` block uses that precision.
4. After leaving the block, the previous context is restored.

This is useful when different calculations require different precision settings.

**Remember:** The correct function is `localcontext()`, not `decimalcontextmanager()`.

---

# 22. Fractions Module

Python provides the `fractions` module for rational numbers.

A rational number can be represented as:

\[
\frac{a}{b}
\]

Where:

- `a` = Numerator
- `b` = Denominator
- `b` cannot be zero.

Import:

```python
from fractions import Fraction
```

Notice that the class name is singular: `Fraction`.

## 22.1 Creating Fractions

```python
from fractions import Fraction

a = Fraction(1, 2)
b = Fraction(3, 4)

print(a)
print(b)
```

Output:

```text
1/2
3/4
```

## 22.2 Fraction Addition

```python
a = Fraction(1, 2)
b = Fraction(1, 4)

print(a + b)
```

Output:

```text
3/4
```

Mathematically:

\[
\frac{1}{2}+\frac{1}{4}
=
\frac{2}{4}+\frac{1}{4}
=
\frac{3}{4}
\]

## 22.3 Fraction Subtraction

```python
print(Fraction(3, 4) - Fraction(1, 4))
```

Output:

```text
1/2
```

## 22.4 Fraction Multiplication

```python
print(Fraction(2, 3) * Fraction(3, 4))
```

Output:

```text
1/2
```

## 22.5 Fraction Division

```python
print(Fraction(2, 3) / Fraction(4, 5))
```

Output:

```text
5/6
```

## 22.6 Automatic Simplification

Python automatically simplifies fractions.

```python
print(Fraction(4, 8))
print(Fraction(10, 20))
```

Output:

```text
1/2
1/2
```

## 22.7 Converting to Float

```python
x = Fraction(1, 3)

print(float(x))
```

Output:

```text
0.3333333333333333
```

Remember:

`Fraction` preserves exact rational values.

Converting to `float` introduces floating-point approximation.

---

# 23. Sets in Python

A set is an unordered collection of unique elements.

Sets are based on mathematical set theory.

Example:

```python
numbers = {1, 2, 3, 4}

print(numbers)
print(type(numbers))
```

Output:

```text
{1, 2, 3, 4}
<class 'set'>
```

## 23.1 Why Use Sets?

Sets are useful when:

- We need unique elements.
- We want to remove duplicates.
- We need to perform mathematical set operations.
- We need efficient membership testing.

Example:

```python
numbers = {1, 2, 2, 3, 3, 4}

print(numbers)
```

Output:

```text
{1, 2, 3, 4}
```

Duplicate elements are automatically removed.

## 23.2 Important Characteristics of Sets

1. Sets contain unique elements.
2. Sets are unordered collections.
3. Sets are mutable.
4. Set elements must be hashable.
5. Sets do not support indexing.
6. Sets support mathematical operations.

Example:

```python
numbers = {10, 20, 30}

print(numbers[0])
```

Output:

```text
TypeError
```

Why?

Sets do not provide positional indexing.

Do not depend on the displayed order of set elements.

## 23.3 What Are Hashable Elements?

A set uses hashing to identify and organize its elements.

An element must be hashable to be stored in a set.

Examples of commonly hashable types:

```python
numbers = {1, 2, 3}
names = {"Alice", "Bob"}
values = {True, 10, "Python"}
```

Tuples can also be set elements if all their contents are hashable.

```python
data = {(1, 2), (3, 4)}

print(data)
```

But lists cannot be set elements:

```python
data = {[1, 2], [3, 4]}
```

Output:

```text
TypeError: unhashable type: 'list'
```

Why?

Lists are mutable.

Their contents can change, so they are not hashable.

---

# 24. Empty Set and set()

One common mistake is:

```python
x = {}

print(type(x))
```

Output:

```text
<class 'dict'>
```

Why?

Because `{}` creates an empty dictionary, not an empty set.

To create an empty set:

```python
x = set()

print(type(x))
```

Output:

```text
<class 'set'>
```

Comparison:

```python
a = {}
b = set()

print(type(a))
print(type(b))
```

Output:

```text
<class 'dict'>
<class 'set'>
```

Remember:

```python
{}       # Empty dictionary
set()    # Empty set
```

---

# 25. Adding and Removing Set Elements

Sets are mutable.

We can add or remove elements after creating them.

## 25.1 add()

Adds one element.

```python
numbers = {1, 2, 3}

numbers.add(4)

print(numbers)
```

Output:

```text
{1, 2, 3, 4}
```

## 25.2 update()

Adds multiple elements.

```python
numbers = {1, 2, 3}

numbers.update([4, 5, 6])

print(numbers)
```

Output:

```text
{1, 2, 3, 4, 5, 6}
```

## 25.3 remove()

Removes an element.

```python
numbers = {1, 2, 3}

numbers.remove(2)

print(numbers)
```

Output:

```text
{1, 3}
```

If the element does not exist, `remove()` raises a `KeyError`.

## 25.4 discard()

Removes an element if it exists.

```python
numbers = {1, 2, 3}

numbers.discard(5)

print(numbers)
```

Output:

```text
{1, 2, 3}
```

Unlike `remove()`, `discard()` does not raise an error if the element is missing.

## 25.5 pop()

Removes and returns an arbitrary element.

```python
numbers = {1, 2, 3}

value = numbers.pop()

print(value)
print(numbers)
```

Do not assume which element will be removed.

## 25.6 clear()

Removes all elements.

```python
numbers = {1, 2, 3}

numbers.clear()

print(numbers)
```

Output:

```text
set()
```

---

# 26. Mathematical Operations on Sets

Suppose we have two sets:

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
```

There are several important operations.

## 26.1 Union (`|`)

Union combines all unique elements from both sets.

Mathematical notation:

\[
A \cup B
\]

Python:

```python
print(A | B)
```

Output:

```text
{1, 2, 3, 4, 5, 6}
```

We can also use:

```python
print(A.union(B))
```

## 26.2 Intersection (`&`)

Intersection returns the elements common to both sets.

Mathematical notation:

\[
A \cap B
\]

Python:

```python
print(A & B)
```

Output:

```text
{3, 4}
```

We can also use:

```python
print(A.intersection(B))
```

## 26.3 Difference (`-`)

Difference returns elements that exist in the first set but not in the second.

Mathematical notation:

\[
A-B
\]

Python:

```python
print(A - B)
```

Output:

```text
{1, 2}
```

Reverse:

```python
print(B - A)
```

Output:

```text
{5, 6}
```

Important:

Set difference is directional.

\[
A-B \neq B-A
\]

in general.

## 26.4 Symmetric Difference (`^`)

Returns elements that exist in either set, but not in both.

Mathematical notation:

\[
A \triangle B
\]

Python:

```python
print(A ^ B)
```

Output:

```text
{1, 2, 5, 6}
```

Equivalent method:

```python
print(A.symmetric_difference(B))
```

## 26.5 Comparison of Set Operations

| Operation | Operator | Result |
|---|---|---|
| Union | `\|` | All unique elements |
| Intersection | `&` | Common elements |
| Difference | `-` | Elements only in first set |
| Symmetric difference | `^` | Elements in either, but not both |

Important:

The symbols `|`, `&` and `^` also have bitwise meanings when used with integers.

Their meaning depends on the operand types.

---

# 27. Subsets and Supersets

These are important mathematical concepts.

Suppose:

```python
A = {1, 2, 3}
B = {1, 2, 3, 4, 5}
```

Every element of A exists in B.

Therefore:

\[
A \subseteq B
\]

A is a subset of B.

Python:

```python
print(A.issubset(B))
print(A <= B)
```

Output:

```text
True
True
```

## 27.1 Proper Subset

A proper subset means:

- Every element of A exists in B.
- A and B are not equal.

Mathematically:

\[
A \subset B
\]

Python:

```python
print(A < B)
```

Output:

```text
True
```

## 27.2 Superset

If B contains every element of A:

\[
B \supseteq A
\]

Python:

```python
print(B.issuperset(A))
print(B >= A)
```

Output:

```text
True
True
```

## 27.3 Proper Superset

```python
print(B > A)
```

Output:

```text
True
```

## 27.4 Disjoint Sets

Two sets are disjoint if they have no common elements.

Example:

```python
A = {1, 2, 3}
B = {4, 5, 6}

print(A.isdisjoint(B))
```

Output:

```text
True
```

Mathematically:

\[
A \cap B = \varnothing
\]

---

# 28. Null Set / Empty Set

In mathematics, an empty set is represented by:

\[
\varnothing
\]

It contains no elements.

In Python:

```python
empty = set()

print(empty)
```

Output:

```text
set()
```

Important:

An empty set is different from:

```python
None
```

And:

```python
{}
```

Comparison:

| Value | Meaning |
|---|---|
| `set()` | Empty set |
| `{}` | Empty dictionary |
| `None` | Absence of a value |
| `[]` | Empty list |
| `()` | Empty tuple |

## 28.1 Power Set

The power set of a set is the set of all possible subsets.

Suppose:

\[
A = \{1,2\}
\]

Its power set is:

\[
P(A)=\{\varnothing,\{1\},\{2\},\{1,2\}\}
\]

There are four subsets.

For a set containing `n` elements, the power set contains:

\[
2^n
\]

subsets.

Python does not provide a direct built-in power-set function, but we can construct one.

```python
from itertools import combinations

A = {1, 2}

power_set = [
    frozenset(subset)
    for r in range(len(A) + 1)
    for subset in combinations(A, r)
]

print(power_set)
```

Output:

```text
[frozenset(), frozenset({1}), frozenset({2}), frozenset({1, 2})]
```

Why use `frozenset`?

Because an ordinary set cannot contain another ordinary set as an element.

A `frozenset` is an immutable, hashable set.

---

# 29. Difference Between List, Tuple, Set and Dictionary

These four data structures are fundamental in Python.

| Feature | List | Tuple | Set | Dictionary |
|---|---|---|---|---|
| Syntax | `[]` | `()` | `{1, 2}` | `{"a": 1}` |
| Ordered | Yes | Yes | No | Yes |
| Mutable | Yes | No | Yes | Yes |
| Duplicates | Allowed | Allowed | Not allowed | Keys cannot duplicate |
| Indexing | Yes | Yes | No | By key |
| Key-value pairs | No | No | No | Yes |

## 29.1 List

A list stores an ordered collection of elements.

```python
numbers = [1, 2, 2, 3]

print(numbers[0])
```

Output:

```text
1
```

Lists are mutable.

## 29.2 Tuple

A tuple stores an ordered collection of elements.

```python
numbers = (1, 2, 3)

print(numbers[0])
```

Output:

```text
1
```

Tuples are immutable.

## 29.3 Set

A set stores unique elements.

```python
numbers = {1, 2, 2, 3}

print(numbers)
```

Output:

```text
{1, 2, 3}
```

Sets do not support indexing.

## 29.4 Dictionary

A dictionary stores key-value pairs.

```python
student = {
    "name": "Alex",
    "age": 22,
    "department": "ECE"
}

print(student["name"])
```

Output:

```text
Alex
```

A dictionary's keys must be hashable.

---

# 30. Important Set and Boolean Relationship

Remember:

```python
True == 1
False == 0
```

Python also considers equal hashable values as the same set element.

Example:

```python
numbers = {True, 1, False, 0}

print(numbers)
print(len(numbers))
```

Output:

```text
{False, True}
2
```

Why?

Because:

```python
True == 1
False == 0
```

And equal objects that compare equal have matching hashes.

Therefore, Python treats `True` and `1` as equivalent set elements, and likewise `False` and `0`.

This is an important consequence of Boolean being a subclass of integer.

---

# 31. Quick Revision

## Numerical Types

| Type | Example |
|---|---|
| `int` | `10` |
| `float` | `10.5` |
| `complex` | `2 + 3j` |
| `bool` | `True` |
| `Decimal` | `Decimal("0.1")` |
| `Fraction` | `Fraction(1, 2)` |

## Arithmetic Operators

| Operator | Meaning |
|---|---|
| `+` | Addition |
| `-` | Subtraction |
| `*` | Multiplication |
| `/` | True division |
| `//` | Floor division |
| `%` | Modulus |
| `**` | Exponentiation |

## Comparison Operators

| Operator | Meaning |
|---|---|
| `<` | Less than |
| `>` | Greater than |
| `<=` | Less than or equal |
| `>=` | Greater than or equal |
| `==` | Value equality |
| `!=` | Not equal |
| `is` | Object identity |

## Logical Operators

| Operator | Meaning |
|---|---|
| `and` | Logical AND |
| `or` | Logical OR |
| `not` | Logical NOT |

## Bitwise Operators

| Operator | Meaning |
|---|---|
| `&` | AND |
| `\|` | OR |
| `^` | XOR |
| `~` | NOT |
| `<<` | Left shift |
| `>>` | Right shift |

## Mathematical Modules

| Module | Purpose |
|---|---|
| `math` | Mathematical functions |
| `decimal` | Controlled decimal arithmetic |
| `fractions` | Exact rational arithmetic |
| `numpy` | Numerical and scientific computing |

## Set Operations

| Operation | Symbol |
|---|---|
| Union | `A | B` |
| Intersection | `A & B` |
| Difference | `A - B` |
| Symmetric difference | `A ^ B` |
| Subset | `A <= B` |
| Proper subset | `A < B` |
| Superset | `A >= B` |
| Proper superset | `A > B` |

---

# 32. Final Important Concepts to Remember

1. Python's built-in `int` supports arbitrary precision, subject to available resources and implementation limits.

2. Python's `float` generally uses IEEE 754 double precision and cannot exactly represent every decimal fraction.

3. Use `Decimal` when decimal arithmetic and controlled precision are important.

4. Use `Fraction` when exact rational arithmetic is required.

5. Use `**` for exponentiation, not `*`.

6. `/` performs true division, while `//` performs floor division.

7. `int()` truncates a floating-point value towards zero; it does not round it.

8. `==` checks value equality, whereas `is` checks object identity.

9. `bool` is a subclass of `int`, so `True` behaves like `1` and `False` behaves like `0`.

10. Python supports chained comparisons. Expressions such as `0 <= x < 100` are valid and idiomatic.

11. `print()` displays values but returns `None`.

12. `str()` creates a human-readable string, whereas `repr()` creates a debugging-oriented representation.

13. `{}` creates an empty dictionary, while `set()` creates an empty set.

14. Sets contain unique hashable elements and support mathematical operations.

15. NumPy is powerful for numerical computing, but its standard integer arrays generally use fixed-width integer types.


