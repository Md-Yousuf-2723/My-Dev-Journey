> [!abstract]
> This note covers:
> 1. Introduction to Python's built-in data types and their categories.
> 2. Numeric types: `int`, `float`, and `complex`.
> 3. String (`str`) operations, properties, and immutability.
> 4. Boolean (`bool`) values and logical operations.
> 5. Differences between `float` and `double`.
> 6. Binary types: `bytes`, `bytearray`, and `memoryview`.
> 7. `NoneType` and the meaning of `None`.
> 8. Sequence types: `list`, `tuple`, and `range`.
> 9. List indexing, negative indexing, methods, and slicing.
> 10. Differences between mutable and immutable data types.
> 11. Dictionary (`dict`) and key-value operations.
> 12. Basic Python modules: `math` and `random`.
> 13. Reference assignment, shallow copying, and deep copying.
> 14. Arithmetic, complex number, and comparison operations.
> 15. Floor division, truncation, ceiling, and rounding concepts.
> 16. Type conversion and handling multiple values in `print()`.
> 17. Practical Python code examples with outputs.
## 1. Introduction to Python Data Types
A data type tells Python what kind of value an object represents and what operations can be performed on it.
Python has several built-in data types.
We can divide the commonly used types into these categories:

|Category|Data Types|
|---|---|
|Numeric|`int`, `float`, `complex`|
|Boolean|`bool`|
|Text|`str`|
|Binary|`bytes`, `bytearray`, `memoryview`|
|Sequence|`list`, `tuple`, `range`|
|Mapping|`dict`|
|Set|`set`, `frozenset`|
|None|`NoneType`|

# Let's understand them one by one.

# 2. Numeric Data Types

Numeric types are used to store numbers.
Python has three main numeric types:
1. `int`
    
2. `float`
    
3. `complex`
## 2.1 Integer (`int`)
An integer represents a whole number without a decimal point.
Examples:
```
a = 10
b = -25
c = 0
d = 1000000
print(a)
print(b)
print(type(a))
```
Output:
```
10
-25
<class 'int'>
```
### Capacity of Integer
One important feature of Python is that integers can grow very large.
In many programming languages, integers have fixed sizes, such as 32-bit or 64-bit.
For example:
- 32-bit signed integer: approximately -2.1 billion to +2.1 billion.
    
- 64-bit signed integer: approximately -9.2 quintillion to +9.2 quintillion.
But Python integers have arbitrary precision.
This means Python can automatically handle integers larger than the normal 32-bit or 64-bit limits.
Example:
```
a = 2 ** 100

print(a)
print(type(a))
```
Output:
```
1267650600228229401496703205376
<class 'int'>
```
### What does `2 ** 100` mean?
In Python:
```
2 ** 100
```
Means: 2^{100}  
Here:
- `**` means exponentiation (power).
    
- `2 ** 3` means (2^3 = 8).
    
- `2 ** 10` means (2^{10} = 1024).
Python can calculate extremely large integer values without manually changing the data type.
**Important:** Python integers are not unlimited in practice. Their maximum size depends on available memory and implementation limits.

---
## 2.2 Float (`float`)
A float represents a number containing a decimal point.
Examples:
```
a = 10.5
b = 3.14159
c = -25.75
d = 5.0

print(a)
print(type(a))
```

Output:

```
10.5
<class 'float'>
```

### Capacity and Precision of Float
In standard CPython implementations, a Python `float` usually uses a 64-bit IEEE 754 double-precision floating-point representation.
It provides approximately:
- 15–17 significant decimal digits.
    
- A maximum finite magnitude of approximately (1.7976931348623157 \times 10^{308}).
    
- A very small positive normal value of approximately (2.2250738585072014 \times 10^{-308}).
Notice that this is about significant digits, not simply the number of digits after the decimal point.
Example:
```
a = 1.234567890123456789

print(a)
```
Output:
```
1.2345678901234567
```
Some digits are lost because a float has limited precision.
### Important: Floating-Point Calculation
Look at this example:
```
a = 0.1
b = 0.2

print(a + b)
```
Output:
```
0.30000000000000004
```
Why?
Because many decimal fractions cannot be represented exactly in binary floating-point.
Python stores the closest representable value.
### Handling Very Large Numbers
Python supports scientific notation.
```
a = 1.5e10
b = 2.5e100
c = 3.2e-5

print(a)
print(b)
print(c)
```
Output:
```
15000000000.0
2.5e+100
3.2e-05
```

Here:
- `1.5e10` means (1.5 x 10^{10}).
    
- `2.5e100` means (2.5 x 10^{100}).
    
- `3.2e-5` means (3.2 x 10^{-5}).
### What if I need more decimal precision?
For calculations requiring more decimal places, Python provides the `decimal` module.
```
from decimal import Decimal, getcontext

getcontext().prec = 50

a = Decimal("1") / Decimal("7")

print(a)
```
Output:
```
0.14285714285714285714285714285714285714285714285714
```
Here:
- `Decimal` supports decimal arithmetic.
    
- `getcontext().prec = 50` sets the precision to 50 significant digits.
    
- Passing strings to `Decimal` helps avoid importing existing float approximation errors.
**Remember:** Use `int` for whole numbers, `float` for general decimal calculations, and `Decimal` when controlled decimal precision is important.
---
## 2.3 Complex (`complex`)
A complex number contains two parts:
1. Real part
    
2. Imaginary part
Mathematically:  z = a + bj  
Where:
- `a` is the real part.
    
- `b` is the imaginary part.
    
- `j` represents the imaginary unit.
In Python, we use `j` instead of the mathematical symbol `i`.
Example:
```
a = 3 + 5j

print(a)
print(type(a))
```
Output:
```
(3+5j)
<class 'complex'>
```
### Accessing Real and Imaginary Parts
```
a = 3 + 5j

print(a.real)
print(a.imag)
```
Output:
```
3.0
5.0
```
Complex numbers are commonly used in:
- Electrical engineering
    
- Signal processing
    
- Physics
    
- Mathematics
---
# 3. String (`str`)
A string is a sequence of characters.
It is used to store text.
Examples:
```
name = "Yousuf"
country = 'Bangladesh'
message = "Hello Python"

print(name)
print(country)
print(type(name))
```
Output:
```
Yousuf
Bangladesh
<class 'str'>
```
We can create strings using:
- Single quotes: `'Hello'`
    
- Double quotes: `"Hello"`
    
