> [!abstract] What will we learn?
> 
> 1. How Python variables work
>     
> 2. What objects and references are
>     
> 3. What PyObject is
>     
> 4. How Python identifies object types
>     
> 5. Mutable vs Immutable objects
>     
> 6. Reassignment vs Mutation
>     
> 7. Reference counting
>     
> 8. Garbage collection and circular references
>     
> 9. What happens to numbers and strings in memory
>     
> 10. `type()`, `id()`, `is`, `dir()` and `help()`
>     

---

# 1. How Does Variable Declaration Work in Python?
Let's start with a simple example:
```
x = 10
```
In languages like C, we explicitly declare a variable's type:
```
int x = 10;
```
Here:
- `int` represents the data type.
    
- `x` is the variable name.
    
- `10` is the value.
But Python works differently.
```
x = 10
```
Python does not require us to declare the variable type.
Why?
Because Python is a **dynamically typed language**.
When Python executes:
```
x = 10
```
Conceptually, the following happens:

1. Python identifies `10` as an integer literal.
    
2. It creates or obtains an integer object representing `10`.
    
3. It creates a name binding between `x` and that object.
The variable `x` is not the integer object itself.
**A Python variable is a name that refers to an object.**
Conceptual representation:
```
       Namespace
      ┌───────────┐
      │ x         │
      └─────┬─────┘
            |
            | Reference
            ▼
      ┌─────────────┐
      │ Integer     │
      │ Object      │
      │ Value: 10   │
      │ Type: int   │
      └─────────────┘
```

# 2. What Is an Object in Python?
Everything in Python is an object.
Examples:
```
x = 10
name = "Yousuf"
price = 99.5
numbers = [10, 20, 30]

def greet():
    print("Hello")
```
All of these are objects.

|Value|Object type|
|---|---|
|`10`|Integer|
|`"Yousuf"`|String|
|`99.5`|Float|
|`[10, 20, 30]`|List|
|`greet`|Function|

Every Python object has three important characteristics:
### 1. Identity
Identity distinguishes one object from another.
### 2. Type
The type tells Python what kind of object it is and what operations it supports.
### 3. Value
The value is the data represented by the object.
Example:

```
x = 10

print(x)
print(type(x))
print(id(x))
```
output:
```
10
<class 'int'>
4384731464
```

The identity number will depend on the execution.

# 3. What Is PyObject?
Now let's understand how Python represents objects internally.
We will focus on CPython, the standard Python implementation.
In CPython, almost every Python object has a basic object header represented by `PyObject`.
A simplified representation looks like this:

```
typedef struct _object {
    Py_ssize_t ob_refcnt;
    PyTypeObject *ob_type;
} PyObject;
```

Let's understand both fields.
### A. ob_refcnt
This represents the object's reference count.
It keeps track of strong references that hold the object alive.
### B. ob_type
This points to the object's type information.
For example:
```
x = 10
```
The object has type `int`.
```
name = "Python"
```
The object has type `str`.
### Conceptual representation
```
          PyObject
      ┌──────────────────┐
      │ ob_refcnt        │
      │ Reference Count  │
      ├──────────────────┤
      │ ob_type          │
      │ Pointer to Type  │
      └──────────────────┘
```
This is a simplified object header. Different Python objects have additional fields and may use specialized layouts.
For example, an integer object contains additional information to represent its integer value.
**Remember:**
- `ob_refcnt` → Reference count.
    
