import json
from collections import defaultdict
def get_array_from_txt(index_accurate):
    words = open('Data/data.txt', 'r')
    tab_word = ['abcde']
    dico_data = -1
    with open('Data/data_clean.json', 'r') as dico:
        dico_data = json.load(dico)
    print(dico_data)
    for word in tab_word:
        word += "#"
        # clean_word = word.strip().lower()
        #tab_word.append(clean_word)
        print(word)
        for index_letter in range(0, len(word)):
            set_up_dico(dico_data, word, index_letter + 1 - index_accurate, 1, index_accurate)
            index_letter += 1
        print(" toto ", json.dumps(dico_data))
    return tab_word


def set_up_dico(dico, word, index_word, index_accurate_current, index_accurate):
    print(index_word)
    if index_accurate_current == index_accurate:
        if index_word >= 0:
            if word[index_word] not in dico:
                dico[word[index_word]] = {}
        else:
            if '-' not in dico:
                dico['-'] = {}
    elif index_word < 0:
        if '-' not in dico:
            dico['-'] = {}
        return set_up_dico(dico['-'], word, index_word + 1, index_accurate_current + 1, index_accurate)
    else:
        if word[index_word] not in dico:
            dico[word[index_word]] = {}
        print(dico)
        return set_up_dico(dico[word[index_word]], word, index_word + 1, index_accurate_current + 1, index_accurate)


if __name__ == '__main__':
    french_word = get_array_from_txt(3)
    print(french_word)
