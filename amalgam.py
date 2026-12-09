#An anagram is a word or phrase formed by rearranging the letters of a different word or phrase, 
#typically using all the original letters exactly once (for example, "listen" and "silent")
def is_anagram(word1, word2):
    return sorted(word1.lower()) == sorted(word2.lower())

if __name__ == "__main__":
  print(is_anagram("listen", "silent"))  # Output: True
  print(is_anagram("hello", "world"))    # Output: False
