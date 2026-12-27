'''
Modules -->User Defined Modules --> Create,Accessing..
A Module is a Python file(.py) consists of Objects,Variables,Functions
we use import keyword...
'''
def greet(name):
    """User defined function"""
    return f'Hello {name}..Welcome to Codegnan'
#print(greet("Mamatha"))

names = {'Students':['Vinay','Deepak','Lokesh'],
         'age':[25,22,24]}
print(__name__)


def display():
    """Generator Function"""
    yield "python"
    yield "Aptitude"

#if __name__== "__main__":
#    print(greet("Mamatha"))
#    names['batch'] = 'PFS-VSP-007'
#    print(names)



































