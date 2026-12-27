'''
Modules -->User Defined Modules --> Create,Accessing..
Built-In Modules --> math,os,sys,time...
A Module is a Python file(.py) consists of Objects,Variables,Functions
we use import keyword...

import MyModule
print(dir(MyModule))   #use dir to get list of all available methods and attributes
print(type(MyModule.greet))
print(MyModule.greet("Mamatha"))
print(type(MyModule.names))
print(MyModule.names.items())

print(MyModule.__doc__)  #returns docstring (description of module)
print(__doc__)  #returns current file docstring

MyModule.names.update({"place":"vizag","subjects":['python','Aptitude','SQL']})
print(MyModule.names)
print(len(MyModule.names))

#Accessing methods/attributes using from keyword
from MyModule import greet
print(greet("Codegnan"))

#print(names)  #This is not possible as we didn't import it.
from MyModule import greet,names  #we can import multiple attributes
print(names)

#Aliasing module names
import MyModule as me
print(me.greet("Vishu"))
print(me.names.keys())
'''
#To access all methods/attributes we use '*'
from MyModule import *  #This is only recommened for user/simple modules
print(names)
print(greet("Mamatha"))
f = display()
print(next(f))
print(next(f))













