def palindrome(number):
    text = str(number)

    if text == text[::-1]:
        return True
    else:
        return False