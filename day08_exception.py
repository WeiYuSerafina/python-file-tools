"""
1.Exception
1.1 Why catch exception/debug
1.2 Grammar
1.3 Catch specific exceptions
(1)Catch a specific exception
(2)Catch multiple specific exceptions
1.4 Catch all exceptions
1.5 else grammar
1.6 finally
1.7 Transitivity of Exceptions
⚠️ Key point: Once an exception is thrown, codes after the current exception will not be executed.

2.Python modul
2.1 Definition
2.2 Import Python's built-in modules
a.import ModuleName (as AnotherModuleName)
b.from ModuleName import function [as AnotherModuleName]
c.from ModuleName import *
2.3 Custom Module
a.Definition
b.The role of variable _maim_
"""


"""
1.Exception
1.1 Why catch exception/debug
By anticipating potential exceptions and making preparations in advance, we can have follow-up measures in place when an exception does occur.

1.2 Grammar
try:
   Codes may occur exceptions
except:
   if exceptions happen, and codes can fix exceptions 
   
🌟Core Example:  
try:
   code may occur exceptions
except ExceptType as Variable:
   solve the exception 
...
except ExceptType as Variable:
   solve the exception 
else (option):
   there is no exception
finally (option):
   No matter there is exception  or not, it will be executed        
"""

# Example:
f = None
try:
    f = open("/Users/serafinayu/PycharmProjects/pythonLearning/python-file-tools/lala.txt", "r", encoding="utf-8")
except:
    f = open("/Users/serafinayu/PycharmProjects/pythonLearning/python-file-tools/lala.txt", "w", encoding="utf-8")
print(f"f's content: {f.read()}")
f.close()
"""
The previous condition: lala.txt does not exist
error:
Traceback (most recent call last):
  File "/Users/serafinayu/PycharmProjects/pythonLearning/python-file-tools/day08_exception.py", line 29, in <module>
    print(f"f's content: {f.read()}")
io.UnsupportedOperation: not readable
Analysis: because write() CAN NOT be readable
mode readable writeable
r    ✅       ❌
w    ❌       ✅
a    ❌       ✅ 
Why after the above error and runs it again, the console shows f's content: ?
Because the first time run the file lala.txt did not exist, so the code of exception was executed. Also as write() IS NOT readable, so it occurs the error.
The second run the code of try is executed because lala.txt was being established due to the first run.

1.3 Catch specific exceptions
(1)Catch a specific exception
try:
   ...
   except ExceptType as Variable:
   ...solution
To catch the specific exception. If the real exception matches what we write, then we catch the error successfully. If not, still does not catch the error.
(2)Catch multiple specific exceptions
"""
# Catch multiple specific exceptions with distinguish (recommend)
try:
    print(1 / 0)
except FileNotFoundError as e: # e shows the name of exceptions
    print("FileNotFoundError", e)
except ZeroDivisionError as e:
    print("ZeroDivisionError", e)

# Catch multiple specific exceptions without distinguish (not recommend)
try:
    print(1/0)
except(NameError, ZeroDivisionError) as e:
    print("ZeroDivisionError", e)

"""
1.4 Catch all exceptions
(1)Why 
We do not care the specific exceptions but we just want catch exceptions as long as it occurs.
"""
try:
    1/0
except Exception as e:
    print("It occurs error: ", e)

# 1.5 else grammar
try:
    1/0
except Exception as e:
    print("It occurs error: ", e)
else:
    print("Everything is ok")

# 1.6 finally
"""
It occurs error ---> except to catch exception
No exception occurs ---> else 
No matter there is exception  or not ---> finally 
"""
try:
    1/0
except Exception as e:
    print("It occurs error: ", e)
else:
    print("Everything is ok")
finally:
    print("No matter there is exception  or not, it will be executed.")

# 1.7.Transitivity of Exceptions
# Case 1:
def f02():
    print("02start")
    1/0
    print("02end")

def f01():
    print("01start")
    f02()
    print("01end")

def main():
    f01()

main()

"""
/usr/local/bin/python3.9 /Users/serafinayu/PycharmProjects/pythonLearning/data container/test.py 
Traceback (most recent call last):
  File "/Users/serafinayu/PycharmProjects/pythonLearning/data container/test.py", line 15, in <module>
    main()
  File "/Users/serafinayu/PycharmProjects/pythonLearning/data container/test.py", line 13, in main
    f01()
  File "/Users/serafinayu/PycharmProjects/pythonLearning/data container/test.py", line 9, in f01
    f02()
  File "/Users/serafinayu/PycharmProjects/pythonLearning/data container/test.py", line 4, in f02
    1/0
ZeroDivisionError: division by zero
01start
02start

Process finished with exit code 1
"""

# Improve case 1:
def f02():
    print("02start")
    1/0
    print("02end")

def f01():
    print("01start")
    f02()
    print("01end")

def main():
    f01()

try:
    main()
except Exception as e:
    print("There is an exception", e)

"""
Why console shows:
01start
02start
There is an exception division by zero
⚠️ 关键点：异常一旦抛出，Python 会立刻“中断当前函数的正常执行流程”
⚠️ Key point: Once an exception is thrown, Python will immediately "interrupt the normal execution flow of the current function".
"""


"""
2.Python module
2.1 Definition
Python module is a Python file that ends with .py. Each module is a toolkit(工具包🧰) and each toolkit has different tools 
to provide different functions.
(1)Grammar
*import ModuleName
import ModuleName1, ModuleName2
ModuleName.FunctionName()
* import ModuleName = Essentially it imports a file called ModuleName.py, which is included with the Python official documentation.
"""

# 2.2 Import Python's built-in modules
# a.import ModuleName
import time
print("start")
time.sleep(1)
print("end")

# a.import ModuleName as AnotherModuleName
import random as r
r.randint(1,10) # randint(a, b) 用来生成一个在 [a, b] 之间的随机整数（包含 a 和 b

# b.from ModuleName import function [as AnotherModuleName]
# Directly write with the function() instead of Module.function()
from random import randint
randint(1,10)

from random import randint as rd
rd (1,10)

# c.from ModuleName import * (import all functions)
# It does not recommend because its poor readability. We cannot distinguish function choices from which modules.
from random import *
from time import *
randint(1,10)
choices(['a', 'b'])


"""
2.3 Custom Module
a.Definition
When we need personalized modules, we can achieve this through custom modules.

b.The role of variable __maim__
"""






















