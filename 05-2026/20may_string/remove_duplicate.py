'''
7. Remove Duplicate Words from a String

Voice Assistant Noise Correction System

A voice assistant records spoken commands from users.

Due to microphone disturbance and network lag, some words are repeated multiple times.

The company wants a Python program that removes duplicate words while maintaining the original order.

``
Input: hello hello how are are you


Output: hello how are you '''



s = input("Enter sentence: ")

words = s.split()

result = ""

i = 0

while i < len(words):

    if words[i] not in result.split():
        result = result + words[i] + " "

    i = i + 1

s = result.strip()

print(s)