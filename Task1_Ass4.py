#WAP Opens and reads a text file named sample.txt
#Prints its content line by line
#Handles errors gracefully if the file does not exist

try:
    with open("Task4.txt", "r") as file:
        for line in file:
            print(line.strip())
except FileNotFoundError:
    print("Error: The file 'Task4.txt' does not exist.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")