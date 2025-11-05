# https://pynative.com/python-input-and-output-exercise/
# Exercise 6: Write all content of a file into a new file by skipping line number 5
"""
Create a test.txt file and add the below content to it.

Given test.txt file:

line1
line2
line3
line4
line5
line6
line7
Expected Output: new_file.txt

line1
line2
line3
line4
line6
line7
"""

# opens test.txt in read only mode
fp = open("test.txt", 'r')
# variable for holding what is in file 1
text = fp.read()
fp.close()

# opens test2.txt in write mode
fp2 = open("test2.txt", 'w')
# writes to the file with what is in text
fp2.write(text)
fp2.close()
