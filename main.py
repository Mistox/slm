# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press ⌘F8 to toggle the breakpoint.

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



# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')
    french_word = ["chat", "chien", "oiseau", "maison", "arbre", "voiture"]
    ratio = calculate_letter_ratio(french_word)
    print(ratio)

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
