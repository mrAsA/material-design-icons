def translate(text):
    
    vowels = ["a", "e", "i", "o", "u"]
    rule1 = ["xr", "yt"]
    #  rule3 = ["qu"]
    #  rule4 = ["y"]

    words = text.lower().split(" ")
    translated_text = ""
    
    for word in words:
        #  if the words begin with vowels
        if word[0:1] in vowels or word[0:2] in rule1:
            translated_text += word + "ay "
        else:
            word_len = len(word)
            rule3 = word.find("qu")
            rule4 = word.find("y")

            for letter_index, letter in enumerate(list(word)):
                if letter in vowels:
                    if rule3 < letter_index and rule3 != -1:
                        translated_text += word[rule3 + 2 : word_len + 1] + word[0 : rule3 + 2] + "ay "
                    elif rule4 < letter_index and rule4 > 0:
                        translated_text += word[rule4 : word_len + 1] + word[0 : rule4] + "ay "
                    else:
                        translated_text += word[letter_index : word_len + 1] + word[0 : letter_index] + "ay "
                    break
                    
            if not translated_text or not translated_text.strip():
                if rule3 != -1:
                    translated_text += word[rule3 + 2 : word_len + 1] + word[0 : rule3 + 2] + "ay "
                elif rule4 > 0:
                    translated_text += word[rule4 : word_len + 1] + word[0 : rule4] + "ay "
                

    return translated_text.rstrip(" ")
                
