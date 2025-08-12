

#1. Write a python program to create a dictionary of weekly temperatures in our city.
#The days should be the keys, and the temperatures (in Celsius) corresponding to the days should be the
#values using dictionary comprehension.
'''
Temperature={"Sunday": 35.6,"Monday": 38.6 ,"Tueday": 40.5,"Wednesday": 42.1,"Thursday": 37.3,"Friday": 41.6,"Saturday": 39.8}
for k,v in Temperature.items():
        print(k,v)
print("Hansika.N")
print("AIE24042")
'''
#2. Write a python program to find all Unique Words from Multiple Paragraphs.

#3. Write a python program using Set Operations for the course Survey Analysis.
     #Task: Perform union, intersection, and symmetric difference.
'''
Student1={"Data Structures and Algorithms","Python","MFC"}
Student2={"Java","Elements of Computing Systems","Operating Systems"}
print(Student1)
print(Student2)
Union=Student1.union(Student2)
print(Union)
Intersection=Student1.intersection(Student2)
print(Intersection)
Difference=Student1.difference(Student2)
print(Difference)
Difference=Student2.difference(Student1)
print(Difference)
print("Hansika.N")
print("AIE24042")
'''

#4. Write a python program to find the duplicate elements from a list.
    #Note: use for loops and set().
'''
Set1={"BMW","Lamborgini","Porsche","BMW","Rolls Royce","GTR","Porsche"}
for V in set(Set1):
    print(S)
print("Hansika.N")
print("AIE24042")
'''
   
#5.Write a python program to extract all the vowels (Lower or Upper case letters) from the given sentence.
'''
Sentence=("Welcome to Python Course")
S=set(Sentence)
print(S)
v={"a","e","i","o","u"}
d=Sintersection(v)
print("Th vowels present in ",Sentence,"are",d)
print("Hansika.N")
print("AIE24042")
'''

#6. Write a python program to Count how many times each character appears in a given string using dictionaries.
'''
s = "WelcomeToPythonCourse"
freq = {}

for c in Freq:
    if c in freq:
        freq[c] += 1
    else:
        freq[c] = 1

print(freq)
print("Hansika.N")
print("AIE24042")
'''

#7. Write a python code to Store student marks and calculate grade using dictionaries.
'''
Student_Score={"Data Structures and Algorithms": "O","Java": "A+" ,"MFC": "B+","Operating Systems":" A","Computer Networks": "A+","Python": "A"}
for c,g in Student_Scoreitems():
    print(c,g)
print("Hansika.N")
print("AIE24042")
'''

#8. Write a python program for the below scenario.
# Scenario: You are managing a small bookstore’s inventory.
 #Task: Update quantity and add/remove items.
'''c
Books=["Harry Potter","The Alchemist","Alice in Borderland","It Ends with us "]
print(Books)
Books.append("The sun also rises")
print(Books)
Books.remove("The Alchemist")
print(Books)
Bookspop(2)
print(Books)
print("Hansika.N")
print("AIE24042")
'''
 #9. Write a python code to concatenate three dictionaries into one.
'''
# Define three dictionaries
dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}
dict3 = {'e': 5, 'f': 6}

# Concatenate them using the unpacking operator (**)
combined_dict = {**dict1, **dict2, **dict3}

# Print the result
print("Combined Dictionary:", combineddict)
print("Hansika.N")
print("AIE24042")
'''

 #10. Write a  python code to swap keys and values in a dictionary. Assume all values are unique.

Dictionary ={"DAY1":23,"DAY2":43,"DAY3":29,"DAY4":98,"DAY5":56}
d={}
for K,V in Dictionaryitems():
    d[V]=K
print(d)
print("Hansika.N")
print("AIE24042")


#Lamba functions
#smaller of two numbers by passing lambda function as an argument to regular function.
'''
def small(a,b,c):
    if (a<b):
        return a
    elif(a<c):
        return a
    elif(b<a):
        return b
    elif(b<c):
        return b
    else:
        return c
sum =lambda x,y,z:x+y+z
diff=lambda x,y,z:x-y-z
#pass lambda function as argument to regular function
print("small of 3 num=",small(sum(-3,2,1),diff(-1,2,6),5))

#using lambda function in returning regular function
def increment(y):
    #argument(y)passed to lambda function
    retrun (lambda x:x+1)(y)
a=100
print
'''