- Triple quotes: `'''Hello'''` or `"""Hello"""`
### 3.1 Does Python Have a Character (`char`) Data Type?
No!
Python does not have a separate `char` data type.
A single character is simply a string with a length of one.
Example:
```
a = "A"
b = "B"

print(type(a))
print(len(a))
```
Output:
```
<class 'str'>
1
```
Even a single character is considered a string.
### 3.2 Multiple-Line Strings
Sometimes we need to write text across multiple lines.
For that, we can use triple quotes.
Example:
```
message = """Hello,
Welcome to Python.
We are learning data types."""

print(message)
```
Output:
```
Hello,
Welcome to Python.
We are learning data types.
```
This is called a multiline string.
### 3.3 Taking Multiple Lines of Input
The normal `input()` function reads one line at a time.
Example:
```
name = input("Enter your name: ")
age = input("Enter your age: ")

print(name)
print(age)
```
For multiple lines of input, we can use `sys.stdin`.
```
import sys

print("Enter multiple lines (press Ctrl+D on macOS/Linux):")

text = sys.stdin.read()

print("Your input:")
print(text)
```
This reads input until the input stream ends.
### 3.4 String Length
We can use `len()` to find the number of characters.
```
name = "Python"

print(len(name))
```
Output:
```
6
```
### 3.5 Strings Are Immutable
Strings cannot be modified directly after creation.
Example:
```
name = "Python"

name[0] = "J"
```
Output:
```
TypeError: 'str' object does not support item assignment
```
However, we can create a new string:
```
name = "Python"
name = "J" + name[1:]

print(name)
```
Output:
```
Jython
```
---
# 4. Boolean (`bool`)
Boolean represents logical values.
It has only two possible values:
- `True`
    
- `False`
Example:
```
a = True
b = False

print(a)
print(b)

print(type(a))
```
Output:
```
True
False
<class 'bool'>
```
### Boolean Operations
Python supports logical operators:

|Operator|Meaning|
|---|---|
|`and`|Both conditions must be True|
|`or`|At least one condition must be True|
|`not`|Reverses the Boolean value|

Example:
```
a = True
b = False

print(a and b)
print(a or b)
print(not a)
```
Output:
```
False
True
False
```
### Comparison Produces Boolean Values
```
a = 10
b = 20

print(a > b)
print(a < b)
print(a == b)
```
Output:
```
False
True
False
```
---
# 5. Double (`double`) in Python
Some programming languages have separate data types called:
- `float`
    
- `double`
For example, C and C++ distinguish between them.
But Python does not have a separate built-in `double` type.
In standard CPython, Python's `float` is normally implemented using C's `double`.
Example:
```
a = 10.5

print(type(a))
```
Output:
```
<class 'float'>
```
So, in ordinary Python programming:
**Python** `**float**` **≈ C** `**double**` **(usually 64-bit IEEE 754).**

---
# 6. Binary Data Types
Binary data types are used to store raw binary data (bytes).
Python has three important binary-related types:
1. `bytes`
    
2. `bytearray`
    
3. `memoryview`
## 6.1 Bytes (`bytes`)
A `bytes` object stores a sequence of bytes.
Example:
```
data = b"Hello"

print(data)
print(type(data))
```
Output:
```
b'Hello'
<class 'bytes'>
```
The `b` before the string indicates a bytes literal.
Unlike a normal string, bytes represent binary data.
Bytes are immutable.
## 6.2 Bytearray (`bytearray`)
A `bytearray` is similar to `bytes`, but it is mutable.
Example:
```
data = bytearray(b"Hello")

data[0] = 74

print(data)
```
Output :
```
bytearray(b'Jello')
```
Here, we changed the first byte.
## 6.3 Memoryview (`memoryview`)
A `memoryview` allows us to access the underlying data of an object that supports the buffer protocol without making a separate copy of that data.
Example:
```
data = bytearray(b"Hello")

view = memoryview(data)

print(view[0])
```
Output:
```
72
```
Why `72`?
Because the ASCII value of `H` is 72.

---
# 7. None Type (`NoneType`)
`None` represents the absence of a value.
It is commonly used when a variable does not currently contain a meaningful value.
Example:
```
a = None

print(a)
print(type(a))
```
Output:
```
None
<class 'NoneType'>
```
### Important: None vs 0 vs False
These are different values.
```
a = None
b = 0
c = False

print(a == b)
print(b == c)
print(a is None)
```
Output:
```
False
True
True
```
Use `is None` when checking whether a value is `None`.
Example:
```
result = None

if result is None:
    print("No result available")
```
Output:
```
No result available
```
---
# 8. Sequence Data Types
A sequence is an ordered collection of elements.
Python has three important sequence types:
1. `list`
    
2. `tuple`
    
3. `range`
Strings and bytes are also sequences.
Let's understand the three main collection types.

---
## 8.1 List (`list`)
A list is an ordered collection of elements.
We create lists using square brackets `[]`.
Example:
```
numbers = [10, 20, 30, 40]

print(numbers)
print(type(numbers))
```
Output:
```
[10, 20, 30, 40]
<class 'list'>
```
### Lists Can Store Different Data Types
One important feature of Python lists is that they can contain different types of objects.
Example:
```
my_list = [
    10,
    3.14,
    "Python",
    True,
    5 + 2j,
    None
]

print(my_list)
```
Output:
```
[10, 3.14, 'Python', True, (5+2j), None]
```
We can even store:
- Numbers
    
- Strings
    
- Single characters
    
- Other lists
    
- Tuples
    
- Dictionaries
    
- Objects of custom classes
Example:
```
data = [
    "Python",
    100,
    "A",
    [10, 20, 30],
    (1, 2, 3)
]

print(data)
```
A list can contain another list. This is called a nested list.
### Lists Are Mutable
Mutable means we can modify an object after creating it.
Example:
```
numbers = [10, 20, 30]

numbers[0] = 100

print(numbers)
```
Output:
```
[100, 20, 30]
```

The original list was modified.

---
## 8.2 Accessing List Elements Using Indexing
Every element in a list has an index.
Python uses zero-based indexing.
Example:
```
numbers = [10, 20, 30, 40, 50]

print(numbers[0])
print(numbers[1])
print(numbers[2])
print(numbers[3])
```
Output:
```
10
20
30
40
```
Index positions:

|Element|Index|
|---|---|
|10|0|
|20|1|
|30|2|
|40|3|
|50|4|

The first element starts at index `0`, not `1`.
### What Happens with `list[-1]`?
Python supports negative indexing.
Negative indexing starts from the end of a sequence.
Example:
```
numbers = [10, 20, 30, 40, 50]

print(numbers[-1])
print(numbers[-2])
print(numbers[-3])
```
Output:
```
50
40
30
```
Index positions:

|Positive Index|Negative Index|Value|
|---|---|---|
|0|-5|10|
|1|-4|20|
|2|-3|30|
|3|-2|40|
|4|-1|50|

Why does `list[-1]` return the last element?
Because Python interprets `-1` as the position one step from the end.
Similarly:
- `-1` means last element.
    
- `-2` means second-last element.
    
- `-3` means third-last element.

**Important:** `numbers[-1]` does not mean subtracting one from the list. It means accessing an element using a negative index.
If the index is outside the valid range, Python raises an `IndexError`.

---

## 8.3 Important List Functions and Methods
Python provides several built-in functions and list methods.
### 1. `append()`
Adds one element at the end of the list.
```
numbers = [10, 20, 30]

numbers.append(40)

print(numbers)
```
Output:
```
[10, 20, 30, 40]
```
### 2. `extend()`
Adds multiple elements from another iterable.
```
numbers = [10, 20]

numbers.extend([30, 40, 50])

print(numbers)
```
Output:
```
[10, 20, 30, 40, 50]
```
Difference:
- `append()` adds its argument as one element.
    
