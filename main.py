import random
import json


def get_array_from_txt(path):
    f = open(path, "r")
    tab_word = []
    for x in f:
        clean_word = x.strip().lower()
        tab_word.append(clean_word)
    return tab_word


def calculate_letter_predictability(word_list, index_to_search):
    total_words_length = 0
    apparition_letter_dict = {}
    for word in word_list:
        total_words_length += len(word)
        first_letter = word[0]
        last_letter = word[-1]
        for index, letter in enumerate(word):
            count_letter_backward = 0
            if letter in apparition_letter_dict:
                apparition_letter_dict[letter]["letter_predictability"]["0"] += 1
            else:
                apparition_letter_dict[letter] = {"start": 0, "end": 0,
                                                  "letter_predictability": {"0": 1, "next_letter_proba": {}}}

            while count_letter_backward < index_to_search - 1:
                if index > count_letter_backward:
                    letter_backward = word[index - count_letter_backward - 1]
                    data_to_add = apparition_letter_dict[letter]["letter_predictability"][str("next_letter_proba")]

                    if count_letter_backward > 0:
                        i = 0
                        temp_data = apparition_letter_dict[letter]["letter_predictability"]["next_letter_proba"]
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
                            data_to_add[letter_backward] = {"count": 1, "pourcent": 0, "next_letter_proba": {}}

                else:
                    count_letter_backward += 1
                    break

                count_letter_backward += 1

        apparition_letter_dict = count_start_letter(apparition_letter_dict, first_letter)
        apparition_letter_dict = count_last_letter(apparition_letter_dict, last_letter)

    for letter in apparition_letter_dict:
        apparition_letter_dict[letter]["letter_predictability"]["0"] = \
            apparition_letter_dict[letter]["letter_predictability"]["0"] * 100 / total_words_length

    word_list_len = len(word_list)
    apparition_letter_dict = make_principal_statistics(apparition_letter_dict, word_list_len)

    apparition_letter_dict = make_other_statistics(apparition_letter_dict)

    apparition_letter_dict = dict(sorted(apparition_letter_dict.items()))

    return apparition_letter_dict


def count_start_letter(apparition_letter_dict, first_letter):
    if first_letter in apparition_letter_dict:
        apparition_letter_dict[first_letter]["start"] += 1
    else:
        apparition_letter_dict[first_letter]["start"] = 1
    return apparition_letter_dict


def count_last_letter(apparition_letter_dict, last_letter):
    if last_letter in apparition_letter_dict:
        apparition_letter_dict[last_letter]["end"] += 1
    else:
        apparition_letter_dict[last_letter]["end"] = 1
    return apparition_letter_dict


def make_principal_statistics(apparition_letter_dict, word_list_len):
    for letter in apparition_letter_dict:
        data = apparition_letter_dict[letter]
        if data["start"] > 0:
            apparition_letter_dict[letter]["start"] = data["start"] * 100 / word_list_len
        if data["end"] > 0:
            apparition_letter_dict[letter]["end"] = data["end"] * 100 / word_list_len

    return apparition_letter_dict


def make_other_statistics(apparition_letter_dict):
    for key in apparition_letter_dict:
        total = 0
        for key2 in apparition_letter_dict[key]["letter_predictability"]["next_letter_proba"]:
            total += apparition_letter_dict[key]["letter_predictability"]["next_letter_proba"][key2]["count"]
            for key3 in apparition_letter_dict[key]["letter_predictability"]["next_letter_proba"][key2][
                "next_letter_proba"]:
                total += \
                apparition_letter_dict[key]["letter_predictability"]["next_letter_proba"][key2]["next_letter_proba"][
                    key3]["count"]
            for key3 in apparition_letter_dict[key]["letter_predictability"]["next_letter_proba"][key2][
                "next_letter_proba"]:
                apparition_letter_dict[key]["letter_predictability"]["next_letter_proba"][key2]["next_letter_proba"][
                    key3]["pourcent"] = \
                    apparition_letter_dict[key]["letter_predictability"]["next_letter_proba"][key2][
                        "next_letter_proba"][key3]["count"] * 100 / total
        for key2 in apparition_letter_dict[key]["letter_predictability"]["next_letter_proba"]:
            apparition_letter_dict[key]["letter_predictability"]["next_letter_proba"][key2]["pourcent"] = \
                apparition_letter_dict[key]["letter_predictability"]["next_letter_proba"][key2]["count"] * 100 / total
    return apparition_letter_dict


def generate_word(letter_predictability, index_to_search):
    generated_word_in_progress, key = add_first_letter(letter_predictability)

    letter_proba = 0
    data_to_search = letter_predictability[key]["letter_predictability"]["next_letter_proba"]
    last_keys = [key]

    return add_next_letters(key, data_to_search, last_keys, letter_proba, generated_word_in_progress, index_to_search)


def add_first_letter(letter_predictability):
    generated_word_in_progress = ""
    current_number = 0
    random_end = random.randint(0, 100000000000000000)
    for key in letter_predictability:
        if letter_predictability[key]["end"] > 0:
            current_number += letter_predictability[key]["end"] * 1000000000000000
            if current_number >= random_end:
                generated_word_in_progress += key
                return generated_word_in_progress, key


def add_next_letter(data_to_search, last_keys, letter_proba, generated_word_in_progress, index_to_search):
    random_proba = random.randint(0, 100000000000000000)
    i = 0
    while i < index_to_search:
        i += 1
        for key in data_to_search:
            letter_proba += data_to_search[key]["pourcent"] * 1000000000000000
            if letter_proba >= random_proba:
                generated_word_in_progress += key
                last_keys.append(key)
                break
        if len(last_keys) > 2:
            break

    return [last_keys, generated_word_in_progress]


def add_next_letters(key, data_to_search, last_keys, letter_proba, generated_word_in_progress, index_to_search):
    while True:
        last_keys, generated_word_in_progress = add_next_letter(data_to_search, last_keys, letter_proba,
                                                                generated_word_in_progress, index_to_search)

        if len(last_keys) > 2:
            if last_keys[2] in letter_predictability[last_keys[1]]["letter_predictability"]["next_letter_proba"]:
                data_to_search = letter_predictability[last_keys[1]]["letter_predictability"]["next_letter_proba"][last_keys[2]][
                    "next_letter_proba"]
            else:
                return "".join(reversed(generated_word_in_progress))
        else:
            data_to_search = letter_predictability[last_keys[1]]["letter_predictability"]["next_letter_proba"]
        last_keys = last_keys[1:index_to_search + 1]

        start = 0
        start_random = random.randint(0, 100000000000000000)
        if letter_predictability[key]["start"] > 0:
            start += letter_predictability[key]["start"] * 1000000000000000
            letter_should_start = start >= start_random
            if letter_should_start:
                generated_word_in_progress += key
                return "".join(reversed(generated_word_in_progress))


def display_words(dic, index, number_of_words):
    for i in range(0, number_of_words):
        print(generate_word(dic, index))


if __name__ == '__main__':
    french_word = get_array_from_txt("Data/data.txt")
    # In this const, you can only set 3
    INDEX_TO_SEARCH = 3
    letter_predictability = calculate_letter_predictability(french_word, INDEX_TO_SEARCH)
    with open("./Temp/data.json", 'w') as f:
        json.dump(letter_predictability, f)
    # generated_word = generate_word(letter_predictability, index_to_search)
    display_words(letter_predictability, INDEX_TO_SEARCH, 100)
