student_dict = {
    "student": ["A", "B", "C"],
    "score": [56, 76, 98]
}

#Looping through dictionaries:
for (key, value) in student_dict.items():
    #Access key and value
    pass

import pandas
student_data_frame = pandas.DataFrame(student_dict)

#Loop through rows of a data frame
for (index, row) in student_data_frame.iterrows():
    #Access index and row
    #Access row.student or row.score
    pass

# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
#{"A": "Alfa", "B": "Bravo"}
df = pandas.read_csv("nato_phonetic_alphabet.csv")
NatoDict = df.set_index("letter")["code"].to_dict()

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

word = input("Enter a word: ")
word_char = [letter.upper() for letter in word]

list_of_words = [value for key, value in NatoDict.items() if key in word_char]
list_of_words2 = []

for w in word_char:
    for key,value in NatoDict.items():
        if w == key:
            list_of_words2.append(value)

print(list_of_words2)

print(list_of_words)