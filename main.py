import json


def get_array_from_txt():
    words = open('Data/data.txt', 'r')
    tab_word = []
    for word in words:
        clean_word = word.strip().lower()
        clean_word += '#'
        tab_word.append(clean_word)
    return tab_word


def prepare_dico(dico_data, tab_words, index_accurate):
    for word in tab_words:
        for index_letter in range(0, len(word)):
            set_up_dico(dico_data, word, index_letter + 1 - index_accurate, 1, index_accurate)
            index_letter += 1
    save_data(dico_data)


def set_up_dico(dico, word, index_word, index_accurate_current, index_accurate):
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
        return set_up_dico(dico[word[index_word]], word, index_word + 1, index_accurate_current + 1, index_accurate)


def save_data(dico_data):
    with open('Data/data_clean.json', 'w', encoding='utf8') as f:
        json.dump(dico_data, f, ensure_ascii=False)


if __name__ == '__main__':
    array_words = get_array_from_txt()
    with open('Data/data_clean.json', 'r') as dico:
        dico_data = json.load(dico)
    prepare_dico(dico_data, array_words, 3)
    print(dico_data)
