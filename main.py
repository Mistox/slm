def get_array_from_txt(path):
    f = open(path, "r")
    tab_word = []
    for x in f:
        clean_word = x.strip().lower()
        tab_word.append(clean_word)
    return tab_word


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
                apparition_letter_dict[letter] = {"start": 0, "end": 0, "letter_predictability": {"0": 1, "-1": {}}}

            while count_letter_backward < index_to_search - 1:
                if index > count_letter_backward:
                    letter_backward = word[index - count_letter_backward - 1]
                    data_to_add = apparition_letter_dict[letter]["letter_predictability"][str("-1")]

                    if count_letter_backward > 0:
                        i = 0
                        temp_data = apparition_letter_dict[letter]["letter_predictability"]["-1"]
                        while i < count_letter_backward:
                            temp_data = temp_data[word[index - i - 1]]["next_letter_proba"]
                            i += 1
                        data_to_add = temp_data

                    if letter_backward in data_to_add:
                        data_to_add[letter_backward]["count"] += 1
                    else:
                        if count_letter_backward == index_to_search - 2:
                            data_to_add[letter_backward] = {"count": 1}
                        else:
                            data_to_add[letter_backward] = {"count": 1, "pourcent":0,"next_letter_proba": {}}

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
        apparition_letter_dict[letter]["letter_predictability"]["0"] = \
            apparition_letter_dict[letter]["letter_predictability"]["0"] * 100 / total_words_lenght

    word_list_len = len(word_list)

    for letter in apparition_letter_dict:
        data = apparition_letter_dict[letter]
        if data["start"] > 0:
            apparition_letter_dict[letter]["start"] = data["start"] * 100 / word_list_len
        if data["end"] > 0:
            apparition_letter_dict[letter]["end"] = data["end"] * 100 / word_list_len

    apparition_letter_dict = dict(sorted(apparition_letter_dict.items()))

    for key in apparition_letter_dict:
        total = 0
        for key2 in apparition_letter_dict[key]["letter_predictability"]["-1"]:
            total += apparition_letter_dict[key]["letter_predictability"]["-1"][key2]["count"]
        for key2 in apparition_letter_dict[key]["letter_predictability"]["-1"]:
            apparition_letter_dict[key]["letter_predictability"]["-1"][key2]["pourcent"] = apparition_letter_dict[key]["letter_predictability"]["-1"][key2]["count"] * 100 / total
    return apparition_letter_dict


def generate_word(ratio):
    generated_word = ""
    end = 0
    randomEnd = random.randint(0, 100000000000000000)
    total = 0
    for key in ratio:
        total += ratio[key]["end"]
        if ratio[key]["end"] > 0:
            print(randomEnd, ratio[key]["end"] * 100000000000000000, end)
            end += ratio[key]["end"] * 100000000000000000
            if end >= randomEnd:
                generated_word += key
                print("toto")
                print(generated_word)
                break

    print(total)

if __name__ == '__main__':
    french_word = ["chta", "xhta"]
    french_word1 = get_array_from_txt("Data/data.txt")
    ratio = calculate_letter_ratio(french_word1, 2)
    print(ratio)