- `ob_type` → Type information.
# 4. What Is a Reference?
A reference is a way of accessing an object.
Consider:
```
x = 10
y = x
```
Both `x` and `y` refer to the same integer object.
```
       x ─────────┐
                  |
                  ▼
             ┌─────────┐
             │   10    │
             │  int    │
             │ Object  │
             └─────────┘
                  ▲
                  |
       y ─────────┘
```
Let's prove it:
```
x = 10
y = x

print(id(x))
print(id(y))

print(x is y)
```
output:
```
4326716136
4326716136
True
```
`is` checks whether two names refer to the same object.
**Important:** CPython commonly reuses small integer objects. Therefore, this example does not necessarily create a new integer object.
# 5. Understanding x = 10, y = x, x = 15
This is one of the most important examples.
```
x = 10
y = x
x = 15
```
Let's understand it step by step.
### Step 1: x = 10
Python creates or obtains an integer object representing `10`.
```
x ───────► [ Integer Object: 10 ]
```
### Step 2: y = x
The name `y` now refers to the same object.
```
x ───────┐
         |
         ▼
       [ Integer Object: 10 ]
         ▲
         |
y ───────┘
```
### Step 3: x = 15
Python obtains an integer object representing `15` and rebinds `x` to it.
```
x ─────────────► [ Integer Object: 15 ]


y ─────────────► [ Integer Object: 10 ]
```
Now:
```
print(x)
print(y)
```
Output:
```
15
10
```
Why?
Because `x = 15` changes the object that the name `x` references.
It does not modify the original integer object.
This process is called **rebinding**.
> [!important] Rebinding  
> Rebinding means changing which object a variable name refers to.

# 6. What Is Mutable and Immutable?
Python objects are classified according to whether their value can be changed after creation.
There are two categories:
1. Mutable objects.
    
2. Immutable objects.

## 6.1 Immutable Objects
An immutable object cannot have its value changed after creation.
Common immutable types:

|Type|Example|
|---|---|
|int|`10`|
|float|`10.5`|
|bool|`True`|
|str|`"Python"`|
|tuple|`(10, 20)`|
|frozenset|`frozenset({1, 2})`|
|bytes|`b"Hello"`|

### Example: Integer
```
x = 10

print(id(x))

x = 20

print(id(x))
```
output
```
4314231112
4314231432
```
The identities is different in this example.
Why?
Because an integer object cannot be modified from `10` into `20`.
Instead, Python rebinds `x` to an object representing `20`
### Example: String
```
name = "Python"

name = name + " Programming"

print(name)
```
Output:
```
Python Programming
```

Did Python modify the original string?
No.
A new string object was created, and `name` was rebound to it.

## 6.2 Mutable Objects
Mutable objects can be modified after creation.
Common mutable types:

|Type|Example|
|---|---|
|list|`[10, 20, 30]`|
|dict|`{"name": "Yousuf"}`|
|set|`{10, 20, 30}`|
|bytearray|`bytearray(b"Hello")`|

### Example: List
```
numbers = [10, 20, 30]

print(id(numbers))

numbers.append(40)

print(numbers)
print(id(numbers))
```
Output:
```
[10, 20, 30, 40]
```
The identity remains the same.
Why?
Because Python modified the existing list object.

```
Before:

numbers ─────► [10, 20, 30]


After:

numbers ─────► [10, 20, 30, 40]
```
The same list object was modified.
# 7. Practical Example: Mutable vs Immutable

## 7.1 First Example: Two References to the Same List

```
l1 = [1, 2, 3]

l2 = l1

print(l1)
print(l2)

l1[0] = 44

print(l1)
print(l2)
```

Output:

```
[1, 2, 3]
[1, 2, 3]

[44, 2, 3]
[44, 2, 3]
```

Why did both lists change?
Because `l1` and `l2` refer to the same list object.
Before modification:
```
l1 ───────┐
          |
          ▼
        [1, 2, 3]
          ▲
          |
l2 ───────┘
```
After:
```
l1 ───────┐
          |
          ▼
        [44, 2, 3]
          ▲
          |
l2 ───────┘
```
We modified the existing list object.
We did not create a new list.
## 7.2 Second Example: Two Different Lists
Now look at the second example from your picture.

