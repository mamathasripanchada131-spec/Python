'''
oop -->object oriented programing it is a paradigm that orgainzes
software design around objects rather than functions and logic..
an object is an entity which consists of
--->Attributes(Data) -->properties or characterists of the object
--->Methods (behaviour) :function or actions that oject can perform
OOP focuses on creating resuable,scalable,modular,maintainable
code..
A class is a blue print of object
Features of oop --> 1.Encapsulation,2.Inheritance,3.polymorphism and 4. abstraction
Abstration..

Syntax:
class Class_Name:
    """ Doc String"""
    attributes(variables)
    ..........
    ...........
    def fname(self): # behaviour it represents the correct object
        ..........
        ...........
        ..........
obj = Class_Name()
#Wooden chair -->chair  as object ,class (blue print which includes complete dimensions)
#carpenter -->user,materials ,wood -->memory
#ecommernce platform -->Mobiles,laptops-->prices,features,reviews,
#we defined methods -->features(),price(),reviews()

#E-commernce product class
class Product:
    """Product class with attributes and methods"""
    name = "Laptop"
    price = 50123.45
    quantity = 10
    #Methods(Functions)]
    def display(self):
        print(f'Product name is {self.name},price is {self.price} and \ Quantity is {self.quantity}')
#An object is an instance of an class
product1 = Product()
print(product1)
print(product1.name,product1.price,product1.quantity)
product1.display()
#Modifying the attributes
product2 = Product()
product2.display() #result is same as we have taken class variables
#modify attributes -->in the below order we can create any...
product2.name = "Iphone"
product2.price=55000
product2.quantity = 2
product2.display()
'''
class Product:
    """Usage of class with attributes"""
    platform = "meesho" #class attribute
    def store_products(self,name,price):
        self.name =name
        self.price = price
    def display_products(self):
        print(f'Product Name is {self.name}')
        print(f'Product price is {self.price}')

Mobiles = Product()
print(dir(Mobiles))
print(Mobiles.platform)
Mobiles.store_products("Iphone",55000)
Mobiles.display_products()
Mobile2 = Product()
Mobile2.store_products("one plus",35000)
Mobile2.display_products()
print(Mobiles.__dict__)
print(Mobiles.__dict__)
#taken dynamic data from user
for i in range(5):
    name = input("enter the product name")
    price = float(input("enter the price"))
    Mobiles = Product()
    Mobiles.store_products(name,price)
    Mobiles.display__products()
    print(Mobiles.__dict__)
                

