# Operator Overloading
# Create a Money class and implement +, -, ==, >, and < so two money objects can be compared and calculated.

class Money:
    def __init__(self,value):
        self.value=value
    
    def __add__(self,other):
        return self.value+other.value
    
    def __sub__(self,other):
        return self.value-other.value
    
    def __eq__(self,other):
        return self.value==other.value
    
    def __gt__(self,other):
        return self.value>other.value

    def __lt__(self,other):
        return self.value<other.value


m1=Money(20)
m2=Money(10)

# +
print(m1.__add__(m2))


# -
print(m1.__sub__(m2))

# ==
print(m1.__eq__(m2))

# >
print(m1.__gt__(m2))


# <
print(m1.__lt__(m2))