```
p1 = [1, 2, 3]

p2 = p1

p2 = [1, 2, 3]

p1[0] = 55

print(p1)
print(p2)
```
Output:
```
[55, 2, 3]
[1, 2, 3]
```
Why?
Let's execute it step by step.
### Step 1
```
p1 = [1, 2, 3]
```
Create List A.
```
p1 ─────► List A [1, 2, 3]
```
### Step 2
```
p2 = p1
```
Both names refer to List A.
```
p1 ─────┐
        |
        ▼
      [1, 2, 3]
        ▲
        |
p2 ─────┘
```
### Step 3
```
p2 = [1, 2, 3]
```
This is the important part.
Python creates another list object, List B.
Then `p2` is rebound to List B.

```
p1 ─────────► List A [1, 2, 3]


p2 ─────────► List B [1, 2, 3]
```
Now they are two different list objects.
### Step 4
```
p1[0] = 55
```
Only List A changes.
```
p1 ─────────► List A [55, 2, 3]


p2 ─────────► List B [1, 2, 3]
```
Therefore:
```
print(p1)
# [55, 2, 3]

print(p2)
# [1, 2, 3]
```

> [!important] Remember  
> `p2 = p1` creates another reference to the same object.
> 
> `p2 = [1, 2, 3]` creates a new list and rebinds `p2`.

# 8. How Does Python Know Whether Something Is an Integer or String?
Python is dynamically typed.
This means variable names do not have permanently fixed types. Objects have types.
Consider:

```
x = 10

print(type(x))

x = "Hello"

print(type(x))

x = [10, 20, 30]

print(type(x))
```
Output:
```
<class 'int'>
<class 'str'>
<class 'list'>
```
How does Python know?
The Python parser and compiler recognize the syntax of literals.

|Syntax|Object type|
|---|---|
|`10`|int|
|`10.5`|float|
|`"Hello"`|str|
|`'Hello'`|str|
|`True`|bool|
|`[1, 2]`|list|
|`(1, 2)`|tuple|
|`{"a": 1}`|dict|

When Python creates an object, its type information is associated with it.
In CPython, this information is accessed through the object's type information, such as `ob_type`.
### Check the type
```
x = 10

print(type(x))
print(type(x) == int)
print(isinstance(x, int))
```
Output:
```
<class 'int'>
True
True
```
`isinstance()` is generally preferable for checking whether an object belongs to a type or its subclasses.
# 9. What Is Reference Counting?
Now let's understand memory management.
CPython primarily uses reference counting to manage the lifetime of objects.
A reference count represents the number of strong references keeping an object alive.
Consider:
```
x = [10, 20, 30]
```
The list has a reference from `x`.
Now:
```
y = x
```
Both names refer to the same list.
```
x ─────┐
       |
       ▼
     [10, 20, 30]
       ▲
       |
y ─────┘
```
The number of strong references increases.
Now:
```
del x
```
The name `x` is removed.
But the list still exists because `y` refers to it.
```
y ─────► [10, 20, 30]
```
Now:
```
del y
```
If there are no other strong references, the object's reference count reaches zero.
CPython can deallocate the object.
## Check Reference Count
Python provides the `sys` module.

```
import sys

numbers = [10, 20, 30]

print(sys.getrefcount(numbers))
```
output:
```
2
```
Why 2?
1. One reference comes from `numbers`.
    
2. Another temporary reference is created when the object is passed to `getrefcount()`.
The exact number can vary depending on the execution and Python implementation.
### Another example
```
import sys

x = []

print(sys.getrefcount(x))

y = x

print(sys.getrefcount(x))

del y

print(sys.getrefcount(x))
```
The reference count generally increases when `y` refers to the list and decreases when `y` is deleted.
> [!note]  
> Reference counts are an implementation detail of CPython. Other Python implementations may use different memory-management mechanisms.

# 10. What Is Garbage Collection (GC)?
Now we reach the most confusing part.
You might think:
"If reference counting can delete objects when their reference count reaches zero, why do we need garbage collection?"
The answer is:
**Circular references.**
## 10.1 What Is a Circular Reference?
Let's understand this from the beginning.
Consider:
```
a = []
b = []
```
We create two separate lists.
```
a ─────► List A: []

b ─────► List B: []
```
Now execute:
```
a.append(b)
```
List A now contains a reference to List B.
```
a ─────► List A: [List B]

b ─────► List B: []
```
Now execute:
```
b.append(a)
```
List B now contains a reference to List A.
```
a ─────► List A: [List B]
                   |
                   ▼
                List B: [List A]
```
Now:
- List A references List B.
    
