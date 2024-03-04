def get_array_from_txt(path):
  f = open(path, "r")
  tab_word = []
  for x in f:
    clean_word = x.strip()
    tab_word.append(clean_word)
  return tab_word

def calculate_letter_ratio(wordList):
    total_words_lenght = 0
    apparition_letter_dict = {}
    for word in wordList:
        total_words_lenght += len(word)
        for letter in word:
            if letter in apparition_letter_dict:
                apparition_letter_dict[letter] +=  1
            else:
                apparition_letter_dict[letter] = 1
    for letter in apparition_letter_dict:
        apparition_letter_dict[letter] = apparition_letter_dict[letter] * 100 / total_words_lenght

    apparition_letter_dict = dict(sorted(apparition_letter_dict.items()))
    return apparition_letter_dict

if __name__ == '__main__':
    french_word = get_array_from_txt("Temp/dictionary.txt")
    ratio = calculate_letter_ratio(french_word)
    print(ratio)