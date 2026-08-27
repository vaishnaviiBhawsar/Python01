'''
8.
Find the Second Highest Repeating Character in a String

Social Media Trend Analysis System

A social media company analyzes hashtags and user comments to identify trending character patterns.

The analytics team wants a Python program to find the character with the second highest frequency in a given string.

This helps detect secondary trending patterns in user activity.


Input: aaabbbbccddeee

Output: a



Explanation:

b occurs 4 times → highest
e occurs 3 times → second highest

Condition:

Program should work for both uppercase and lowercase letters.
Spaces should be ignored.
If no second highest frequency exists, print:
Second highest repeating character not foun '''


s = input("Enter string: ")

count = {}

for ch in s:
    if ch != " ":
        if ch in count:
            count[ch] = count[ch] + 1
        else:
            count[ch] = 1

max1 = 0

for i in count:
    if count[i] > max1:
        max1 = count[i]

max2 = 0

for i in count:
    if count[i] > max2 and count[i] < max1:
        max2 = count[i]

for i in count:
    if count[i] == max2:
        print(i)
        break