- List B references List A.
This is called a **circular reference**.
### Why is this a problem?
Now execute:
```
del a
del b
```
We remove the external variable names.
But the two list objects still reference each other.
Conceptually:

```
       List A
          |
          ▼
       List B
          |
          └────────► List A
```

There are no references from the normal program variables, but the objects still hold references to each other.
Their reference counts are not zero.
Therefore, reference counting alone cannot reclaim them.
## 10.2 How Does Garbage Collection Solve This?
CPython has two main memory-management mechanisms:
1. Reference counting.
    
2. Cyclic garbage collection.
Reference counting normally handles objects whose reference count reaches zero.
The cyclic garbage collector handles certain groups of objects that reference each other but are no longer reachable from the program.
It can detect that the objects are unreachable and reclaim the cycle.
### Important distinction

|Mechanism|Purpose|
|---|---|
|Reference counting|Reclaims objects when their strong reference count reaches zero|
|Cyclic garbage collection|Detects and reclaims unreachable reference cycles|
|Memory allocator|Manages allocation and reuse of memory|

## 10.3 Practical Garbage Collection Example
Let's use Python's `gc` module.
```
import gc

print(gc.isenabled())

gc.collect()
```
output:
```
True
```
Explanation:

- `gc.isenabled()` checks whether automatic cyclic garbage collection is enabled.
    
- `gc.collect()` requests a garbage collection cycle.
### Demonstrating a circular reference
```
import gc
import weakref

class Node:
    pass

a = Node()
b = Node()

# Create circular references
a.other = b
b.other = a

# Keep a weak reference to check object lifetime
reference = weakref.ref(a)

print(reference() is not None)

del a
del b

print(reference() is not None)

gc.collect()

print(reference() is None)
```
Output:
```
True
True
True
```
Explanation:
1. We create two objects.
    
2. Each object references the other.
    
3. We delete the external names.
    
4. The objects remain alive because they reference each other.
    
5. `gc.collect()` detects and collects the unreachable cycle.
    
6. The weak reference now returns `None`.
This is a practical demonstration of cyclic garbage collection.

> [!important] Remember  
> `gc.collect()` does not mean Python must delete every unused object. It requests a collection cycle. Reference counting and other implementation details also determine object lifetimes.

# 11. What Happens to Numbers and Strings?
This section explains the second lecture picture.
Consider:
```
x = 23

print(x)

x = 32

print(x)
```
Output:
```
23
32
```
Let's understand what happens internally.
### Step 1
```
x = 23
```
Python creates or obtains an integer object representing `23`.
```
x ─────► [ Integer Object: 23 ]
```
### Step 2
```
x = 32
```
Python rebinds `x` to an integer object representing `32`.
```
x ─────► [ Integer Object: 32 ]


         [ Integer Object: 23 ]
         No longer referenced by x
```
### Does Python immediately delete 23?
The answer depends on the object's other references and CPython's implementation.
There are several possibilities:
**Case 1: No other references exist.**
If the reference count reaches zero, CPython can deallocate the object immediately.
**Case 2: Other references exist.**
The object remains alive.
Example:

```
x = 23
y = x

x = 32

print(x)
print(y)
```
Output:
```
32
23
```
Here, the integer object representing `23` remains alive because `y` still references it.
**Case 3: Memory is retained for reuse.**
Even when an object is deallocated, the memory allocator may keep its memory available for future Python allocations instead of immediately returning it to the operating system.
**Case 4: Object reuse or caching.**
CPython reuses certain integer and string objects in some situations.
For example, CPython commonly caches small integers.
### Important: Garbage Collector vs Memory Allocator
These are different things.

|Component|Responsibility|
|---|---|
|Reference counting|Tracks strong references|
|Cyclic GC|Finds unreachable reference cycles|
|Memory allocator|Manages memory allocation and reuse|

