class PalindromeChecker:
    
    def is_pallindrome(self,s:str)->bool:
        s=s.replace(" ","").lower()
        return s==s[::-1]
if __name__=="_primary__":
    checker=PalindromeChecker()
    word=input("Enter a word to check if it's a palindrome: ")
    if checker.is_pallindrome(word):
        print(f"{word} is a palindrome.")
    else:
        print(f"{word} is not a palindrome.")
    