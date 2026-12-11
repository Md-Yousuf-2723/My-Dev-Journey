# Python Data Types, Collections, Slicing & Basic Modules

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

Let's understand them one by one.

---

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

Means:

[  
2^{100}  
]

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

- `1.5e10` means (1.5 \times 10^{10}).
    
- `2.5e100` means (2.5 \times 10^{100}).
    
- `3.2e-5` means (3.2 \times 10^{-5}).
    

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
    

Mathematically:

[  
z = a + bj  
]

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

Output:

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
    
- Index 4 is excluded.
    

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

|Slicing|Meaning|
|---|---|
|`a[:]`|Entire sequence|
|`a[1:]`|From index 1 to end|
|`a[:3]`|Beginning to index 2|
|`a[1:4]`|Index 1 to 3|
|`a[::2]`|Every second element|
|`a[::-1]`|Reverse the sequence|
|`a[-3:]`|Last three elements|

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

|Feature|Range|List|
|---|---|---|
|Ordered|Yes|Yes|
|Mutable|No|Yes|
|Indexing|Yes|Yes|
|Slicing|Yes|Yes|
|Stores elements as a normal collection|No|Yes|
|Memory efficient for large integer sequences|Yes|Depends on size|
|Can use in loops|Yes|Yes|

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

|Data Type|Mutable / Immutable|
|---|---|
|`int`|Immutable|
|`float`|Immutable|
|`complex`|Immutable|
|`bool`|Immutable|
|`str`|Immutable|
|`bytes`|Immutable|
|`bytearray`|Mutable|
|`list`|Mutable|
|`tuple`|Immutable|
|`range`|Immutable|
|`dict`|Mutable|
|`set`|Mutable|
|`frozenset`|Immutable|
|`NoneType`|Immutable|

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

**1.** `**math.sqrt()**`

Calculates the square root.

```
import math

print(math.sqrt(25))
```

Output:

```
5.0
```

**2.** `**math.pow()**`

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

**3.** `**math.ceil()**`

Rounds a number upward to the nearest integer.

```
import math

print(math.ceil(4.2))
```

Output:

```
5
```

**4.** `**math.floor()**`

Rounds a number downward to the nearest integer.

```
import math

print(math.floor(4.8))
```

Output:

```
4
```

**5.** `**math.factorial()**`

Calculates factorial.

```
import math

print(math.factorial(5))
```

Output:

```
120
```

Because:

[  
5! = 5 \times 4 \times 3 \times 2 \times 1  
]

**6.** `**math.gcd()**`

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

Possible output:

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

a = [[10, 20], [30, 40]]

b = copy.copy(a)

b[0][0] = 100

print(a)
print(b)
```

Output:

```
[[100, 20], [30, 40]]
[[100, 20], [30, 40]]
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

|Feature|Shallow Copy|Deep Copy|
|---|---|---|
|Creates a new outer object|Yes|Yes|
|Copies nested objects recursively|No|Yes|
|Shares nested objects|Yes|Normally no|
|Function|`copy.copy()`|`copy.deepcopy()`|
|Speed|Usually faster|Usually slower|
|Memory usage|Usually lower|Usually higher|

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

## 19. Key Takeaways

1. Python has several built-in data types for numbers, text, collections, and binary data.
    
2. Python integers support arbitrary precision, subject to available resources.
    
3. Python's `float` normally uses 64-bit double precision.
    
4. Python does not have a separate `char` or built-in `double` type.
    
5. Strings are immutable.
    
6. Lists are mutable and can contain different data types.
    
7. Tuples are immutable, but can contain mutable objects.
    
8. Negative indexing allows us to access elements from the end.
    
9. Slicing extracts a portion of a sequence.
    
10. `range()` generates an integer sequence without creating a normal list.
    
11. Dictionaries store information as key-value pairs.
    
12. Mutable objects can be modified after creation.
    
13. Assignment does not automatically create a copy of an object.
    
14. Shallow copy copies the outer object, while deep copy recursively copies nested objects.
    
15. Python modules provide reusable functionality without requiring us to implement everything ourselves.