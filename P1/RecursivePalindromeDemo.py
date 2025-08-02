#ctrl+ b to toggle  file explorer

def is_palindrome(string_1):
    return is_palindromeHelper(string_1, 0, len(string_1)-1)

def is_palindromeHelper(string_1, low, high):
    if high <= low:  # Base case
        return True
    elif string_1[low] != string_1[high]:  # Base case
        return False
    else:
        return is_palindromeHelper(string_1, low + 1, high - 1)  # Added return

def main():
    #alt + shift + down  to copy to next line
    #alt + up/down to move a line
    #ctrl + d to select occurrence
    print("Is moon a palindrome?", is_palindrome("moon"))
    print("Is noon a palindrome?", is_palindrome("noon"))
    print("Is a a palindrome?", is_palindrome("a"))
    print("Is aba a palindrome?", is_palindrome("aba"))
    print("Is ab a palindrome?", is_palindrome("ab"))

main()  # Call the main function

# ctrl + ~ : to open terminal