**Very important:** Ordinary integers and strings are not normally waiting for cyclic garbage collection. Their lifetime is generally managed by reference counting. Memory remaining allocated by Python does not necessarily mean the original object is still alive.
# 12. What Is Object Count?
Reference count and object count are different concepts.
### Reference Count
The number of strong references to one particular object.
Example:
```
x = []
y = x
z = x
```
Three variable names refer to the same list.
### Object Count
The total number of objects currently existing in a Python process.
There is no universal built-in function that gives an exact count of every object in memory.
However:

```
import gc

objects = gc.get_objects()

print(len(objects))
```
This returns the number of objects tracked by the cyclic garbage collector.
It does not return every object in memory.
### Summary

|Concept|Meaning|
|---|---|
|Object|An entity in Python|
|Reference|A way to access an object|
|Reference count|Number of strong references to an object|
|Object count|Informal total number of objects|
|`gc.get_objects()`|Returns GC-tracked objects|

# 13. Understanding type(), id(), and isinstance()
These are important Python built-in functions.
## 13.1 type()
Returns an object's type.

```
x = 10

print(type(x))
```
Output:
```
<class 'int'>
```
## 13.2 id()
Returns an object's identity.
```
x = 10

print(id(x))
```
Example output:
```
1407...
```
The actual number depends on the execution.
Yes, **in CPython,** `id()` **usually represents the object's memory address**, but there is an important distinction.
## **1. What is** `id()`**?**
Python's built-in `id()` function returns an object's **identity**.

```
x = 10

print(id(x))
```

Possible output:

```
4301234568
```

This number uniquely identifies the object during its lifetime.

## **2. Is it a memory address?**

It depends on the Python implementation.

|Python implementation|Meaning of `id()`|
|---|---|
|CPython|Usually the object's memory address|
|PyPy|An identity value; not necessarily a memory address|
|Jython|An implementation-specific identity value|
|IronPython|An implementation-specific identity value|

Since you're learning CPython internals, remember:

**In CPython,** `id()` **is generally the memory address of the object, represented as an integer.**

## **3. Practical example**

```
x = [10, 20, 30]

print(id(x))

y = x

print(id(y))

print(x is y)
```

Possible output:

```
4301234568
4301234568
True
```

Why are the IDs identical?

Because `x` and `y` reference the same list object.

Both names point to one object, so their `id()` values are equal.

## **4. What happens when we create another object?**

```
x = [10, 20, 30]
y = x

z = [10, 20, 30]

print(id(x))
print(id(y))
print(id(z))

print(x is y)
print(x is z)
```

Output conceptually:

```
Same ID
Same ID
Different ID

True
False
```

Although `x` and `z` contain identical values, they are two different list objects.

## **5. Important:** `id()` **vs** `is` **vs** `==`

|Expression|Meaning|
|---|---|
|`id(x)`|Returns object's identity|
|`x is y`|Checks whether both refer to the same object|
|`x == y`|Checks whether their values are equal|

Example:

```
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)  # True
print(a is b)  # False
print(id(a) == id(b))  # False
```

**Remember this for your Python internals notes:**

- `id()` → Object identity.
    
- CPython → Usually the object's memory address.
    
- `is` → Identity comparison.
    
- `==` → Value equality.
    

One more important point: an object's ID is guaranteed to be unique only during its lifetime. After the object is destroyed, Python may reuse that ID for another object.
## 13.3 isinstance()
Checks whether an object belongs to a particular type or its subclasses.

```
x = 10

print(isinstance(x, int))
print(isinstance(x, str))
```

Output:

```
True
False
```

### Comparison

|Function|Purpose|
|---|---|
|`type(x)`|Gets the object's exact type|
|`id(x)`|Gets the object's identity|
|`isinstance(x, int)`|Checks whether it is an instance of int or a subclass|

# 14. What Is dir()?

Python provides a built-in function called `dir()`.

It helps us discover the attributes and methods available on an object.

