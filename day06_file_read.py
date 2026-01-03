"""
1. Encoding
1.1 Definition
1.2 Why encoding

2. File reading
2.1 What is file
2.2 File operations
(1) open()
(2) file.read([number])
(3) file.readlines() returns a list containing each line
(4) file.readline() read one line each time and between two lines has a break line
(5) for loop
(6) with open (🌟the most important)
2.3 Exercise

"""


"""
1. Encoding
1.1 Definition
Encoding is a set of rules that records the logic of converting between content and binary data.
There are lots of encoding and UTF-8 is the most popular one.
1.2 Why encoding
computer only understands 0 and 1, so if we input any info to a computer and must use encoding to translate human language to computer language.
human language ---> computer language (0 or 1)
              encoding             
"""

"""
2. File reading
2.1 What is file
Files are data stored on a hard drive, such as text files, video files and audio files etc.


2.2 File operations
File 3 operations: 1.open, 2.read/write, 3.close
(1) open()
open(name, mode, encoding)
name: what and where (file path)
mode: ONLY read, write or appending(文件追加)
encoding: encoding format (UTF-8)

Example1:
"""
# f = open('python.txt', mode='r', encoding='utf-8')

"""
The third parameter of `open()` is `buffering`, not `encoding`, therefore, UTF-8 must be specified using the keyword argument.
open(file, mode='r', buffering=-1, encoding=None, errors=None, newline=None)

Example2:
"""
# Absolute path: specific path search
f1 = open('/Users/serafinayu/PycharmProjects/pythonLearning/python-file-tools/Ihre_Majestät.txt', 'r', encoding='utf-8')
# relative path: Ihre_Majestät.txt shares same file with day06_file_encoding
# f2 = open('Ihre_Majestät.txt', 'r', encoding='utf-8')


# (2)file.read([number])
content = f1.read() # f1.read() means READ ALL
print(f"Content of f1: {content}")

#content = f1.read(3) only read 3 length
#print(content)

# close
f1.close()


# (3) file.readlines() = file.read().split("\n")
"""
readlines() returns a list containing each line
readlines() 返回一个包含每一行的列表
"""
f2 = open('/Users/serafinayu/PycharmProjects/pythonLearning/python-file-tools/Ihre_Majestät.txt', 'r', encoding='utf-8')
list = f2.readlines()
print(f"Content of f2 with file.readlines(): {list}")
print(f"Data type of list: {type(list)}")

"""
for line in f3.readlines():
    print(line)
Result in the console:
Guten Abend, Ihre Majestät!
              <----newline\n cannot be deleted 
Hallo!
* If we want delete line break \n, we can use strip().
strip() removes leading and trailing whitespace and line breaks.   
"""
f3 = open('Ihre_Majestät.txt', 'r', encoding='utf-8')
for line in f3.readlines(): # f3.readlines() is list and line is every element in the list; so data type of line is <class 'str'>
    line = line.strip() # data type of line is also <class 'str'>
    print(f"line in f3.readlines: {line}")


# (4) file. readline()
"""
file.readline(): read one line each time and between two lines has a break line
f4.readline(): Guten Abend, Ihre Majestät!

f4.readline(): Hallo!

So if you want to delete a break line, then better write:
print(f"f4.readline(): {f4.readline().strip()}")
print(f"f4.readline(): {f4.readline().strip()}")
"""
f4 = open('Ihre_Majestät.txt', 'r', encoding='utf-8')
print(f"f4.readline(): {f4.readline()}")
print(f"f4.readline(): {f4.readline()}")


# (5) for loop
"""
Syntactic Sugar Sample1:
d = {}
for key in d:
    pass
    
for key in d.keys():
    pass

Syntactic Sugar Sample2:      
f5 = open('Ihre_Majestät.txt', 'r', encoding='utf-8')
for line in f5.readlines():
    line = line.strip()
    print(f"line in f3.readlines: {line}")

Below the code is exactly like syntactic sugar and makes codes simpler    
"""
f5 = open('Ihre_Majestät.txt', 'r', encoding='utf-8')
for line in f5:
    print(f"For loop to read line: {line.strip()}") # still needs to delete the break line with strip()
f5.close()

"""
Syntactic Sugar Sample3: 
* After for loop is finished and it will automatically close the file
"""
for line in open('/Users/serafinayu/PycharmProjects/pythonLearning/python-file-tools/Ihre_Majestät.txt', 'r', encoding='utf-8'):
    print(f"For loop to read line: {line.strip()}") # still needs to delete the break line with strip()


# (6) with open (the most important)
"""
With the syntax the file will be closed automatically, so no needs to write file.close() anymore
"""
with open('/Users/serafinayu/PycharmProjects/pythonLearning/python-file-tools/Ihre_Majestät.txt') as f:
    for line in f:
        print(f"with open: {line.strip()}")

# 2.3 Exercise
"""
Solution 1:
⭐⭐⭐strip() + split() is a golden combination 
strip(): Removes whitespace characters from both ends of a string.
split(" "): Splits the string into lists by a single space.
line.strip().split(" "):
line.strip() means read each line and remove whitespace characters from both ends of string and
line.strip().split(" ") means splits each line into a list. For example: words_list: ['itheima', 'itcast', 'python']
"""
count = 0
with open('/Users/serafinayu/PycharmProjects/pythonLearning/python-file-tools/count_words.txt', 'r', encoding='utf-8') as f:
    for line in f:
        words_list = line.strip().split(" ")
        for word in words_list:
            if word == 'itheima':
                count += 1

print(f"count itheima: {count}")

"""
Solution 2:
"""
num = 0
f6 = open('count_words.txt', 'r', encoding='utf-8')
for line in f6.readlines():
    line = line.strip()
    for word in line.split(" "):
        if word == 'itheima':
            num += 1
f6.close()
print(f"num itheima: {num}")