- `extend()` adds the elements from the iterable individually.
Example:
```
a = [1, 2]
a.append([3, 4])

print(a)
```
Output:
```
[1, 2, [3, 4]]
```
But:
```
a = [1, 2]
a.extend([3, 4])

print(a)
```
Output:
```
[1, 2, 3, 4]
```
### 3. `insert()`
Adds an element at a specific index.
```
numbers = [10, 20, 40]

numbers.insert(2, 30)

print(numbers)
```
Output:
```
[10, 20, 30, 40]
```
### 4. `remove()`
Removes the first matching value.
```
numbers = [10, 20, 30, 20]

numbers.remove(20)

print(numbers)
```
Output:
```
[10, 30, 20]
```
### 5. `pop()`
Removes and returns an element.
```
numbers = [10, 20, 30]

result = numbers.pop()

print(result)
print(numbers)
```
Output:
```
30
[10, 20]
```
By default, `pop()` removes the last element.
We can also specify an index:
```
numbers = [10, 20, 30]

numbers.pop(0)

print(numbers)
```
Output:
```
[20, 30]
```
### 6. `len()`
Returns the number of elements in a collection.
Technically, `len()` is a built-in function, not a list method.
```
numbers = [10, 20, 30, 40]

print(len(numbers))
```
Output:
```
4
```
### 7. `sort()`
Sorts the original list.
```
numbers = [40, 10, 30, 20]

numbers.sort()

print(numbers)
```
Output:
```
[10, 20, 30, 40]
```
For descending order:
```
numbers.sort(reverse=True)

print(numbers)
```
Output:
```
[40, 30, 20, 10]
```
### 8. `reverse()`
Reverses the order of elements in the original list.
```
numbers = [10, 20, 30]

numbers.reverse()

print(numbers)
```
Output:
```
[30, 20, 10]
```
### 9. `count()`
Counts how many times a value appears.
```
numbers = [10, 20, 10, 30, 10]

print(numbers.count(10))
```
Output:
```
3
```
### 10. `index()`
Returns the index of the first matching element.
```
numbers = [10, 20, 30, 40]

print(numbers.index(30))
```
Output:
```
2
```
### 11. `clear()`
Removes all elements from the list.
```
numbers = [10, 20, 30]

numbers.clear()

print(numbers)
```
Output:
```
[]
```
### 12. `copy()`
Creates a shallow copy of the list.
We will understand shallow copying and deep copying later.

---
# 9. Slicing in Python
Slicing means extracting a portion of a sequence.
We can use slicing with:
- Lists
    
- Tuples
    
- Strings
    
- Ranges
Syntax:
```
sequence[start:stop:step]
```
Where:
- `start`: Starting index (included).
    
- `stop`: Ending index (excluded).
    
- `step`: How many positions to move each time.
Example:
```
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])
```
Output:
```
[20, 30, 40]
```
Why?
Because:
- Starting index = 1
    
- Stopping index = 4
    
- Python includes indexes 1, 2, and 3.
    
- Index 4 is excluded
### 9.1 Basic Slicing Examples
```
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[0:3])
print(numbers[2:5])
print(numbers[1:4])
```
Output:
```
[10, 20, 30]
[30, 40, 50]
[20, 30, 40]
```
### 9.2 What Does `[:]` Mean?
This is an important slicing concept.
```
numbers = [10, 20, 30, 40]

print(numbers[:])
```
Output:
```
[10, 20, 30, 40]
```
When we leave the start and stop positions empty, Python uses the beginning and end of the sequence.
So:
```
numbers[:]
```
Means:
```
numbers[0:len(numbers)]
```
For a list, this creates a shallow copy of the list.
It is not the same list object.
Example:
```
a = [10, 20, 30]

b = a[:]

b[0] = 100

print(a)
print(b)
```
Output:
```
[10, 20, 30]
[100, 20, 30]
```
The original list was not changed.
However, this is only a shallow copy. Nested objects are still shared.
### 9.3 Omitting Start or Stop
```
numbers = [10, 20, 30, 40, 50]

print(numbers[:3])
print(numbers[2:])
```
Output:
```
[10, 20, 30]
[30, 40, 50]
```
- `numbers[:3]` means from the beginning up to index 3.
    
- `numbers[2:]` means from index 2 to the end.
### 9.4 Using Step
```
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[::2])
```
Output:
```
[10, 30, 50]
```
Here, step is 2.
Python takes every second element.
### 9.5 Reversing a List Using Slicing
```
numbers = [10, 20, 30, 40, 50]

print(numbers[::-1])
```
Output:
```
[50, 40, 30, 20, 10]
```
Here, `-1` means move backward through the sequence.
**Remember:**

| Slicing   | Meaning              |
| --------- | -------------------- |
| `a[:]`    | Entire sequence      |
| `a[1:]`   | From index 1 to end  |
| `a[:3]`   | Beginning to index 2 |
| `a[1:4]`  | Index 1 to 3         |
| `a[::2]`  | Every second element |
| `a[::-1]` | Reverse the sequence |
| `a[-3:]`  | Last three elements  |

---
# 10. Tuple (`tuple`)
A tuple is another ordered collection of elements.
It is similar to a list, but it is immutable.
We create tuples using parentheses `()`.
Example:
```
numbers = (10, 20, 30, 40)

print(numbers)
print(type(numbers))
```
Output:
```
(10, 20, 30, 40)
<class 'tuple'>
```
### Accessing Tuple Elements
Tuples support indexing and slicing.
```
numbers = (10, 20, 30, 40)

print(numbers[0])
print(numbers[-1])
print(numbers[1:3])
```
Output:
```
10
40
(20, 30)
```
### Tuples Are Immutable
We cannot directly modify their elements.
Example:
```
numbers = (10, 20, 30)

numbers[0] = 100
```
Output:
```
TypeError: 'tuple' object does not support item assignment
```
### Single-Element Tuple
There is an interesting rule.
```
a = (10)

print(type(a))
```
Output:
```
<class 'int'>
```
This is not a tuple.
To create a tuple with one element, we need a comma.
```
a = (10,)

print(type(a))
```
Output:
```
<class 'tuple'>
```
---
# 11. Difference Between List and Tuple
Both lists and tuples are ordered collections.
However, they have some important differences.

|Feature|List|Tuple|
|---|---|---|
|Syntax|`[]`|`()`|
|Ordered|Yes|Yes|
|Mutable|Yes|No|
|Indexing|Yes|Yes|
|Slicing|Yes|Yes|
|Duplicate values|Allowed|Allowed|
|Different data types|Allowed|Allowed|
|Add elements|Yes|No|
|Remove elements|Yes|No|
|Typical use|Changeable data|Fixed collection|

### Example: List
```
a = [10, 20, 30]

a.append(40)
a[0] = 100

print(a)
```
Output:
```
[100, 20, 30, 40]
```
### Example: Tuple
```
a = (10, 20, 30)

print(a)
```
Output:
```
(10, 20, 30)
```
We cannot directly add or remove tuple elements.
**When should we use them?**
- Use a list when the collection needs to change.
    
- Use a tuple when you want an immutable sequence of elements.
Important: A tuple is immutable, but if it contains a mutable object such as a list, that inner object can still be modified.
Example:
```
a = (10, 20, [30, 40])

a[2].append(50)

print(a)
```
Output:
```
(10, 20, [30, 40, 50])
```
The tuple structure remains unchanged, but the nested list changes.

