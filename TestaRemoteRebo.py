def twowords (word1,word2):
    if len(word1) > len(word2):
        return word1
    else:
        return word2
print("Den längsta ord är:",twowords("bok","linjal"))
