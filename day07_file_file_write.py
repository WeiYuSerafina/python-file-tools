"""
1. File write
1.1 Definition
1.2 flush()

2. File append
2.1 Definition

3.File binary
3.1 Definition

4.Comprehensive Exercise


5.Summary
(1) r only read
(2) w overwrite
(3) a append
(4) b binary processing
"""

# 1. File write
# 1.1 Definition
"""
(1) Format
f = open('/Users/serafinayu/PycharmProjects/pythonLearning/python-file-tools/Ihre_Majestät.txt', 'w', encoding = 'utf-8')
f.write("Hello World")
f.flush()
f.close()

(2) Mode:
- only read 
- w write 
- a append
"""
f = open('/Users/serafinayu/PycharmProjects/pythonLearning/python-file-tools/Ihre_Majestät.txt', 'w', encoding = 'utf-8')

# write Hello World in the file
"""
Function write() means write contents in the buffer
In w mode:
- If there is no file(open('/CreateFile.txt', 'w', encoding = 'utf-8')), it will create a file
- If there is already a file, the contents in the file will be ALL replaced by the new content. The old contents will be disappear.
"""
f.write("Hello World")

# Write the contents of the buffer to the hard disk file
"""
(1) How to understand well with f.write("xxx") and f.flush()?
For example: Shooting requires first loading the bullet into the pistol.
(2) Buffer and hard disk
To be efficient. If everytime we write once a content and then save in the hard disk, it always go repeatedly finding address, opening and closing.
So better wir fist accumulate data info in the buffer and only once save in the hard disk.
"""

f.flush()

f.close()


# 1.2 flush()
"""
Definition:
The flush() function is used to immediately force data that is still in the memory buffer to be written to the target (usually the disk or terminal).

Results:
f1.flush(): 0.026617765426635742
without f1.flush(): 0.004358053207397461

Why so:
f1.flush(): forces the data to be written to disk immediately,
without flush(): disk I/O is very slow;  Python and the operating system will "accumulate data in batches before writing it, so it is actually faster.

"""
import time

start = time.time()
f1 = open('/Users/serafinayu/PycharmProjects/pythonLearning/python-file-tools/Ihre_Majestät.txt', 'w', encoding = 'utf-8')

for i in range(10000):
    f1.write(str(i) + "\n")
    f1.flush()

end = time.time()
print(f"How long it needs to process: {end - start}")


# 2. File append
# 2.1 Definition
""" 
In a mode, if the file does not exist, it will be created. 
In a mode, if the file exists, it will be appended to the end of the file.
\n should add: write() will not change line automatically
"""
f2 = open('/Users/serafinayu/PycharmProjects/pythonLearning/python-file-tools/append_words.txt', 'a', encoding = 'utf-8')

f2.write("lala\n") # write() will not change line automatically
f2.write("haha\n")

f2.close()



# 3.File binary
# 3.1 Definition
"""
Non-text must include the b, and be processed in binary mode (0 and 1)
"""
# Copy test.mkv in the D drive to E drive

# open
fread = open('D:/test.mvk', 'rb')
fwrite = open('E:/test.mvk', 'wb') # It will be created in the E drive

content = fread.read()
fwrite.write(content)

# close
fwrite.close()


# 4.Comprehensive Exercise
"""
Goal: Delete lines with test
Problem-solving Logic:
At the same time check each line if has test in the 'bill.txt'
- Yes, use 'continue' to finish 'delete lines with test'
- No, use write the line in the 'bill_delete_test.txt'
"""
fr = open('/Users/serafinayu/PycharmProjects/pythonLearning/python-file-tools/bill.txt', 'r', encoding='utf-8')
fw = open('/Users/serafinayu/PycharmProjects/pythonLearning/python-file-tools/bill_delete_test.txt', 'w', encoding='utf-8')

for line in fr.readlines():
    line = line.strip() # delete \n and extra spaces at begin and end
    # print(line)
    if line.split(",")[4] == '测试':
        continue # (这轮我不干了，直接开始下一轮循环)the current line will not be executed anymore and next line will be tested under if condition
    else:
        fw.write(line + '\n') # \n is necessary because write()n cannot change a new line automatically

# close
fr.close()
fw.close()




