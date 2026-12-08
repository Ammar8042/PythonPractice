def is_palindrome_no(num):
  if num < 0:
    return False
  original = num
  reversed = 0
  while num > 0:
    digit = num%10
    reversed = reversed * 10 + digit
    num //= 10
  return original = reversed

def is_palindrome(text):
  cleaned = ''.join(char.lower() for char in text if char.isalnum())
  return cleaned == cleaned[::-1]

def is_palindrome_twoP(text):
  text = text.lower()
  left, right = 0 , len(text)-1
  while left < right:
    if text[left] != text[right]:
      return False
    left += 1
    right -= 1
  return True

if __name__ == "__main__":
print(is_palindrome_no(121))
print(is_palindrome("txt"))
print(is_palindrome_twoP("radar"))
