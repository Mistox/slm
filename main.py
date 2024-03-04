def get_array_from_txt(path):
  f = open(path, "r")
  tab_word = []
  for x in f:
    clean_word = x.strip()
    tab_word.append(clean_word)
  return tab_word

if __name__ == '__main__':
    french_word = get_array_from_txt("Temp/dictionary.txt")
    print(french_word)