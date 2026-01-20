import math as m
class calculator :

    def add ( self , a , b ) :
        return a + b

    def subtract ( self , a , b ) :
        return a - b

    def multiply ( self , a , b ) :
        return a * b

    def divide ( self , a , b ) :
        return a / b if b != 0 else "Error : Division by zero is not allowed ."

    def power ( self , a , b ) :
        return a ** b

    def sqrt ( self , a ) :
        return m.sqrt(a)

    def sin ( self , a ) :
        return m.sin(m.radians(a))

    def cos ( self , a ) :
        return m.cos(m.radians(a))

    def tan ( self , a ) :
        return m.tan(m.radians(a))