---
# 12. Range (`range`)
The `range` type represents an immutable sequence of integers.
It is commonly used in loops.
Example:
```
a = range(5)

print(a)
print(type(a))
```
Output:
```
range(0, 5)
<class 'range'>
```
Notice that Python does not directly print all the numbers.
A range object represents the sequence rather than storing a normal list of all its elements.
### 12.1 Using Range with a Loop
```
for i in range(5):
    print(i)
```
Output:
```
0
1
2
3
4
```
`range(5)` generates values from 0 up to 4.
The ending value is excluded.
### 12.2 Range with Start and Stop
Syntax:
```
range(start, stop)
```
Example:
```
for i in range(1, 6):
    print(i)
```
Output:
```
1
2
3
4
5
```
### 12.3 Range with Step
Syntax:
```
range(start, stop, step)
```
Example:
```
for i in range(0, 11, 2):
    print(i)
```
Output:
```
0
2
4
6
8
10
```
Here, Python increases the value by 2 each time.
### 12.4 Converting Range into a List
If we want to display or store all the numbers as a list, we can use `list()`.
Example:
```
a = range(5)

numbers = list(a)

print(numbers)
```
Output:
```
[0, 1, 2, 3, 4]
```
Another example:
```
numbers = list(range(1, 11))

print(numbers)
```
Output:
```
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```
### 12.5 Reverse Range
```
for i in range(5, 0, -1):
    print(i)
```
Output:
```
5
4
3
2
1
```
### Range vs List

| Feature                                      | Range | List            |
| -------------------------------------------- | ----- | --------------- |
| Ordered                                      | Yes   | Yes             |
| Mutable                                      | No    | Yes             |
| Indexing                                     | Yes   | Yes             |
| Slicing                                      | Yes   | Yes             |
| Stores elements as a normal collection       | No    | Yes             |
| Memory efficient for large integer sequences | Yes   | Depends on size |
| Can use in loops                             | Yes   | Yes             |

---
# 13. Mutable vs Immutable Data Types
This is one of the most important concepts in Python.
## 13.1 What Is Mutable?
Mutable means an object can be modified after it has been created.
Example:
```
numbers = [10, 20, 30]

numbers[0] = 100

print(numbers)
```
Output:
```
[100, 20, 30]
```
The original list object was modified.
## 13.2 What Is Immutable?
Immutable means an object cannot be modified after it has been created.
Example:
```
name = "Python"

name[0] = "J"
```
Output:
```
TypeError: 'str' object does not support item assignment
```
We cannot directly change the contents of the original string.
## 13.3 Common Mutable and Immutable Types

| Data Type   | Mutable / Immutable |
| ----------- | ------------------- |
| `int`       | Immutable           |
| `float`     | Immutable           |
| `complex`   | Immutable           |
| `bool`      | Immutable           |
| `str`       | Immutable           |
| `bytes`     | Immutable           |
| `bytearray` | Mutable             |
| `list`      | Mutable             |
| `tuple`     | Immutable           |
| `range`     | Immutable           |
| `dict`      | Mutable             |
| `set`       | Mutable             |
| `frozenset` | Immutable           |
| `NoneType`  | Immutable           |

**Important:** Mutability belongs to objects, not variable names.
A variable can be reassigned to another object, even if its previous object was immutable.

---
# 14. Mapping Type: Dictionary (`dict`)
A dictionary stores data in key-value pairs.
It is created using curly braces `{}`.
Syntax:
```
dictionary = {
    key: value
}
```
Example:
```
student = {
    "name": "Yousuf",
    "age": 23,
    "department": "ECE",
    "university": "RUET"
}

print(student)
print(type(student))
```
Output:
```
{'name': 'Yousuf', 'age': 23, 'department': 'ECE', 'university': 'RUET'}
<class 'dict'>
```
### 14.1 Accessing Dictionary Values
We use keys to access values.
```
student = {
    "name": "Yousuf",
    "age": 23
}

print(student["name"])
print(student["age"])
```
Output:
```
Yousuf
23
```
### 14.2 Adding New Values
```
student = {
    "name": "Yousuf",
    "age": 23
}

student["department"] = "ECE"

print(student)
```
Output:
```
{'name': 'Yousuf', 'age': 23, 'department': 'ECE'}
```
### 14.3 Modifying Existing Values
```
student = {
    "name": "Yousuf",
    "age": 23
}

student["age"] = 24

print(student)
```
Output:
```
{'name': 'Yousuf', 'age': 24}
```
### 14.4 Removing Values
```
student = {
    "name": "Yousuf",
    "age": 23
}

student.pop("age")

print(student)
```
Output:
```
{'name': 'Yousuf'}
```
### 14.5 Important Dictionary Methods
```
student = {
    "name": "Yousuf",
    "age": 23,
    "department": "ECE"
}

print(student.keys())
print(student.values())
print(student.items())
```
Output:
```
dict_keys(['name', 'age', 'department'])
dict_values(['Yousuf', 23, 'ECE'])
dict_items([('name', 'Yousuf'), ('age', 23), ('department', 'ECE')])
```
Some important methods:

|Method|Purpose|
|---|---|
|`keys()`|Returns all keys|
|`values()`|Returns all values|
|`items()`|Returns key-value pairs|
|`get()`|Retrieves a value safely|
|`update()`|Adds or updates entries|
|`pop()`|Removes an entry|
|`clear()`|Removes everything|
|`copy()`|Creates a shallow copy|

### Important Dictionary Properties
- Dictionaries are mutable.
    
- Keys must be hashable.
    
- Values can be of different data types.
    
- Keys are unique.
    
- Dictionaries preserve insertion order in modern Python.

---

# 15. Basic Python Modules
A module is a Python file containing reusable code such as functions, classes, and variables.
Python provides many built-in modules.
We can import them and use their functionality instead of writing everything ourselves.
Let's explore some useful modules.

---
## 15.1 Math Module
The `math` module provides mathematical functions and constants.
First, import it:
```
import math
```
### Using `math.pi`
`math.pi` provides the value of π (pi).
```
import math

print(math.pi)
```
Output:
```
3.141592653589793
```
### Other Useful Math Functions
**1.** `math.sqrt()`
Calculates the square root.
```
import math

print(math.sqrt(25))
```
Output:
```
5.0
```
**2.** `math.pow()`
Calculates a number raised to a power and returns a float.
```
import math

print(math.pow(2, 3))
```
Output:
```
8.0
```
We can also use the `**` operator.
```
print(2 ** 3)
```
Output:
```
8
```
**3.** `math.ceil()`
Rounds a number upward to the nearest integer.
```
import math

print(math.ceil(4.2))
```
Output:
```
5
```
**4.** `math.floor()`
Rounds a number downward to the nearest integer.
```
import math

print(math.floor(4.8))
```
Output:
```
4
```
**5.** `math.factorial()`
Calculates factorial.
```
import math

print(math.factorial(5))
```
Output:
```
120
```
Because : 5! = 5 x 4 x 3 x 2 x 1  
**6.** `math.gcd()`
Calculates the greatest common divisor.
```
import math

print(math.gcd(12, 18))
```
Output:
```
6
```
---
## 15.2 Random Module
The `random` module provides functions for generating pseudorandom values.
First, import it:
```
import random
```
### 1. `random.choice()`
Selects one random element from a non-empty sequence.
Example:
```
import random

fruits = ["Apple", "Banana", "Mango", "Orange"]

result = random.choice(fruits)

print(result)
```
Possible output:
```
Mango
```
The output may be different each time.
### 2. `random.randint()`
Generates a random integer between two specified values, including both endpoints.
```
import random

number = random.randint(1, 10)

print(number)
```
Possible output:
```
7
```
### 3. `random.random()`
Generates a random floating-point number from 0.0 up to, but not including, 1.0.
```
import random

print(random.random())
```
output:
```
0.735281
```
### 4. `random.shuffle()`
Shuffles a list in place.
```
import random

numbers = [1, 2, 3, 4, 5]

random.shuffle(numbers)

print(numbers)
```
Possible output:
```
[3, 1, 5, 2, 4]
```
The order can change every time.
**Note:** The `random` module is suitable for simulations and ordinary random selection, not security-sensitive random values.

