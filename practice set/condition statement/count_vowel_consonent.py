# Count vowel and consonent in a sentence.
str = input("Enter a sentence: ")

vowel = 0
consonant = 0

for i in str.lower():
    if i.isalpha():
        if i in "aeiou":
            vowel += 1
        else:
            consonant += 1

print("Total vowels:", vowel)
print("Total consonants:", consonant)