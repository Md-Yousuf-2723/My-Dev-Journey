## Abstract

This note explains how to work with the **Python Interactive Shell (REPL)** in the terminal on macOS, Linux, and Windows. It covers opening, terminating, and clearing the shell, working with variables, and importing built-in modules such as `os` and `sys` to access system information. It also demonstrates how to import custom Python modules and reload them using `importlib.reload()` to reflect changes made to the source files without restarting the shell.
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