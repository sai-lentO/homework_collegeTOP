def UPPER(word):
    return word.upper()

def LEN(word):
    return len(word)

def palidrom(word):
    if word[::-1] == word:
        return "это палидром"
    else:
        return "это не палидром"