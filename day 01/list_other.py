# list - it's mutable
fruits = ["apple", "banana", "cherry", "date", "elderberry"]
fruits.append("fig")  # Add a new fruit to the list
apple_index = fruits.index("apple")  # Get the index of "apple"
fruits.remove("banana")  # Remove "banana" from the list

print(f"The index of 'apple' is: {apple_index}")  # Print the index of "apple"
print(fruits)  # Print the updated list

# tuple - it's immutable
coordinates = (10, 20)  # A tuple representing coordinates 
print(f"Coordinates: {coordinates}")  # Print the coordinates

# set - it's mutable and unordered
unique_numbers = {1, 2, 3, 4, 5}
unique_numbers.add(6)  # Add a new number to the set
unique_numbers.remove(1)  # Remove the number 1 from the set
unique_numbers.difference_update({2, 3})  # Remove multiple numbers from the set
print(f"Unique numbers: {unique_numbers}")  # Print the updated set

# dictionary - it's mutable and unordered
person = {
    "name": "Arif",
    "age": 23,
    "city": "Khan pur"
}
print(person.get("name"))  # Access the value associated with the key "name"
print(person.keys())  # Access the value associated with the key "age"
print(person.values())  # Access the value associated with the key "age"

