# Level 1 – Basic
# Q1. Create a string and print its length using len().
# name="varshasunil"
# print(len(name))

# Q2. Print the first and last characters of a string.
# name="varsha"
# print(name[0])
# print(name[-1])

# Q3. Print every character of a string using a for loop.
# name="varshasunil"
# for i in name:
#     print(i,end=" ")

# Q4. Convert a string into uppercase and lowercase.
# name="varshasunil"
# print(name.upper())
# print(name.lower())

# Q5. Reverse a string using slicing.
# name="varshasunil"
# print(name[::-1])
# print(name)

# Q6. Count the number of spaces in a sentence.
# sentence="i love learning python and ai technologies"
# count=0
# for i in sentence:
#     if i==" ":
#         count=count+1
# print(count)

# Q7. Concatenate your first name and last name.
# first_name="varsha"
# last_name="N"
# print(first_name+" "+last_name)

# Q8. Check whether a given character exists in a string.
# name="varsha"
# if "s" in name:
#     print("character exists in a string")
# else:
#     print("not exists")

# Q9. Count how many times the letter 'a' appears in a string.
# name="narayanamma"
# print(name.count("a"))

# Q10. Remove leading and trailing spaces using strip().
# name="  varsha  "
# print(name.strip())
# print(name)

# # Level 2 – Intermediate
# # Q1. Check whether a string is a palindrome.
# name=input("enter a word:")
# # name="racecar"
# reverse=name[::-1]
# print(reverse)
# if name==reverse:
#     print("palindrome")
# else:
#     print("not a palindrome")

# Q2. Count the number of vowels in a string.
# name="varsha"
# count=0
# for char in name:
#     if char in "aeiou":
#         count=count+1
# print(count)

# # Q3. Count the number of consonants in a string.
# name="varsha"
# count=0
# for char in name:
#     if char not in "aeiou":
#         count=count+1
# print(count)

# Q4. Count the number of words in a sentence.
# sentence="i love learning python"
# sentence=input("enter a sentence:")
# abc=sentence.split()
# print(len(abc))

# Q5. Reverse a string without using slicing or reversed().
# word="varsha"
# print("".join(reversed(word)))

# word="varsha"
# print(word[::-1])

#  Q5. Reverse a string without using slicing or reversed().
# word="varsha"
# result=""
# for i in word:
#     result=i+result
# print(result)

# Q6. Find the frequency of a given character in a string.
# word="programming"
# print(word)
# char=input("enter a character:")
# count=0
# for i in word:
#     if char==i:
#         count=count+1
# print(count)

# word="banana"
# count={}
# for i in word:
#     if i not in count:
#         count[i]=1
#     else:
#         count[i]=count[i]+1
# print(count)

# Q7. Replace all spaces in a string with hyphens.
# sentence="i love radhakrishna"
# print(sentence.replace(" ","-"))

# sentence="python is intresting to learn"
# print(sentence.replace("is","was"))

# Q8. Find the longest word in a sentence.
# sentence="i love python programming"
# sent=sentence.split()
# longest=sent[0]
# for i in sent:
#     if len(i)>len(longest):
#         longest=i
# print(longest)

# Q9. Check whether two strings are anagrams.
# word1=("silent")
# word2=("listen")
# word1=input("enter word1:")
# word2=input("enter word2:")
# w1=sorted(word1)
# w2=sorted(word2)
# print(word1,w1)
# print(word2,w2)
# if w1==w2:
#     print("anagram")
# else:
#     print("not a anagram")

# Q10. Remove duplicate characters from a string while preserving order.
# word="Narayanamma"
# word=input("enter a word:")
# result=""
# for i in word:
#     if i not in result:
#         result=result+i
# print(result)

# Level 3 – DSA practice
# Q1. Find the first non-repeating character in a string.
# word="narayanamma"
# for i in word:
#     w1=word.count(i)
#     print(i,w1)
#     if w1==1:
#         print(i)
#         break

# word="narayanamma"
# for i in word:
#     w1=word.count(i)
#     # print(i,w1)

#     if w1==1:
#         print("first non-repeating character:",i)
#         break
# else:
#         print("there is no non-repeating character")


# Q2. Find the first repeating character in a string.
# word=input("enter a string:")
# for i in word:
#     w1=word.count(i)

#     if w1>1:
#         print("first repating charater",i)
#         break
# else:
#     print(" there is no first repeating charater")

# Q3. Find the most frequently occurring character.
# word="banana"
# word=input("enter a word:")
# max_count=0
# freq_char=""
# for i in word:
#     w1=word.count(i)
#     if w1>max_count:
#         max_count=w1
#         freq_char=i
# print(freq_char)

# Q4. Check whether a string contains only digits.
# word=input("enter a string:")
# if word.isdigit():
#     print("string is digits")
# else:
#     print("string doesnt contain digits only")

# Q5. Capitalize the first letter of every word without using title().
# sentence="python is a programming language and its popular"
# s1=sentence.title()
# print(s1)

word="i love python programming"
w1=word.split()
for i in w1:
    word2=i[0].upper()+i[1:]
    print(word2,end=" ")

















# name="varshasunil"
# print(name.find("viki"))

# String Formatting with f-strings
# name="varsha"
# age=23
# place="bangalore"
# print(f"my name is {name} and age is {age} and pplace is{place}")

# 9. Looping Through a String
# name="varsha"
# for i in name: 
#     print(i)

# 8. Membership Operators in Strings
# name="varshasunil"
# print("suni" in name)
# print("viki" in name)
# print("varsha" not in name)

# 7. String Immutability
# name="varsha"
# name[0]="s"

# name="varshasuni"
# name=name[0:]+"l"
# print(name)

# G. join()
# words=["python","is","easy"]
# result="-".join(words)
# print(result)

# split()
# sentence="python is easy"
# result=sentence.split()
# print(result)

# E. count()
# name="varshasunil"
# print(name.count("s"))

