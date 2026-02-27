# When something is mutable, it means you can change it after its been created without making a brand new object
# A list is mutable when you can modify, replace, add, or even remove items inside the same list.
# A string is immutable when once its created, you cant change the characters inside it.

# Example: a playlist on your phone is mutable.
# You can remove songs, You can add new songs, And its still the same playlist you just modify it.

def show_mutable_vs_immutable():

    numbers = [10, 20, 30]
    print("Original list:", numbers)

    numbers[1] = 99
    numbers.append(40)
    print("Changed list:", numbers)

    print()

    word = "hello"
    print("Original string:", word)

    word = "H" + word[1:]
    print("New string:", word)

show_mutable_vs_immutable()