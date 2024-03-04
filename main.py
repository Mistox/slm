def get_array_from_txt(path):
    f = open(path, "r")
    tab_word = []
    for x in f:
        clean_word = x.strip()
        tab_word.append(clean_word)
    return tab_word

def create_index_to_search(nb):
    index_to_search = {"0": 1}
    for i in range(nb - 1):
        index_to_search[str(-i - 1)] = {}
    return index_to_search

def calculate_letter_ratio(word_list, index_to_search):
    total_words_lenght = 0
    apparition_letter_dict = {}
    for word in word_list:
        total_words_lenght += len(word)
        fist_letter = word[0]
        last_letter = word[-1]
        for index, letter in enumerate(word):
            count_letter_backward = 0
            if letter in apparition_letter_dict:
                apparition_letter_dict[letter]["letter_predictability"]["0"] += 1
            else:
                apparition_letter_dict[letter] = {"start": 0, "end": 0, "letter_predictability" : create_index_to_search(index_to_search)}

            while count_letter_backward < index_to_search - 1:
                if index > count_letter_backward:
                    letter_backward = word[index - count_letter_backward - 1]
                    letter_predictability_index = -count_letter_backward - 1
                    print(letter_predictability_index)

                    if letter_backward in apparition_letter_dict[letter]["letter_predictability"][str(letter_predictability_index)]:
                        apparition_letter_dict[letter]["letter_predictability"][str(letter_predictability_index)][letter_backward]["count"] += 1

                    else:
                        apparition_letter_dict[letter]["letter_predictability"][str(letter_predictability_index)][letter_backward] = { "count" : 1 }

                else:
                    count_letter_backward += 1
                    break

                count_letter_backward += 1

        if fist_letter in apparition_letter_dict:
            apparition_letter_dict[fist_letter]["start"] += 1
        else:
            apparition_letter_dict[fist_letter]["start"] = 1

        if last_letter in apparition_letter_dict:
            apparition_letter_dict[last_letter]["end"] += 1
        else:
            apparition_letter_dict[last_letter]["end"] = 1

    for letter in apparition_letter_dict:
        apparition_letter_dict[letter]["letter_predictability"]["0"] = apparition_letter_dict[letter]["letter_predictability"]["0"] * 100 / total_words_lenght

    word_list_len = len(word_list)

    for letter in apparition_letter_dict:
        data = apparition_letter_dict[letter]
        if data["start"] > 0:
            apparition_letter_dict[letter]["start"] = data["start"] * 100 / word_list_len
        if data["end"] > 0:
            apparition_letter_dict[letter]["end"] = data["end"] * 100 / word_list_len


    apparition_letter_dict = dict(sorted(apparition_letter_dict.items()))
    return apparition_letter_dict

if __name__ == '__main__':
    french_word = ["chat", "chien", "oiseau", "maison", "arbre", "voiture"]
    french_word1 = ["chat"]
    ratio = calculate_letter_ratio(french_word, 3)
    print(ratio)
