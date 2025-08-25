TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

user = { 
    "bob" : "123",
    "ann" :  "pass123", 
    "mike" : "password123",
    "liz" : "pass123"
}

username = input("Enter username: \n")
password = input("Enter password: \n")

if username in user and user.get(username) == password:
     print(f"Welcome to the app {username.title()}.")
     print(f"We have {len(TEXTS)} texts to analyze.")
else:
     quit("Wrong username or password. Terminating the program...")
    

txt_number = input(f"Enter the number of a text between 1 and {len(TEXTS)} : \n")

if txt_number.isdigit():
     print("---", end="")
else:
     quit("Wrong input. Terminating the program")

if int(txt_number) in range(1, len(TEXTS) + 1): 
     print("---")
else:
     quit("Wrong input. Terminating the program..")

text = TEXTS[int(txt_number) - 1]
text_1=text.replace(".", "").replace(",", "").split()

upper_case_words = 0
lower_case_words = 0
firts_letter_up = 0
for x in text_1:
     if x.isupper():
          upper_case_words += 1
     if x.islower():
          lower_case_words += 1
     if x[0].isupper():
          firts_letter_up += 1 

numbers = 0
count = 0
number_in_txt = text.split()
for x in number_in_txt:
     if x.isdigit():
          numbers += 1
          count = int(x) + count

print(f"There are {len(text_1)} words in the selected text.")
print(f"There are {firts_letter_up} titlecase words.")
print(f"There are {upper_case_words} uppercase words.")
print(f"There are {lower_case_words} lowercase words.")
print(f"There are {numbers} numeric strings.")
print(f"The sum of all the numbers is {count}.")

len_words=[]
for x in text_1:
    len_words.append(len(x))

len_words_set=set(len_words)

maxnum=max(len_words_set) + 1
final_list =[0]* maxnum

for x in text_1:
    final_list[len(x)] += 1

final_list.pop(0)
idx = 0
 
print("---------------------------")
print("LEN|" + "    OCCURENCES   " + "  |NR.")
print("---------------------------")

for x in final_list:
    idx += 1
    row = ("  " if idx<10 else " ") + str(idx) + "|" 
    for y in range(1, x + 1):
        row += "*"
    for z in range(1, 20 - x):
        row += " "
    row += "|" + str(x)
    print(row)

print()    
print(f"Text has been analyzed. Thank you for using this app, {username.title()}. \n Bye :)")






    

          
    

