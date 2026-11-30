#Write a program to search for a key in a frequency dictionary and handle KeyError.

freq_dict={
    "apple": 5,
    "banana": 6,
    "orange":7
}
try:
    search_key = input("Enter item to check frequency: ")
    print(f"Frequency of '{search_key}': ", freq_dict[search_key])

except KeyError:
    print(f"Error: '{search_key}' was not found in the frequency dictionary.")