---
# 16. Copy Module: Shallow Copy and Deep Copy
Python provides a module called `copy`.
It helps us create copies of objects.
Import it:
```
import copy
```
Before understanding shallow and deep copying, let's understand a small concept.
## 16.1 Reference and Assignment
Consider:
```
a = [10, 20, 30]

b = a

print(a)
print(b)
```
Output:
```
[10, 20, 30]
[10, 20, 30]
```
Now change `b`.
```
a = [10, 20, 30]

b = a

b[0] = 100

print(a)
print(b)
```
Output:
```
[100, 20, 30]
[100, 20, 30]
```
Why did both lists change?
Because `b = a` does not create a new list.
Both variables refer to the same list object.
Conceptually:
```
a ─────┐
       ├────> [100, 20, 30]
b ─────┘
```
Now let's understand copying.
## 16.2 Shallow Copy
A shallow copy creates a new outer object but does not recursively copy the objects inside it.
Example:
```
import copy

a = [10, 20, 30]

b = copy.copy(a)

b[0] = 100

print(a)
print(b)
```
Output:
```
[10, 20, 30]
[100, 20, 30]
```
Here, `a` and `b` are separate outer lists.
Changing an element of `b` does not affect `a`.
But what happens with nested lists?
### Shallow Copy with Nested Lists
```
import copy

a = [[10,20],30]

b = copy.copy(a)

print(a)

print(b)

a[1] = 40

a[0][0] = 100

print(a)

print(b)
```
Output:
```
[[10, 20], 30]
[[10, 20], 30]
[[100, 20], 40]
[[100, 20], 30]
```
Why did the original list change?
Because shallow copying only creates a new outer list.
The inner lists are still shared.
Conceptually:
```
a ─────> [ inner_list_1, inner_list_2 ]
                   ↑
b ─────> [ inner_list_1, inner_list_2 ]
```
Both outer lists point to the same inner lists.

---
## 16.3 Deep Copy
A deep copy creates a new outer object and recursively copies nested objects.
Example:
```
import copy

a = [[10, 20], [30, 40]]

b = copy.deepcopy(a)

b[0][0] = 100

print(a)
print(b)
```
Output:
```
[[10, 20], [30, 40]]
[[100, 20], [30, 40]]
```
Why?
Because the nested lists were copied too.
Conceptually:
```
a ─────> [ inner_list_1, inner_list_2 ]

b ─────> [ copied_inner_1, copied_inner_2 ]
```
Now the nested objects are independent.
### Shallow Copy vs Deep Copy

| Feature                           | Shallow Copy   | Deep Copy         |
| --------------------------------- | -------------- | ----------------- |
| Creates a new outer object        | Yes            | Yes               |
| Copies nested objects recursively | No             | Yes               |
| Shares nested objects             | Yes            | Normally no       |
| Function                          | `copy.copy()`  | `copy.deepcopy()` |
| Speed                             | Usually faster | Usually slower    |
| Memory usage                      | Usually lower  | Usually higher    |

### Another Way to Make a Shallow Copy
For lists, we can use:
```
a = [10, 20, 30]

b = a.copy()
```
Or:
```
b = a[:]
```
Both create shallow copies.
**Remember:**
- `b = a` → Same object.
    
- `copy.copy(a)` → New outer object, nested objects shared.
    
- `copy.deepcopy(a)` → Recursively copies nested objects.
---

# 17. Quick Revision: Important Python Concepts

|Concept|Meaning|
|---|---|
|`int`|Whole numbers|
|`float`|Decimal numbers|
|`complex`|Real and imaginary numbers|
|`str`|Text|
|`char`|No separate built-in type in Python|
|`bool`|True or False|
|`double`|No separate built-in type; Python float is usually double precision|
|`bytes`|Immutable binary data|
|`bytearray`|Mutable binary data|
|`NoneType`|Represents absence of a value|
|`list`|Mutable ordered collection|
|`tuple`|Immutable ordered collection|
|`range`|Immutable sequence of integers|
|`dict`|Mutable key-value collection|
|`set`|Mutable collection of unique elements|
|`frozenset`|Immutable set|
|`append()`|Adds an element to a list|
|`len()`|Returns the number of elements|
|`[:]`|Creates a shallow slice of a list|
|`[-1]`|Accesses the last element|
|`2 ** 100`|Calculates 2 raised to the power of 100|
|`math.pi`|Provides the value of π|
|`random.choice()`|Selects a random element|
|`copy.copy()`|Creates a shallow copy|
|`copy.deepcopy()`|Creates a deep copy|

## 18. Final Practice Code
This small program combines several concepts from this note.
```
import math
import random
import copy

# Numeric types
a = 100
b = 3.14
c = 2 + 5j

# String
name = "Python"

# Boolean
is_learning = True

# List
numbers = [10, 20, 30, 40, 50]

# Accessing elements
print(numbers[0])
print(numbers[-1])

# List methods
numbers.append(60)
print(numbers)

# Slicing
print(numbers[1:4])
print(numbers[::-1])

# Tuple
coordinates = (10, 20)

# Range
print(list(range(1, 6)))

# Dictionary
student = {
    "name": "Yousuf",
    "department": "ECE"
}

print(student["name"])

# Math module
print(math.pi)
print(math.sqrt(25))

# Random module
print(random.choice(numbers))

# Shallow copy
shallow = copy.copy(numbers)

# Deep copy
deep = copy.deepcopy(numbers)

print(shallow)
print(deep)

# Large integer
print(2 ** 100)
```
---
# 20. Arithmetic Operations in Python
Python supports the standard arithmetic operations.
Example:
```
num1 = 23       # int
num2 = 23.33    # float
num3 = 42.567   # float

sum = num1 + num2 + num3
sub = num3 - num1
mult = num1 * num2 * num3
div = num3 / num1
remainder = 5 % 2

print(sum)
print(sub)
print(mult)
print(div)
print(remainder)
```
### Arithmetic Operators

