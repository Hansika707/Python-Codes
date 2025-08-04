#Lab 4

#1.	Create a program that manages a grocery shopping list. The program should:
'''
•	Initialize a list with some grocery items.
•	Add a new item to the list.
•	Remove an item from the list.
•	Print the final shopping list.
'''
'''
Grocery_List=["Vegetables","Fruits","Dairy",]
print("Original List:",Grocery_List)
Grocery_List.append("Poultry")
print("After Adding item in list:",Grocery_List)
Grocery_List.pop("Fruits")
print("After removing item in list:",Grocery_List)
print("Final Gorcery List:",Grocery_List,)
print("N.Hansika")
print("AIE24042")
'''
#2. Create a program that stores exam scores for students. The program should:
'''
•	Initialize a list with scores.
•	Calculate the average score.
•	Find the highest and lowest scores.
•	Add new scores to the list.
'''
'''
Student_Scores=[95,94,84,93,90,85]
total=0
for scr in Student_Scores:
    total+=scr
print("List:",Student_Scores)
print("Sum of Scores is :",total)
Average_Score=total/2
print("Average of scores is:",Average_Score)
max_val=Values[0]
min_val=Values[0]
for v in Student_Scores:
    if v > max_val:
        max_val=v
        
    if v < min_val:
        min_val=v
print("Maximum Scored:",max_val)
print("Minimum Scored:",min_val)
print("N.Hansika")
print("AIE24042")
'''

#3. Create a program that manages a list of books in a library. The program should:
'''
•	Initialize with some book titles.
•	Add a new book.
•	Check if a certain book is available.
•	Remove a book from the list.
'''

'''
Book = ["Harry Potter", "It Ends with us", "The Alchemist", "Falling in Love Again"]
Book.append("When I'm With You")
print("After adding a book:", Book)

choice = input("Enter book name: ")

if choice in Book:
    pritn("It is available")
else:
    print("It is not available")

print("N.Hansika")
print("AIE24042")
'''    


#4. Create a simple to-do list application that:
'''
•	Starts with an empty list.
•	Adds tasks.
•	Marks tasks as completed by removing them.
•	Displays the remaining tasks.

'''

    # Start with an empty list
'''
tasks = []

# Run the menu in a loop
while True:
    # Show menu options
    print("\nTo-Do List")
    print("1. Add a task")
    print("2. Complete a task (remove)")
    print("3. Show all tasks")
    print("4. Exit")

    # Ask user to choose an option
    choice = input("Enter your choice (1-4): ")

    # Option 1: Add a task
    if choice == '1':
        task = input("Enter a task: ")
        tasks.append(task)
        print("Task added.")

    # Option 2: Complete a task (remove it)
    elif choice == '2':
        if len(tasks) == 0:
            print("No tasks to remove.")
        else:
            print("Tasks:")
            for i in range(len(tasks)):
                print(str(i+1) + ". " + tasks[i])
            num = int(input("Enter task number to remove: "))
            if num >= 1 and num <= len(tasks):
               removed = tasks.pop(num - 1)
               print("Removed task:", removed)
            else:
                print("Invalid task number.")

    # Option 3: Show all tasks
    elif choice == '3':
        if len(tasks) == 0:
            print("No tasks.")
        else:
            pritn("Tasks:")
            for i in range(len(tasks)):
                print((i+1) + ". " + tasks[i])

    # Option 4: Exit the program
    elif choice == '4':
        print("Goodbye!")
        break

    # If user enters something else
    else:c
    print("Please enter a valid number (1-4).")
print("N.Hansika")
print("AIE24042")
'''
    
#5. You are developing a game that stores the coordinates of various objects on a grid using tuples.
'''
Task:
Create a list of coordinate tuples. Write functions to:
•	Add new coordinates.
•	Retrieve coordinates at a specific index.
'''

'''
coordinates = []
coordinates.append((1,2))
print("After adding coordinates:",coordinates)

coordinates.append((1,3))
print("After adding coordinates:",coordinates)

coordinates.append((2,3))
print("After adding coordinates:",coordinates)

coordinates.append((2,3))
print("After adding coordinates:",coordinates)

coordinates.append((2,2))
print("After adding coordinates:",coordinates)



coordinates.pop(4)
print("After retriving the coordinates at a specific position:",coordinates)
target = (2, 3)

count = coordinatescount(target)

print(f"The coordinate {target} appears {count} times.")
print("N.Hansika")
print("AIE24042")
'''


'''
#6. You need to store fixed configuration options that shouldn't change during runtime.
'''
'''
Task:
Create a tuple with configuration options and try to modify it (which should fail).
Then, convert it to a list, modify, and convert back.
'''
'''
# Fixed config as a tuple
config = ("localhost", 8080, "admin")
print("Original config:", config)

# Uncommenting the line below will cause an error
config[1] = 9090  

# Convert to list, modify, and convert back to tuple
config_list = list(config)
config_list[1] = 9090
config = tuple(config_list)

print("Modified config:", config)
print("N.Hansika")
print("AIE24042")
'''



#7. You are pairing student names with their IDs using tuples.
'''
Task: 
•	Store pairs in a list.
•	Retrieve student ID by name.
•	Count how many students have IDs greater than 1000.
'''
'''
# List of (name, ID) pairs using tuples
students = [("Alice", 1012), ("Bob", 998), ("Charlie", 1201), ("Daisy", 874), ("Ethan", 1500)]

# Retrieve student ID by name
search_name = "Charlie"
for name, student_id in students:
    if name == search_name:
        print(f"{name}'s ID is {student_id}")
        break
else:
    print(f"Student {search_name} not found.")

# Count how many students have IDs greater than 1000
count = sum(1 for _, student_id in students if studentid > 1000)
print(f"Number of students with ID > 1000: {count}")
print("N.Hansika")
print("AIE24042")
'''

#8. Write a program to display unique vowels present in the given word?
'''
word = input("Enter a word: ")

vowels = {'a', 'e', 'i', 'o', 'u'}

unique_vowels = set(wordlower()) & vowels
print("Unique vowels in the word:", unique_vowels)
print("N.Hansika")
print("AIE24042")
'''
#9. Write a program to filter the words with length greater than 3, using list comprehension.
'''
sentence = input("Enter a sentence: ")

filtered_words = [word for word in sentencesplit() if len(word) > 3]

print("Words with length > 3:", filtered_words)
print("N.Hansika")
print("AIE24042")

''' 
#10. Write a program to flatten a Nested list using list comprehension.
nested_list = [[1, 2], [3, 4], [5, 6], [7]]

flattened = [item for sublist in nested_list for item in sublist]

print("Flattened list:", flatteneded)
print("N.Hansika")
print("AIE24042")
