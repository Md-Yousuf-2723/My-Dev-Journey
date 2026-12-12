> [!abstract] What will we learn?
>1. How to open the Python Interactive Shell (REPL) on macOS, Linux, and Windows
>2. How to execute Python commands directly in the shell
>3. How to declare and access variables in the shell
>4. How to terminate and suspend the Python shell
>5. How to clear the shell
>6. How to import built-in modules
>7. How to use the `os` module to access system information
>8. How to use the `sys` module to identify the current platform
>9. How to import custom Python modules
>10. How Python handles changes made to imported modules
>11. How to reload modules using `importlib.reload()`

To open python shell 
macOS or Linax 
```
python3
```
Windows : 
```
python
```
## Terminate and suspend the shell
To terminate the shell : _ctrl + d_
Suspend shell : _ctrl + z_
## Opening the python shell
![[Pasted image 20261019152939.png]]
In python shell the code can't be saved. When command is given it immediately runs in next line.
![[Pasted image 20261019153225.png]]
## Variables python shell
Variables can be declared and when it is called it will be printed 
![[Pasted image 20261019153333.png]]The variable _Tea_ is defined. So the warning shows
## Cleaning the shell : 
![[Pasted image 20261019154440.png]]_clear_ command
# Loop in shell
![[Pasted image 20261212120308.png]]
after _for c in "chai"_ their must be ==:== present 
so this error happend
![[Pasted image 20261212120425.png]]After  _for c in "chai":_ the next line must have 4 spaces. Without this, it will cause **indentation** error. 
![[Pasted image 20261212120644.png]]
Syntax of for-loop in python : 
```python
for <variable> in <value>
	#code 
```
# Importing modules in shell
In python many ==modules== can be imported
## Using _os_ module 
_os_ is a built in module in python some of it's functionalities : 
![[Pasted image 20261019154956.png]]
cwd - current working directory
by using _getcwd()_ we can know the current directory we are in
## Using _sys_ module
_sys_ is a built in module in python some of it's functionalities : 
![[Pasted image 20261019160230.png]]_platform_ is variable written in sys module. By using this we can know the current platfrom that we are working
# Importing a module written by myself in shell
### hello_python.py : 
![[Pasted image 20261211164605.png]]
### chai.py
![[Pasted image 20261211163202.png]]Importing in shell : 
![[Pasted image 20261211164702.png]]
Now in _hello_python.py_ we are adding three variables and want them to show
![[Pasted image 20261211164821.png]]
![[Pasted image 20261019161623.png]]But when we called _chai_one_ variable from _hello_python.py_ it is not showing and error is showing 
Cause we need to reload the module. 
Currently it is using the previous bytecode from the cache memory. Reloading it will generate the new bytecode of the module 
#### Their is two ways to reload : 
- Again import the module
- Use _from importlib import reload_
## Using _importlib_ 
_importlib_ is a built in module of python and _reload_ is written inside _importlib_ to reload a module
![[Pasted image 20261019162036.png]]
![[Pasted image 20261019162055.png]]
![[Pasted image 20261019162254.png]]Now this is working 