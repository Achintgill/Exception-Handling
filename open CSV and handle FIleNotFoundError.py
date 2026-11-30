#Write a program to open a CSV or text dataset and handle FileNotFoundError.

file_name = "missing_dataset.csv"

try:
    with open(file_name, mode="r") as file:
        print(file.read())
except FileNotFoundError:
    print(f"Error: The file '{file_name}' does not exist. Please check the file name or path.")
