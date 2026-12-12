Python is heavily number focused and can handle a a large type of numbers
In scientific community, 
Python is popular for it mathematical capability and number handling. 
Specially - _numpy_ module of python open the door of huge number handling and mathematical functionalities. 
In python - int, fload, decimal, fraction, complex numbers and booleans are also included in python 
Operators - +, -, /, %, x
Power raise - **
single divide - / 
double divide - //
In real world : x + y * z is not work in production. Can be rejected in code reviewTheir is a precedence table but in real for understandibility (x + y) * z or if I x + (y * z) then
In real world - always uses () for which one comes first
In python 
40 + 2.23 --> python can handle. 
Giives = 42.23 
But in actual codebase this type of work is not done. if two data types is different then type cast or explicilty declaration in more prefarabe
Like : (float)40 + 2.23 = 42.23 or 40 + (int) = 42 if I want int
In python 
'chai' + 'code' --> In python the operator overloading automatically happens
=> Note in what is operator overloading 
x = 2
y = 3
z = 4
print(x,y,z) the output comes in Tuples - always. 
also print(x + 1, y - 1, z / 2) --> Tuples
Python can handle huge numbers like : 2^100, 2^1000 or 2^10000 can handle
Why and how and what is limit in python -- in details note
repr -- in python 
str -- in python
print() -- in python 
what's the diff between repr, str, print()
Comparisson in python -- <, >, <=, >=, == , != ,=, is -- details note with example
Boolean is treared as number in python how and why ?
also logical operators --> and, or, NOT 
also x < y < z is not good for codebase rather than x < y and y < z is good code for codebase
also 1 == 2 < 3 is False why and how ? 1 == 2 < 3 --> 1 == 2 and 2 < 3 --> False and True --> False
Module - import math 
math.floor, math.ceil 
floor concept and ceil concept 
floor(3.5) = 3, floor(3.5) = 4
same example for ceil and how works
then math.tranc() --> math.tranc(-2.8) and tranc(2.8)
Conceptually python as infinite number precision but it has limit 
Precion handleing -- python 
Complex num in python and it's sum, sub, multi, div
also 2 - 1j but 2 - j5 --> error
Then Octal, hexa, binary handling in python
and also convertion in python oct(), hex(), bin(), int('55',2) or int('45',8) or int('34',16)
Bitwise operation --> In details left shift, right shift and what is this and what's it use 
sqrt() and pow() use
>>> 0.1 + 0.1 + 0.1 - 0.3
5.551115123125783e-17
How and why and how to solve by from decimal import Decimal
some import and use of _Decimal_. What is decimalcontextmaneger() and how to use

Then - from fractions import Fractions
Set in python 
setone = {1,2,3,4}
what is keys in set and diff of list and tuples
also union(|) of sets, intersection of set(&), power of set and sub sets of set
null set and what is set() 
also + and - in set
type of set type({}) gives - dict, why ?
also in bool type : True is 1 --> false why ?


