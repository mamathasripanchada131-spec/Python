#Inheritance--->

'''
It is one of the key features of OOP. It allows the properties of occupation from one class to another.
base class (Parent class) and Derived class(Child Class).

Inheritance Promotes--> Code Reusability, Maintainbility, Batter Organization...

Syntax:-
class BaseClass:
    ................
    statements(s)...

class DerivedClass((BaseClass):
    ................
    statement(s)..


#Scenario of user name updating in the portal...

class Users:            #Base class
    """User details"""
    def __init__(self,fname,lname):
        self.fname=fname
        self.lname=lname
    def FullName(self):
        return self.fname+self.lname

#user1=Users("ratnala","deepak")
#print(user1.FullName())

#Updateing using Base class

class UpdateUsers(Users):       #Child class
    def Update_name(self):
        return self.fname.title().strip()+" "+self.lname.title().strip()

user2=UpdateUsers("ratnala","deepak")
#print(user2.FullName())
print(user2.Update_name())
'''

#Single Inheritance--> It occurs when one child inherits
'''
class RBI:
    """Parent Class with Major Cash Holding"""
    available_cash = 10000000 # Class attribute
    @classmethod
    def rbi_cash(cls):
        print(f"RBI has {cls.available_cash}")
class SBI(RBI):
    pass
class HDFC(RBI):
    hdfc_cash = 5000000
    @classmethod
    def hd_cash(cls):
        print(f"HDFC Cash is {cls.hdfc_cash}")
        print(f"Total Cash is {cls.hdfc_cash + cls.available_cash}")
#sbi_accnt = SBI()
#print(dir(sbi_accnt))
#print(sbi_accnt.available_cash)
#sbi_accnt.rbi_cash()
        
hdfc = HDFC()
hdfc.hd_cash()
hdfc.rbi_cash()


class RBI:
    """Parent Class with Major Cash Holding"""
    cash = 10000000 # Class attribute
    @classmethod
    def rbi_cash(cls):
        print(f"RBI has {cls.cash}")
class SBI(RBI):
    pass
class HDFC(RBI):
    cash = 5000000
    @classmethod
    def hd_cash(cls):
        print(f"HDFC Cash is {cls.cash}")
        print(f"Total Cash is {cls.cash + cls.cash}")
#sbi_accnt = SBI()
#print(dir(sbi_accnt))
#print(sbi_accnt.available_cash)
#sbi_accnt.rbi_cash()
        
hdfc = HDFC()
hdfc.hd_cash()
hdfc.rbi_cash()


#Now let us implement the same using constructor
#kid--> Father Scenario-->

class Father:
    """Father call has will have some property valu"""
    def __init__(self):
        self.property=500000
    def father_property(self):
        print(f'Father property is {self.property}')
class Kid(Father):
    def __init__(self):
        self.property=100000
    def kid_property(self):
        print(f'kid own property is {self.property}')
        print(f'kid finale property is {self.property + self.property}')
        

Balu=Kid()
#print(Balu.property)
Balu.kid_property()
Balu.father_property()  #if parent class had constructor and child class also had constructor
                        #then the parent class will overrid by the child class

'''
#In the above parent class constructor is overriden so now we have the
#usage of super() --> constructor overriding
#super().__init__() --> calls super class constructor
#super().__init__(args) --> calls superclass constructor with args
#super().method() --> calls superclass method...

class Father:
    """Father call has will have some property valu"""
    def __init__(self):
        self.fproperty=500000
    def father_property(self):
        print(f'Father property is {self.property}')
class Kid(Father):
    def __init__(self):
        super().__init__()  #Calling superclass constructor
        self.kproperty=100000
    def kid_property(self):
        print(f'kid own property is {self.property}')
        print(f'kid finale property is {self.property + self.property}')

k=Kid()
print(k.fproperty())
print(k.kproperty)



















              
