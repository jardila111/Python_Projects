def calculate_love_score(name_1, name_2):
    word_1 = "true"
    word_2 = "love"


    coincidences_word_1 = ""

    for letter in word_1:
        if letter in name_1:
            coincidences_word_1 = coincidences_word_1.append(letter)
        if letter in name_2:
            coincidences_word_1 = coincidences_word_1.append(letter)

    print(coincidences_word_1)

calculate_love_score("true", "ruet")