| Operator | Meaning             | Example  | Result |
| -------- | ------------------- | -------- | ------ |
| `+`      | Addition            | `5 + 2`  | 7      |
| `-`      | Subtraction         | `5 - 2`  | 3      |
| `*`      | Multiplication      | `5 * 2`  | 10     |
| `/`      | Division            | `5 / 2`  | 2.5    |
| `//`     | Floor division      | `5 // 2` | 2      |
| `%`      | Modulus (remainder) | `5 % 2`  | 1      |
| `**`     | Power               | `2 ** 3` | 8      |

**Important:** `sum` is also the name of Python's built-in `sum()` function. Prefer variable names such as `total` instead of `sum` to avoid shadowing built-in functions.
### Type Conversion in Arithmetic
Python automatically handles arithmetic between integers and floats.
```
x = 4.23 + 5

print(x)
print(type(x))
```
Output:
```
9.23
<class 'float'>
```
This is valid Python. There is no rule that this is rejected in professional code reviews.
If we explicitly want an integer conversion:
```
x = int(4.23) + 5

print(x)
```
Output:
```
9
```
Here, `int()` converts the float to an integer by removing the decimal portion (truncating toward zero).
**Remember:** Python does not use C-style casting syntax such as `(int)4.23`. Use `int(4.23)`.

---
# 21. Complex Number Operations
Python supports complex numbers using `j` to represent the imaginary part.
Example:
```
complex_num1 = 5 + 7j
complex_num2 = 6 - 9j

sum_complex = complex_num1 + complex_num2
sub_complex = complex_num1 - complex_num2
mult_complex = complex_num1 * complex_num2
div_complex = complex_num1 / complex_num2

print(sum_complex)
print(sub_complex)
print(mult_complex)
print(div_complex)
```
### Complex Numbers: Division and Operator Precedence
In Python, `j` represents the imaginary unit when written as `1j`.
**Example:**
```
print(5 + 3/2j)
```
Output:
```
(5-1.5j)
```
**Why does this happen?**
Python interprets `3/2j` as:
```
3 / (2j)
```
We know:
```
1 / j = -j
```
Therefore:
```
5 + 3/(2j)
= 5 - 1.5j
```
**What if we want** `**5 + (3/2)j**` **instead?**
Write either:
```
print(5 + (3/2)*1j)
```
or:
```
print(5 + 3j/2)
```
Output:
```
(5+1.5j)
```
**Remember:**

|Python expression|Meaning|
|---|---|
|`3/2j`|`3 / (2j)`|
|`3j/2`|`(3j) / 2`|
|`(3/2)*1j`|`(3/2) × j`|
|`1j`|Imaginary unit|

**Key point:** Python follows operator precedence. Use parentheses when you want to make the intended calculation clear.
We should write:
```
com_num = 5 + (3/2)*1j
```
Or:
```
com_num = 5 + 3j/2
```
Output:
```
(5+1.5j)
```
**Important:** The `1` in `1j` is necessary when writing the first expression in that form. Python does not recognize `j` alone as a variable or imaginary unit.

---
# 22. Floor Division and Rounding Functions
Python provides different ways to handle decimal numbers.
Three important mathematical functions are:
1. `floor()`
    
2. `trunc()`
    
3. `ceil()`
First, import the math module:
```
import math
```
## 22.1 Floor (`math.floor()`)
Floor returns the greatest integer less than or equal to the given number.
Example:
```
import math

floor_val = math.floor(3.5)
neg_floor_val = math.floor(-3.5)

print(floor_val)
print(neg_floor_val)
```
Output:
```
3
-4
```
Why does `-3.5` become `-4`?
Because: -4 < -3.5 < -3  
The greatest integer that is less than or equal to -3.5 is -4.
## 22.2 Truncation (`math.trunc()`)
Truncation removes the decimal portion and moves toward zero.
```
import math

trunc_val = math.trunc(3.5)
neg_trunc_val = math.trunc(-3.5)

print(trunc_val)
print(neg_trunc_val)
```
Output:
```
3
-3
```
## 22.3 Ceiling (`math.ceil()`)
Ceiling returns the smallest integer greater than or equal to the given number.
```
import math

ceil_val = math.ceil(3.4)
neg_ceil_val = math.ceil(-3.4)

print(ceil_val)
print(neg_ceil_val)
```
Output:
```
4
-3
```
## 22.4 Difference Between Floor, Truncation and Ceiling

| Number | Floor | Truncation | Ceiling |
| ------ | ----- | ---------- | ------- |
| 3.5    | 3     | 3          | 4       |
| -3.5   | -4    | -3         | -3      |
| 4.8    | 4     | 4          | 5       |
| -4.8   | -5    | -4         | -4      |

### Important: `//` vs `math.floor()`
Floor division (`//`) performs division and rounds the result down toward negative infinity.
```
print(5 // 2)
print(-5 // 2)
```
Output:
```
2
-3
```
Compare this with truncation:
```
import math

print(math.trunc(-5 / 2))
```
Output:
```
-2
```
So, floor division and truncation are not the same.

---
# 23. Boolean Values and Comparison Operators
Boolean values represent logical conditions.
Python has two Boolean values:
- `True`
    
- `False`
They are represented numerically as:
- `True` = 1
    
- `False` = 0
Example:
```
flag1 = True
flag2 = False

print(int(flag1))
print(int(flag2))
```
Output:
```
1
0
```
### 23.1 Comparison Operators
Comparison operators compare two values and return a Boolean result.
Example:
```
con1 = 1 == 2
con2 = 2 > 1
con3 = 3 < 4
con4 = 2 != 4
con5 = 4 >= 4
con6 = 6 <= 5

print(con1)
print(con2)
print(con3)
print(con4)
print(con5)
print(con6)
```
Output:
```
False
True
True
True
True
False
```
### Comparison Operator Table

|Operator|Meaning|Example|Result|
|---|---|---|---|
|`==`|Equal to|`1 == 2`|False|
|`!=`|Not equal to|`2 != 4`|True|
|`>`|Greater than|`5 > 3`|True|
|`<`|Less than|`2 < 4`|True|
|`>=`|Greater than or equal to|`4 >= 4`|True|
|`<=`|Less than or equal to|`3 <= 2`|False|

**Remember:** `=` assigns a value, whereas `==` compares two values.

---
# 24. Multiple Values in a Print Statement and Tuples
Python allows us to print multiple values in one `print()` statement.
Example:
```
x = 2
y = 3
z = 4

print(x, y, z)
print(x * 2, y + 4, z / 2)
```
Output:
```
2 3 4
4 7 2.0
```
**Important correction:** Python does not automatically treat these values as a tuple.
The commas separate multiple arguments passed to `print()`.
If we want to create a tuple, we explicitly use parentheses and commas:
```
values = (x, y, z)

print(values)
```
Output:
```
(2, 3, 4)
```
We can also create a tuple without parentheses:
```
values = x, y, z

print(values)
```
Output:
```
(2, 3, 4)
```
This is called tuple packing.

