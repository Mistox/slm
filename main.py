import os.path

def get_array_from_txt():
    f = open('Data/data.txt', "r")
    tab_word = []
    for x in f:
        clean_word = x.strip().lower()
        tab_word.append(clean_word)
    return tab_word


if __name__ == '__main__':
    french_word = get_array_from_txt()
    print(french_word)