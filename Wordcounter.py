#         print("Too High!")

#     elif guess < secret_number:
#         print("Too Low!")

#     else:
#         print("Correct!")
#         print("You guessed it in", attempts, "attempts")
#         break



paragraph = input("Enter a paragraph: ")

# Count words
words = paragraph.split()
word_count = len(words)

# Find longest word
longest_word = ""

for word in words:
    if len(word) > len(longest_word):
        longest_word = word

# Count vowels
vowel_count = 0

for ch in paragraph:
    if ch.lower() in "aeiou":
        vowel_count += 1

print("Number of words:", word_count)
print("Longest word:", longest_word)
print("Number of vowels:", vowel_count)