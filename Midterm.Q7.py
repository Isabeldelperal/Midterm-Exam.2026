def longest_c_word(filename):

    file = open(filename, "r")
    words = file.read().split()
    file.close()

    longest = ""

    for word in words:
        if word[0] == "c":
            if len(word) > len(longest):
                longest = word

    return longest

file = open("example.txt", "w")
file.write("cat car computer circle apple candle")
file.close()


result = longest_c_word("example.txt")

print("Longest word starting with 'c':", result)
