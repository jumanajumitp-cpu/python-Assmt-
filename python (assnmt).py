#1. String Concatenation:

string1 = "Hello "
print(string1)
name = input("Enter your name: ")
string1 = string1 + name
print(string1)
string3 = ", welcome to Python programming"
string1 = string1 + string3
print(string1)

#2. String Slicing and Indexing
string1 = "Hello zara, welcome to python programming"
#Print the first character of the string.
print(string1[0])
#Print the last character of the string.
print(string1[-1])
#Print the first 5 characters of the string.
print(string1[:5])
#Print the last 11 characters of the string.
print(string1[-11:])
#Print the string in reverse.
print(string1[::-1])
#Use slicing and print the word “Python” from the existing string.
print(string1[21:27])

#3. String Methods
strM =  "Python beginner tutorial"

#Convert the sentence to uppercase.
print(strM.upper())
#Convert the sentence to lowercase.
print(strM.lower())
#Use Capitalize and return the sentence to the original input form.
print(strM.capitalize())
#Count the total number of occurrences of character ‘t’ in the string.
print(strM.count("t"))
#Replace all occurrences of “Python” with “Machine Learning” in the input string
#strM = “Python beginner tutorial”
print(strM.replace("python", "machine Learning"))

#Tuples
tup1 = (10, 20, 30)
tup2 = (40, 50, 60)
#a. Concatenate the two tuples and store it in “t_combine”
t_combine = tup1 + tup2
print(t_combine)
#Repeat the elements of “t_combine” 3 times
print(t_combine * 3)
#Access the 3rd element from “t_combine”
print(t_combine[2])
#Access the first three elements from “t_combine”
print(t_combine[:3])
#Access the last three elements from “t_combine”
print(t_combine[-3:])