---
# 25. Operator Precedence and Code Readability
Python follows operator precedence when evaluating expressions.
For example:
```
x = 2
y = 3
z = 4

var1 = x + y * z

print(var1)
```
Output:
```
14
```
Why?
Multiplication has higher precedence than addition.
So Python evaluates: 2+(3\times4)=14  
If we want addition to happen first:
```
var1 = (x + y) * z

print(var1)
```
Output:
```
20
```
### Important Best Practice
Parentheses should be used when they make the intended order of operations clearer.
However, parentheses are not mandatory around every operation.
For example, both expressions below are valid:
```
result = x + y * z

result = x + (y * z)
```
The second version makes the intended grouping explicit.
**Industry practice:** Prioritize correctness, clarity, consistency, and maintainability rather than adding unnecessary parentheses everywhere.

---
# 26. Operator Overloading in Python
Python operators can behave differently depending on the types of their operands.
This behavior is called operator overloading.
For example, the `+` operator performs addition with numbers but concatenation with strings.
Example:
```
num1 = 10
num2 = 20

print(num1 + num2)
```
Output:
```
30
```
Now consider:
```
str1 = "chai"
str2 = "code"

print(str1 + str2)
```
Output:
```
chaicode
```
Why?
Because Python understands that both operands are strings, so `+` performs string concatenation instead of numerical addition.
Operator overloading is also supported in user-defined classes through special methods such as:
- `__add__()`
    
- `__sub__()`
    
- `__mul__()`
---
# 27. Large Integer Calculations
Python supports arbitrary-precision integers.
This means we can calculate extremely large integer values without manually choosing a larger integer type.
The `**` operator represents exponentiation.
Example:
```
print(2 ** 100)
print(2 ** 1000)
```
The first expression calculates: 2^{100} 
The second calculates: 2^{1000}  
Python can print the complete integer value.
Unlike ordinary floating-point calculations, Python integers do not lose precision just because the number has many digits.
Their practical limit depends on available memory and resources.

---

# 28. Number Systems and Base Conversion
Computers represent information using binary numbers, but Python also supports decimal, octal, and hexadecimal representations.
The four common number systems are:

|Number System|Base|Digits|
|---|---|---|
|Binary|2|0, 1|
|Octal|8|0–7|
|Decimal|10|0–9|
|Hexadecimal|16|0–9, A–F|

## 28.1 Writing Numbers in Different Bases
Python uses prefixes to identify different number bases.
### Octal
Prefix: `0o`
```
oct_dig = 0o20

print(oct_dig)
```
Output:
```
16
```
### Hexadecimal
Prefix: `0x`
```
hex_dig = 0xFF

print(hex_dig)
```
Output:
```
255
```
### Binary
Prefix: `0b`
```
bin_dig = 0b0110

print(bin_dig)
```
Output:
```
6
```
## 28.2 Converting Strings into Decimal Integers
We can use `int()` with a base argument.
Syntax:
```
int(string, base)
```
Example:
```
oct_dig = int("20", 8)
hex_dig = int("FF", 16)
bin_dig = int("0110", 2)

print(oct_dig)
print(hex_dig)
print(bin_dig)
```
Output:
```
16
255
6
```
## 28.3 Converting Decimal into Other Bases
Python provides three useful built-in functions.
```
print(oct(20))
print(hex(64))
print(bin(12))
```
Output:
```
0o24
0x40
0b1100
```

| Function | Conversion                            |
| -------- | ------------------------------------- |
| `bin()`  | Decimal to binary representation      |
| `oct()`  | Decimal to octal representation       |
| `hex()`  | Decimal to hexadecimal representation |

These functions return strings containing the appropriate prefixes.

---
# 29. Bitwise Operators
Bitwise operators perform operations directly on the binary representation of integers.
They are especially useful in:
- Computer architecture
    
- Embedded systems
    
- Microprocessors
    
- Networking
    
- Low-level programming
### 29.1 Binary Representation
For example:
```
Decimal 4 = Binary 0100
Decimal 8 = Binary 1000
Decimal 12 = Binary 1100
```
### 29.2 Left Shift (`<<`)
Left shift moves the binary bits toward the left.
Example:

```
num = 12

result = num << 1

print(result)
```
Output:
```
24
```
Explanation:
```
12 = 00001100

12 << 1

     00011000 = 24
```
Another example:
```
left = 14 << 2

print(left)
```
Output:
```
56
```
Explanation:
```
14 = 00001110

14 << 2

     00111000 = 56
```
For non-negative integers:
### 29.3 Right Shift (`>>`)
Right shift moves the binary bits toward the right.
Example:
```
num = 12

result = num >> 1

print(result)
```
Output:
```
6
```
Explanation:
```
12 = 00001100

12 >> 1

     00000110 = 6
```
Another example:
```
right = 14 >> 2

print(right)
```
Output:
```
3
```
Explanation:
```
14 = 00001110

14 >> 2

     00000011 = 3
```
For non-negative integers:
### 29.4 Other Bitwise Operators

| Operator | Meaning     | Example  |
| -------- | ----------- | -------- |
| `&`      | Bitwise AND | `5 & 3`  |
| `\|`     | Bitwise OR  | `5 \| 3` |
| `^`      | Bitwise XOR | `5 ^ 3`  |
| `~`      | Bitwise NOT | `~5`     |
| `<<`     | Left shift  | `5 << 1` |
| `>>`     | Right shift | `5 >> 1` |

Example:
```
a = 5
b = 3

print(a & b)
print(a | b)
print(a ^ b)
print(~a)
```
Output:
```
1
7
6
-6
```
**Note:** Python uses arbitrary-precision signed integers. Its bitwise NOT operation follows the identity `~x == -x - 1`.

---
# 30. Random Module: Additional Functions
The `random` module provides pseudorandom values.
Import:
```
import random
```
### 30.1 `random.random()`
Generates a random floating-point value:
Example:
```
print(random.random())
```
Possible output:
```
0.735281
```
### 30.2 `random.choice()`
Selects one random element from a sequence.
```
list1 = ["chai", 3.15, "coffee", 4]

print(random.choice(list1))
```
Possible output:
```
coffee
```
The result can change each time.
### 30.3 `random.shuffle()`
Randomly rearranges the elements of a mutable sequence, such as a list.
```
list1 = ["chai", 3.15, "coffee", 4]

random.shuffle(list1)

print(list1)
```
Possible output:
```
['coffee', 3.15, 4, 'chai']
```
Another possible output:
```
['chai', 3.15, 4, 'coffee']
```
**Important:** `random.shuffle()` modifies the original list and returns `None`.
It does not return a newly shuffled list.

---
# 31. Floating-Point Precision and Decimal Module
Python's `float` uses binary floating-point representation.
Because some decimal fractions cannot be represented exactly in binary, calculations can sometimes produce small precision differences.
Example:
```
sum_x = 0.1 + 0.1 + 0.1

print(sum_x)
```
Output:
```
0.30000000000000004
```
This is not a Python bug. It is a consequence of binary floating-point representation.
## 31.1 Solving Decimal Precision Issues with `Decimal`=
Python provides the `decimal` module.
Example:
```
from decimal import Decimal

sum_y = Decimal("0.1") + Decimal("0.1") + Decimal("0.1")

print(sum_y)
```
Output:
```
0.3
```
Why use strings?
Because `Decimal("0.1")` represents the decimal value exactly, whereas converting an already-created float can preserve its binary approximation.
Example:
```
from decimal import Decimal

a = Decimal("0.1")
b = Decimal("0.2")

print(a + b)
```
Output:
```
0.3
```
Use `Decimal` when exact decimal arithmetic is important, such as financial calculations.

