def is_palindrome(sequence):
    """
    Checks if a given sequence (string, list, tuple, etc.) is a palindrome.

    Args:
        sequence: The sequence to check.

    Returns:
        True if the sequence is a palindrome, False otherwise.
    """
    
    return sequence == sequence[::-1]
word1 = "madam"
print(f"'{word1}' is a palindrome: {is_palindrome(word1)}")  

word2 = "hello"
print(f"'{word2}' is a palindrome: {is_palindrome(word2)}")  

list1 = [1, 2, 3, 2, 1]
print(f"{list1} is a palindrome: {is_palindrome(list1)}")  

list2 = [10, 20, 30]
print(f"{list2} is a palindrome: {is_palindrome(list2)}")  
def is_phrase_palindrome(phrase):
    """
    Checks if a phrase is a palindrome, ignoring case and non-alphanumeric characters.
    """
    cleaned_phrase = "".join(char.lower() for char in phrase if char.isalnum())
    return cleaned_phrase == cleaned_phrase[::-1]

phrase1 = "A man, a plan, a canal: Panama"
print(f"'{phrase1}' is a palindrome (normalized): {is_phrase_palindrome(phrase1)}") 

phrase2 = "racecar"
print(f"'{phrase2}' is a palindrome (normalized): {is_phrase_palindrome(phrase2)}") 
