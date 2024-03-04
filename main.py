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

def calculate_letter_ratio(wordList, index_to_search):
    total_words_lenght = 0
    search_till_nb = create_index_to_search(index_to_search)
    apparition_letter_dict = {}
    for word in wordList:
        total_words_lenght += len(word)
        fist_letter = word[0]
        last_letter = word[-1]

        for index, letter in enumerate(word):
            count_letter_backward = 0
            print("letter", letter)
            if letter in apparition_letter_dict:
                print(apparition_letter_dict)
                print("tooooooo", letter)

                apparition_letter_dict[letter]["letter_predictability"]["0"] += 1
                print(apparition_letter_dict)
            else:
                apparition_letter_dict[letter] = {"start": 0, "end": 0, "letter_predictability" : search_till_nb}

            while count_letter_backward < index_to_search:
                if index > count_letter_backward:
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
        print(apparition_letter_dict[letter]["letter_predictability"]["0"])

    apparition_letter_dict = dict(sorted(apparition_letter_dict.items()))
    return apparition_letter_dict

if __name__ == '__main__':
    french_word = ["chata"]
    ratio = calculate_letter_ratio(french_word, 2)
    print(ratio)
