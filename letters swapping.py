from random import randint
output = 0
capitalized = True   #if the first letter is capitalized
punctuation = 0      #punctuation
text = input("message :")

try:
    text = str(text)
except:
    output = "Wrong input (not str)"
    print(output)

text = text.split()

text_char=[]

if output == "error":
    pass
else:
    output = []

if output == []:
    for i,word in enumerate(text):          #for each word

        if "," in word:                     #defining which punctuation is where in the word
            punctuation = word.index(",")
        elif "." in word:
            punctuation = word.index(".")
        elif "!" in word:
            punctuation = word.index("!")
        elif "?" in word:
            punctuation = word.index("?")

        capitalized = True
        char_content = []                   #create the word's list
        for char in word:
            char_content.append(char)
        if punctuation != 0:
            char_content.pop(punctuation)
        output += " "
        while len(char_content) > 0:                         #for each character
            try:
                n = randint(0,(len(char_content)-1))
                letter = char_content.pop(n)
            except:
                letter = char_content.pop()

            if i == 0 and capitalized or output[-1] == " " and output[len(output)-2] == ".":
                output += letter.capitalize()
                capitalized = False
            else:
                output += letter.lower()

        if punctuation != 0:
            output += word[punctuation]
            punctuation = 0

output.pop(0)       #remove the first space

text_final = ""
if output != "Wrong input (not str)":
    for i in output:
        #text_final += " "
        for j in i:
            text_final += i
else:
    text_final = "Wrong input (not str)"

print(text_final)