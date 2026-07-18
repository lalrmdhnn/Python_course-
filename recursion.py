## palindrome


#
# def checkpalindrome(s, left, right):
#     if left >= right:
#         return True
#
#     if s[left] != s[right]:
#         return False
#
#     return checkpalindrome(s, left+1, right-1)
#
#
# if checkpalindrome(word,0, len(word)-1):
#     print("palindrome")
# else:
#     print("not palindrome")i

word = str(input("Enter a word: "))
def reverse_string(s,r,n):
    if n == 0:
        return r

    return reverse_string(s,r + s[n-1], n-1)

reversed = ""

print(reverse_string(word, reversed, len(word)))