### Example 1: String

```
name = "Python"

print(dir(name))
```

Possible output (abridged):

```
[
 '__add__',
 '__class__',
 '__contains__',
 '__eq__',
 '__getitem__',
 '__len__',
 'capitalize',
 'casefold',
 'count',
 'endswith',
 'find',
 'format',
 'index',
 'isalnum',
 'isalpha',
 'isdigit',
 'islower',
 'isupper',
 'join',
 'lower',
 'replace',
 'split',
 'startswith',
 'strip',
 'upper'
]
```

The actual output contains more attributes and is usually displayed as a list.

What does this mean?

The string object provides many methods.

For example:

```
name = "python programming"

print(name.upper())
print(name.lower())
print(name.capitalize())
print(name.title())
print(name.replace("python", "Java"))
```

Output:

```
PYTHON PROGRAMMING
python programming
Python programming
Python Programming
Java programming
```

### Example 2: List

```
numbers = [10, 20, 30]

print(dir(numbers))
```

Output (abridged):

```
[
 '__add__',
 '__class__',
 '__contains__',
 '__getitem__',
 '__len__',
 'append',
 'clear',
 'copy',
 'count',
 'extend',
 'index',
 'insert',
 'pop',
 'remove',
 'reverse',
 'sort'
]
```

Notice the difference.

Strings have methods such as `upper()`.

Lists have methods such as `append()` and `remove()`.

Why?

Because they are different object types with different supported operations.

### Example 3: Integer

```
x = 10

print(dir(x))
```

Output (abridged):

```
[
 '__abs__',
 '__add__',
 '__and__',
 '__bool__',
 '__class__',
 '__eq__',
 '__float__',
 '__int__',
 '__mul__',
 '__repr__',
 'bit_length',
 'conjugate',
 'denominator',
 'imag',
 'numerator',
 'real'
]
```

An integer has methods such as `bit_length()`.

Example:

```
x = 10

print(x.bit_length())
```

Output:

```
4
```

Why 4?

Because the binary representation of 10 is:

```
1010
```

It requires four bits.

> [!important] Remember  
> `dir()` is useful for discovering available attributes and methods. It does not necessarily show every possible internal attribute.

# 15. What Is help()?

Python also provides the built-in `help()` function.

It displays documentation about objects, functions, modules, and classes.

Let's understand it with examples.

## 15.1 help(str)

```
help(str)
```

Output (abridged):

```
Help on class str in module builtins:

class str(object)
 |  str(object='') -> str
 |
 |  Return a string representation of the object.
 |
 |  Methods defined here:
 |
 |  capitalize(self, /)
 |      Return a capitalized version of the string.
 |
 |  lower(self, /)
 |      Return a copy of the string converted to lowercase.
 |
 |  upper(self, /)
 |      Return a copy of the string converted to uppercase.
```

Explanation:

- `str` is the string class.
    
- `upper()` converts a string to uppercase.
    
- `lower()` converts a string to lowercase.
    
- `capitalize()` capitalizes the first character.
    

The full output is longer.

## 15.2 help(list)

```
help(list)
```

Output (abridged):

```
Help on class list in module builtins:

class list(object)
 |
 |  append(self, object, /)
 |      Append object to the end of the list.
 |
 |  clear(self, /)
 |      Remove all items from list.
 |
 |  extend(self, iterable, /)
 |      Extend list by appending elements from the iterable.
 |
 |  pop(self, index=-1, /)
 |      Remove and return item at index.
```

Explanation:

This tells us how list methods work.

## 15.3 help(str.upper)

```
help(str.upper)
```

Output:

```
Help on method_descriptor:

upper(self, /)
    Return a copy of the string converted to uppercase.
```

This provides documentation for one particular method.

## 15.4 help() with a module

```
import math

help(math)
```

This displays documentation about the `math` module and its available functions.

### Difference Between dir() and help()

|Function|Purpose|
|---|---|
|`dir()`|Discovers available attributes and methods|
|`help()`|Explains what an object, function, class, or module does|

