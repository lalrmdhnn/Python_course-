def is_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    reversed_text = ""

    for char in cleaned:
        reversed_text = char + reversed_text

    if cleaned == reversed_text:
        status = "is a palindrome"
    else:
        status = "is not a palindrome"
    return status


user = input("enter a word to check if its a palindrome : ")
print(is_palindrome(user))


# def char_frequency(text):
#     freq = {}

#     for char in text:
#         if char in freq:
#             freq[char] += 1
#         else:
#             freq[char] = 1

#     return freq


# print(char_frequency("lsaflkjiobsefseflijsaf"))


# def vowel_check(text):

#     vowels = "aiueo"
#     count = 0

#     for char in text:
#         if char.lower() in vowels:
#             count += 1
#     return count


# print(vowel_check("ks jflosi fosud fsduf osd"))


def reverse_words(sentence):
    # split the sentence into a list [i , love , python]
    words = sentence.split()
    reversed_sentence = ""

    for i in range(len(words) - 1, -1, -1):
        reversed_sentence += words[i] + " "

    return reversed_sentence.strip()

sentence = input("Enter a sentence to reverse: ")
print(reverse_words(sentence))


# # def reverse_words(sentence):
# #     return " ".join(sentence.split()[::-1])


# # print(reverse_words("I love python"))

# # # keyword


# # def name(first, second, last):

# #     print("hello", first, second, last)


# # name(second="Ramadhan", first="Hilal", last="hydrococo")


