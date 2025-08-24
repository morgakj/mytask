#program to chect for a unique character in a word
word = "yusuf"
unique_letters = ""
for char in word:
    if word.count(char) ==1:
        unique_letters +=char
print(unique_letters)
#to check for character that are not unique

words= "peter"
multiple_char =""
for chars in words:
    if words.count(chars)==2:
        multiple_char +=chars
        print(multiple_char)
