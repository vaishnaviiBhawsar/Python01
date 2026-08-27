'''
1.
Find Occurrence of a Word in a String

Product Review Analysis System

An e-commerce company wants to analyze customer reviews.

The company wants a Python program to count how many times a particular word appears in a review.

Input Sentence:


iphone is good and iphone battery is strong


Word:


iphone


Output:


2


'''


s = input("Enter sentence:")
words = input("Enter word to find ")

count = 0
i = 0

while i<len(s) - len(words):

    j = 0
    match = 1

    while j<len(words):

        if s[i+j] != words[j]:
            match = 0
            break
        j = j+1

    if match == 1:
         count = count+1

    i=i+1

print("Number of occurance: ", count) 



              