**My recommended workflow:**

```
name = "Python"

# First discover available methods
print(dir(name))

# Then understand a particular method
help(str.upper)

# Finally, test the method
print(name.upper())
```

# 16. Complete Practical Example

Let's combine the concepts we have learned.

```
import sys
import gc

# Integer object
x = 10
y = x

print("Integer:")
print(x, y)
print(id(x), id(y))
print(x is y)

# Reassignment
x = 15

print("\nAfter reassignment:")
print(x, y)

# Mutable list
a = [10, 20, 30]
b = a

print("\nBefore mutation:")
print(a, b)
print(a is b)

# Mutation
a.append(40)

print("\nAfter mutation:")
print(a, b)

# Reassignment of a list
a = [50, 60, 70]

print("\nAfter list reassignment:")
print(a, b)

# Reference count
print("\nReference count:")
print(sys.getrefcount(b))

# Type and identity
print("\nType:")
print(type(b))

print("\nIdentity:")
print(id(b))

# Discover attributes
print("\nAvailable methods:")
print(dir(b))

# Garbage collection
print("\nGC enabled:")
print(gc.isenabled())

print("\nObjects tracked by GC:")
print(len(gc.get_objects()))
```

# 17. Final Summary: How Everything Connects

When Python executes:

```
x = 10
```

The following concepts are involved:

1. **Object creation:** Python creates or obtains an integer object.
    
2. **Type:** The object has type `int`.
    
3. **Value:** Its value is `10`.
    
4. **Identity:** The object has an identity during its lifetime.
    
5. **Reference:** The name `x` refers to the object.
    
6. **Reference count:** The reference contributes to the object's strong reference count.
    
7. **Memory management:** CPython manages the object's lifetime through reference counting and cyclic garbage collection.
    

When Python executes:

```
y = x
```

The name `y` refers to the same object.

When Python executes:

```
x = 15
```

The name `x` is rebound to an object representing `15`.

The original integer object is not modified.

When Python executes:

```
numbers = [10, 20, 30]

numbers.append(40)
```

The existing mutable list object is modified.

## Important Concepts at a Glance

|Concept|Meaning|
|---|---|
|Variable|A name referring to an object|
|Object|A Python entity with identity, type and value|
|Reference|A way to access an object|
|PyObject|Basic CPython object-header structure|
|`ob_refcnt`|Reference count field|
|`ob_type`|Type information pointer|
|Mutable|Object can be modified|
|Immutable|Object value cannot be modified|
|Reassignment|Changing a name's binding|
|Mutation|Changing an existing mutable object|
|Reference counting|Tracks strong references|
|Circular reference|Objects reference one another in a cycle|
|Garbage collection|Reclaims unreachable reference cycles|
|`type()`|Gets an object's type|
|`id()`|Gets an object's identity|
|`is`|Checks object identity|
|`dir()`|Discovers attributes and methods|
|`help()`|Displays documentation|

## 18. Official Documentation

For deeper understanding:

1. [Python Data Model](https://docs.python.org/3/reference/datamodel.html)
    
2. [Python Built-in Functions](https://docs.python.org/3/library/functions.html)
    
3. [Python sys Module](https://docs.python.org/3/library/sys.html)
    
4. [Python gc Module](https://docs.python.org/3/library/gc.html)
    
5. [CPython Object Structures](https://docs.python.org/3/c-api/structures.html)
    
6. [CPython Garbage Collection](https://docs.python.org/3/c-api/gcsupport.html)
    

---

> [!success] Recommended Learning Order
> 
> 1. Variables and Names
>     
> 2. Objects and References
>     
> 3. PyObject
>     
> 4. Object Identity and Type
>     
> 5. Mutable vs Immutable
>     
> 6. Reassignment vs Mutation
>     
> 7. Reference Counting
>     
> 8. Circular References
>     
> 9. Garbage Collection
>     
> 10. Memory Allocation and Object Reuse
>     
> 11. `type()`, `id()`, `dir()` and `help()`
>