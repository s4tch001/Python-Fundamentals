# Variable scope = where a variable is visible and accessible.
# Score resolution = (LEGB) local -> enclosed -> global -> built-in

# variable scope
# local scope
# func1 don't have access to variable b as well as func2 to variable a.
def func1():
    a = 1
    print(a)
def func2():
    b = 2
    print(b)

func1()
func2()

# enclosed function

def func3():
    a = 1
    x = 3
    def func4():
        b = 2
        x = 4
        print(b)
        print(a)
        print(x)
    func4()

func3()

# global scope
def func5():
    print(x)
def func6():
    print(x)

x = 3
func5()
func6()

# built-in
from math import e

def func7():
    print(e)

func7()