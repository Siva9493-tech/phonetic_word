# student_dict = {
#     "student": ["Angela", "James", "Lily"],
#     "score": [56, 76, 98]
# }
#
# # Looping through dictionaries:
# for (key, value) in student_dict.items():
#     #Access key and value
#     print(key,value)
#
# import pandas
# student_data_frame = pandas.DataFrame(student_dict)
#
# #Loop through rows of a data frame
# for (index, row) in student_data_frame.iterrows():
#     #Access index and row
#     #Access row.student or row.score
#     print(row)

# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}
#
# #TODO 1. Create a dictionary in this format:
# {"A": "Alfa", "B": "Bravo"}
#
# #TODO 2. Create a list of the phonetic code words from a word that the user inputs.
#

import pandas

data_file=pandas.read_csv("nato_phonetic_alphabet.csv")
phonetic_set={row.letter:row.code for (index,row) in data_file.iterrows()}
def generate_phonetic():
    word=input("Enter a word: ").upper()
    try:
        phon_word=[phonetic_set[letter] for letter in word]
    except KeyError:
        print("Sorry!Only letters in the alphabets are allowed")
        generate_phonetic()
    else:
        print(phon_word)

generate_phonetic()