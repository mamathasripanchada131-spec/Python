#static methods...
'''
class Students:
    """Student Details of PFS-VSP-OO7 batch"""
    batch="PFS-VSP-007"
    def student_details(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display_details(self):
        print(f'Stuudent name is  {self.name}')
        print(f'Student is from {self.place} and age is {self.age}')
#Create the object
        
st1=Students()
print(f'Student belong to {st1.batch}')
st1.student_details("Sanju",25,"Vizag")
print(st1.age,st1.place,st1.name)
st1.display_details()

st2=Students()
st2.student_details("Saketh",22,"HYD")
st2.display_details()
print(st1.__dict__)
print(st2.__dict__)

st3=Students()
st3.student_details("Deepak",22,"Vizag")
st3.display_details()
print(st3.__dict__)
'''
#A constructor - is used to automatically initialize and object's
#attributes and set up its initial state the moment it is created from the class
#--> we are gonna use by __init__()
#to have running automatic setup tasks,reducting repetitive code...
'''    
class Students:
    """Student Details of PFS-VSP-OO7 batch"""
    batch="PFS-VSP-007"
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display_details(self):
        print(f'Stuudent name is  {self.name}')
        print(f'Student is from {self.place} and age is {self.age}')

#Create the object
st1=Students("Bala Krishna",24,"Vizag")
print(st1.name,st1.age,st1.place)
st1.display_details()
print(st1.__dict__)

st2=Students("Deepak",23,"Vizag")
st2.display_details()

'''

#Tyeps of methods--> Instanc Methods
#instance method work with instace attributes(self)
#inside a class that operatres on a specific onject (Instance of a class
#All methods beow constructor -->instance methods
#While (__init__())-->set up an object creation,Instance method define what that object can do afterwards.
'''
class Bank_Account:
    """Understand the usage of Instance"""
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance

    #Instance Methods
    def deposti(self,amount):
        if amount<=0:
            raise ValueError("Deposit cannot be nagative")
        self.balance+=amount
    def withdraw(self,amount):
        if amount>self.balance:
            raise ValueError("insuffient Funds")
        elif amount<0:
            raise ValueError("Amount shound be +ve value")
        self.balance-=amount
    def summary(self):
        return f"{self.owner}:{self.balance}"
user1=Bank_Account("Deepak",20000)
print(user1.summary())
print(user1.withdraw(-2000))
print(user1.summary())
'''
#ClassMethods--> we need to use @classmethod, work with class attributes using cls is the keyword
#It is bounded to the class ratherthen instance,
#we use cls as its first parameters...
'''
class Product:
    discount=10 # it is class attribute
    @classmethod
    def set_discount(cls,new_discount):
        cls.discount=new_discount  #modifiying the class attribute
print(Product.discount)
Product.set_discount(15)
print(f'new discount = {Product.discount}')
'''

#Staticmethods-->It is a fuction placed inside a class
#for organization that recives neither self not cls automatically
#Plain module level function , It is mainly used for format and rule check-->@staticmethod
'''
class Product:
    @staticmethod
    def is_expensive(price):
        return price>30000
print(Product.is_expensive(20000))
print(Product.is_expensive(50000))
'''

#CaseStudy-->Ecommerce Product class with attribute and methods

class Products:
    discount=5 #class attribute (default discount for all products)
    def __init__(self,name,price,qyt):
        self.name=name
        self.price=price
        self.qty=qyt
    def apply_discount(self):
        """Instance method"""
        self.price -=self.price*(self.discount/100)
    @classmethod
    def update_discount(cls,nem_discount):
        """class methode : Update discount for all products"""
        cls.discount=nem_discount
    @staticmethod
    def is_available(qty):
        """static Method : Checks if product is available"""
        return qty>0
    

#Creating Product instances
p1=Products('Laptop',50000,5)
p2=Products('Iphone',75000,9)
print(p1.__dict__)
#apply discount here
p1.apply_discount()
print(p1.__dict__)
#update discount
Products.update_discount(10)
p1.apply_discount()
print(p1.price)

#Chect product qty
print(Products.is_available(p1.qty))
























