---

# 32. Fractions Module
Python also provides a `fractions` module for working with rational numbers.
A rational number can be represented as:
Where `a` and `b` are integers and `b` is not zero.
### 32.1 Using `fractions.Fraction`
```
import fractions

frac1 = fractions.Fraction(2, 7)

print(frac1)
```
Output:
```
2/7
```
### 32.2 Importing Fraction Directly
Instead of importing the entire module, we can import only the `Fraction` class.
```
from fractions import Fraction

frac1 = Fraction(3, 7)

print(frac1)
```
Output:
```
3/7
```
### 32.3 Fraction Arithmetic
```
from fractions import Fraction

a = Fraction(1, 2)
b = Fraction(1, 3)

print(a + b)
print(a * b)
```
Output:
```
5/6
1/6
```
Python automatically simplifies fractions.
For example:
```
print(Fraction(2, 4))
```
Output:
```
1/2
```
---

# 33. Set (`set`)
A set is a collection of unique elements.
Sets are:
- Mutable
    
- Unordered
    
- Do not allow duplicate elements
    
- Do not support indexing
We create sets using curly braces `{}`.
Example:
```
numbers = {1, 1, 2}

print(numbers)
```
Output:
```
{1, 2}
```
Duplicate values are automatically removed.
### 33.1 Set with Different Data Types
```
numbers2 = {1, 2, 3, 4, "chai", 3.15}

print(numbers2)
```
A set can contain elements of different hashable data types.
Note: Sets do not guarantee an element's display position. Do not depend on the order of printed elements.
### 33.2 Adding Elements
We use `add()` to insert one element.
```
numbers2 = {1, 2, 3, 4, "chai", 3.15}

numbers2.add(7)

print(numbers2)
```
The element `7` is added to the set.
It is not necessarily added at the end because sets are unordered.
### 33.3 Removing Elements
```
numbers = {1, 2, 3, 4}

numbers.remove(3)

print(numbers)
```
Output:
```
{1, 2, 4}
```
We can also use `discard()`.
```
numbers.discard(10)
```
Difference:
- `remove()` raises a `KeyError` if the element does not exist.
    
- `discard()` does not raise an error if the element does not exist.
---
# 34. Frozenset (`frozenset`)
A frozenset is an immutable version of a set.
It does not allow adding or removing elements after creation.
Example:
```
number_froz = frozenset([1, 2, 3, 4])

print(number_froz)
print(type(number_froz))
```
Possible output:
```
frozenset({1, 2, 3, 4})
<class 'frozenset'>
```
Unlike a normal set:
```
number_froz.add(5)
```
This raises an `AttributeError` because frozensets do not support `add()`.
### Set vs Frozenset

| Feature                 | Set | Frozenset                         |
| ----------------------- | --- | --------------------------------- |
| Mutable                 | Yes | No                                |
| Unique elements         | Yes | Yes                               |
| Unordered               | Yes | Yes                               |
| Add elements            | Yes | No                                |
| Remove elements         | Yes | No                                |
| Can be a dictionary key | No  | Yes, if its elements are hashable |

---
# 35. Set Operations
Sets support mathematical operations such as intersection, union, and difference.
Consider:
```
numbers = {1, 1, 2}
numbers2 = {1, 2, 3, 4, "chai", 3.15, 7}
```
## 35.1 Intersection (`&`)
Intersection returns the elements that exist in both sets.
```
int_sec = numbers & numbers2

print(int_sec)
```
Output:
```
{1, 2}
```
Mathematical notation:
## 35.2 Union (`|`)
Union combines all unique elements from both sets.
```
union_set = numbers | numbers2

print(union_set)
```
Possible output:
```
{1, 2, 3, 4, 'chai', 3.15, 7}
```
Mathematical notation:
## 35.3 Difference (`-`)
Difference returns elements that exist in the first set but not in the second set.
```
diff_set = numbers - numbers2

print(diff_set)
```
Output:
```
set()
```
Why?
Because all elements of `numbers` are already present in `numbers2`.
Mathematical notation:
### 35.4 Symmetric Difference (`^`)
Returns elements that exist in either set, but not in both.
```
symmetric_diff = numbers ^ numbers2

print(symmetric_diff)
```
Possible output:
```
{3, 4, 'chai', 3.15, 7}
```
Mathematical notation:
### Set Operations Summary

|Operator|Operation|Meaning|
|---|---|---|
|`&`|Intersection|Common elements|
|`\|`|Union|All unique elements|
|`-`|Difference|Elements in first set only|
|`^`|Symmetric difference|Elements not common to both|

---
# 36. Final Quick Revision: New Concepts

| Concept        | Example             | Purpose                          |
| -------------- | ------------------- | -------------------------------- |
| Addition       | `a + b`             | Adds values                      |
| Modulus        | `a % b`             | Returns remainder                |
| Floor division | `a // b`            | Rounds quotient down             |
| Power          | `2 ** 100`          | Calculates exponentiation        |
| Complex number | `5 + 7j`            | Real + imaginary                 |
| Floor          | `math.floor()`      | Rounds downward                  |
| Truncation     | `math.trunc()`      | Moves toward zero                |
| Ceiling        | `math.ceil()`       | Rounds upward                    |
| Comparison     | `a == b`            | Checks equality                  |
| Binary         | `0b1010`            | Base 2                           |
| Octal          | `0o20`              | Base 8                           |
| Hexadecimal    | `0xFF`              | Base 16                          |
| Conversion     | `int("FF", 16)`     | Converts base to decimal integer |
| Left shift     | `a << 1`            | Shifts bits left                 |
| Right shift    | `a >> 1`            | Shifts bits right                |
| Decimal        | `Decimal("0.1")`    | Controlled decimal arithmetic    |
| Fraction       | `Fraction(2, 7)`    | Rational number                  |
| Random choice  | `random.choice()`   | Selects random element           |
| Shuffle        | `random.shuffle()`  | Shuffles a list                  |
| Set            | `{1, 2, 3}`         | Unique elements                  |
| Frozenset      | `frozenset([1, 2])` | Immutable set                    |
| Intersection   | `A & B`             | Common elements                  |
| Union          | `A \| B`            | Combined unique elements         |
| Difference     | `A - B`             | Elements in A but not B          |

---

## Important Corrections to Remember

1. `4.23 + 5` is perfectly valid Python. It is not inherently bad practice.
    
2. Python uses `int(4.23)`, not `(int)4.23`.
    
3. `math.floor(-3.5)` returns `-4`, not `4`.
    
4. `math.trunc(-3.5)` returns `-3`.
    
5. `print(x, y, z)` does not create a tuple. It prints multiple arguments separated by spaces.
    
6. `5 + 3/2j` is interpreted as `5 + 3/(2j)`.
    
7. `random.shuffle()` modifies the original list and returns `None`.
    
8. Set elements do not have a guaranteed insertion/display position.
    
9. `2 ** 1000` is an exact integer calculation, not an approximation.
    
10. Parentheses are useful for readability, but unnecessary parentheses are not a professional coding requirement.