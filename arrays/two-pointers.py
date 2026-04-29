'''
check for palindrome with punctuation
Time O(n) and Space O(1)
'''
def is_palindrome(s: str) -> bool:  
    left , right = 0, len(s) -1
    if(left == right):
        return True
    while(left < right):
        while left < right and not s[left].isalnum(): left +=1
        while left < right and not s[right].isalnum(): right -=1
        if(s[left]).lower() != s[right].lower():
            return False;
        left +=1; right -=1
    return True


'''
 Valid Palindrome II, Delete one charcter and check palindrome!
'''
def valid_palindrome(s: str) -> bool:
    def is_valid(l, r):
        while l < r:
            if(s[l] != s[r]):
                return False
            l += 1; r -= 1
        return True
    
    left, right = 0, len(s) -1
    while left < right:
        if(s[left] != s[right]):
            return is_valid(left+1, right) or is_valid(left, right-1)
        left +=1; right -=1
    return True

'''
Count all palenromic substrings. Check for even palindroms and odd palindroms. two pointers problem
Brut force O(n^3), after optimization O(n^2) and O(1) time space
'''
def count_substrings(s: str) -> int:
    count = 0
    def expand(left,right):
        nonlocal count
        while left >=0 and right < len(s) and s[left] == s[right]:
            count +=1; left -=1; right +=1

    for i in range(len(s)):
        expand(i,i)
        expand(i,i+1)
    
    return count


if __name__ == "__main__":
    print(count_substrings("abba"))