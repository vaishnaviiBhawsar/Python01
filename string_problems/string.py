'''
1.Find the length of a string.  S = "programming -->11
s=input("enter the string ")
count=0
for i in s:
  count+=1
print(count)
------------------------------------------------------------------------------

3 Concatenate two strings. S1 = "Hello", S2 = "World" "HelloWorld"

s1=input("enter the first string")
s2=input("enter the  second string")
print(s1+s2)
-------------------------------------------------------------------------------
4. Compare two strings (case-sensitive). S1 = "Test", S2 = "test" Not Equal (or non-zero value)
s1="test"
s2="Test"
if s1==s2:
   print("equal")
else:
   print("not equal")
--------------------------------------------------------------------------
5 Compare two strings ignoring case. S1 = "Test", S2 = "test" Equal (or 0)
s1=input("enter the first string").lower()
s2=input("enter the  second string").lower()
if s1==s2:
    print("equal")
else:
    print("not equal")
------------------------------------------------------------------------------
6.Convert a string to uppercase. S = "hello" "HELLO"
s=input("enter string")
result=''
upper=''
for i in s:
   if 'a'<=i<='z':
       upper=ord(i)-32
       result+=chr(upper)
print(result)
-----------------------------------------------------------------------
7 Convert a string to lowercase. S = "HELLO" "hello"

s=input("enter string")
result=''
lower=''
for i in s:
   if 'A'<=i<='Z':
       lower=ord(i)+32
       result+=chr(lower)
print(result)
--------------------------------------------------------------------------------
8 Toggle the case of each character. S = "MiXED" "mIxeD"

s=input("enter string")
result=''
upper=''
lower=''

for i in s:
  if 'A'<=i<='Z':
       lower=ord(i)+32
       result+=chr(lower)
  if 'a'<=i<='z':
       upper=ord(i)-32
       result+=chr(upper)
 
print(result)
---------------------------------------------------------------------------------------
9 Check whether a string is empty. S1 = "", S2 = "A" S1: True, S2: False
s=input("enter string")
f=0

if  i=="":
      f=0
 else:
      f=1
if f==0:
   print("True")
else:
   print("False")
-------------------------------------------------------------------------------------
10 Trim leading, trailing, or extra spaces. S = " hello world " "hello world"


s=input("enter string")
ls=s.split()
result=""
for i in ls:
     if i ==" ":
      continue
     else:
       result+=i+" "
print(result)

--------------------------------------------------------------------------------

11 Get the character at a given index. S = "Python", Index = 2 t 
s=input("string:")
i=int(input("enter index"))
print("index=",i,s[i])
------------------------------------------------------------------------------------
12 Get the Unicode code point of a character at index. S = "A", Index = 0 65
s=input("enter  String:")

for i in range(len(s)):
   code=ord(s[i])
   print(i,code,end=" ")
------------------------------------------------------------------------------------
13 Get the Unicode code point before index. S = "Hello", Index = 1 72 (Unicode for 'H')
s=input("String : ")
index=int(input("index="))

for i in range(1,len(s)+1):
    if i==index:
       code=ord(s[i-1])
       print(index, code,"(unicode for ",str(i),")")
------------------------------------------------------------------------------------
14 Find the first occurrence of a character. S = "banana", Char = 'a' 1 (index)

s=input("enter string")
c=input("enter char")
for i in range(len(s)):
   if s[i]==c:
      print(i,"(index)")
      break
=========================================================================
15 Find the last occurrence of a character. S = "banana", Char = 'a' 5 (index)

s=input("enter string ")
c=input("char")
for i in range(len(s)):
     if s[i]==c:
         prev=i
print(prev,"index")
        
=============================================================================
16 Count total occurrences of a character. S = "programming", Char = 'g' 2

s=input("enter string")
c=input("entr char")
count=0
for i in s:
    if i==c:
      count+=1
print(count)
 ============================================================================
17 Remove occurrences of a character. S = "banana", Char = 'a', Remove All "bnn"
s=input("enter string")
c=input("enter char")
result=''
for i in s:
    if i==c:
       continue
    else:
       result+=i
print(result)
==========================================================================
18 Replace occurrences of a character. S = "apple", Old='p', New='x' "axxle"

s=input("enter string=")
o=input("enter old=")
n=input("enter  new=")
result=''
for i in s:
    if i==o:
       result+=n
    else:
       result+=i
print(result)
=========================================================================
19 Find the highest frequency character. S = "abracadabra" a' 
s=input("enter string")
prev=''
greater=0
for i in range(len(s)):
    count=0
    for j in range(len(s)):
       if  s[j]==s[i]:
         count+=1
    if count>greater:
       greater=count
    else:
       print(s[i])
       break
============================================================================
20 Find the lowest frequency character. S = "aabbcde" c', 'd', 'e' (any one or all)

s=input("enter string")
prev=''
lower=9
for i in range(len(s)):
    count=0
    for j in range(len(s)):
         if s[j]==s[i]:
            count+=1
    if count<lower:
       lower=count

print("lowest frequency characters:")
prev=''
for i in range(len(s)):
    count=0
    for j in range(len(s)):
        if s[j]==s[i]:
            count+=1
    if count==lower and s[i] not in prev:
       prev+=s[i]
       print(s[i],end=" ")
===================================================================================

21 Find the first non-repeating character. S = "aabbcde" c 

s=input("enter string")
f=0
for i in range(len(s)):
    count=0
    for j in range(len(s)):
         if s[i]==s[j]:
            count+=1
            f=1
    if count==1:
       print(s[i])
       break
if f==0:
   print("no non rep found")
===========================================================================
22 Find the last repeating character. S = "abracadabra" r
  
s=input("enter string")
f=0
for i in range(len(s)):
    count=0
    prev=''
    for j in range(len(s)):
         if s[i]==s[j]:
            count+=1
            f=1
    if count==1:
        if s[i] != prev:
            prev=s[i]
        else:
           prev=s[j]            
if f==0:
   print("no non rep found")
else:
   print(prev)

------------
s=input("enter string")
f=0
count=0
prev=''
rep=''
for i in range(len(s)):
   if s[i] in prev:
       rep=s[i]
   else:
       prev+=s[i]
print(rep)
----------------------------------------------------------
23 Print all characters that occur exactly twice. S = "aabbcdee" b', 'e'

s=input("enter the strinng:")
prev=''
for i in s:
    count=0

    for j in s:
        if i==j:
           count+=1
           
    if i not in prev:
  
        if count==2:
            print(i,end=" ")
        prev+=i
         
===================================================================
24 Check if all characters in a string are unique. S1 = "abc", S2 = "abca" S1: True, S2: False

s1=input("enter the string")
prev=''
f=0
for i in s1:
   if i not in prev:
      prev+=i
   else:
      f=1
      break

if f==0:
   print("True")
else:
  print("false")
----------------------------------------------------------------------------
      
25 Count total words in a string. S = "This is a test" 4

s=input("enter a string")
words=s.split()
count=0
for i in range(len(words)):
    count+=1

print(count)

----------------------------------------------------------------------------
26 Find the first occurrence of a word. S = "Test this test", Word = "test" 10 (index)


s = input("enter a string: ")
word = input("enter a word: ")
for i in range(len(s)):
    match=True
    for j in range(len(word)):
         
        if i+j>=len(s) or s[i+j]!=word[j]:
             match =False
    if match :
       print(i)    
       break


========================================================================

#27 Find the last occurrence of a word. S = "Test this test", Word = "test" 15 (index)

s = input("enter a string: ").lower()
word = input("enter a word: ").lower()
last=-1
for i in range(len(s)):
    match=True
    for j in range(len(word)):
         
        if i+j>=len(s) or s[i+j]!=word[j]:
             match =False
       
    if match :
      
       last=i
print(last)
==========================================================================

#28 Count occurrences of a word. S = "word word other word", Word = "word" 3
s=input("enter the string")
word=input("enter the word")
words=s.split()
count=0
for i in range(len(words)):
     if words[i]==word:
        count+=1
print(count)

====================================================================================
#29 Remove occurrences of a word. S = "a test b test c", Word = "test", Remove All "a b c"
s=input("enter the string")
word=input("enter the word")
words=s.split()
result=''
for i in range(len(words)):
     if words[i]==word:
          continue
     else:
          result+=words[i]+" "
print(result)
==================================================================================
#30 Replace a word with another word. S = "old data", Old="old", New="new" "new data"
s=input("string:")
old=input("old :")
new=input("new:")
words=s.split()
result=''
for i in words:
    if i==old:
      result+=" "+new
    else:
       result+=i
print(result)

    
==================================================================================
#32 Count frequency of each word. S = "apple banana apple" apple: 2, banana: 1
s=input("string:")
words=s.split()
prev=""
for i in range(len(words)):
        count=0
        if words[i] not in prev:
          for j in range(len(words)):
             if words[i]==words[j]:
                  count+=1

          
          print(words[i],count)
          prev+=words[i]
==================================================================================
#33 Find the longest word. S = "find the longest word" "longest"
s = input("string: ")

words = s.split()

longest = ""

for i in range(len(words)):

    if len(words[i]) > len(longest):
        longest = words[i]

print(longest)
---------------------------------------------------------------------------------

#34 Find the shortest word. S = "find the shortest word" "the"
s=input("string")
words=s.split()
smallest=words[0]
for i in range(len(words)):
    if len(words[i])<len(smallest):
        smallest=words[i]
print(smallest)
===============================================================================
#35 Find the first palindrome word. S = "this madam is here" "madam"
s=input("strinng:")
words=s.split()
f=0
for i in range(len(words)):
   rev=''
   for j in range(len(words[i])-1,-1,-1):
        rev+=words[i][j]
   if  words[i]==rev:
       print(words[i])
       f=1
       break
if f==0:
   print("no palindrome found")
=============================================================================
#36 Reverse order of words. S = "one two three" "three two one"
s=input("strinng:")
result=''
words=s.split()
f=0
for i in range(len(words)-1,-1,-1):
     result+=words[i]+" "
print(result)
========================================================================
37 Reverse each word. S = "cat dog" "tac god"

s=input("string : ")
words=s.split()

for i in range(len(words)):
    result=''
    for j in range(len(words)-1,-1,-1):
         result+=words[j]+" "
    print(result)
====================================================================== 
#38 Reverse words without split(). S = "a b c" "c b a"
s=input("enter string:")
result=''
for i in range(len(s)-1,-1,-1):
    result+=s[i]+' '
print(result)
    
=========================================================================

#40 Search all occurrences of a word. S = "a b a b", Word='b' 2, 6 (start indices)
s=input("enter string:")
word=input("enter word")
words=s.split()
for i in range(len(s)):
    if s[i]==word:
        print(i,end=" ")
============================================================================================
#41 Check if a string contains a substring (without using built-in method). S1 = "Hello", Sub="ell" TRUE
s=input("enter string")
sub=input("enter substring")
found=False
for i in range(len(s)-len(sub)+1):
     match=True
     for j in range(len(sub)):
         if s[i+j]!=sub[j]:
            match=False
            break
     if match:
        found=True
        break
if found:
   print("TRUE")
else:
   print("FALSE")
=============================================================================================
#42 Check if two strings are equal without equals(). S1 = "abc", S2 = "abc" TRUE
s1=input("enter the string")
s2=input("enter second string")
if len(s1)!=len(s2):
    same=False
else:
     same=True
     for i in range(len(s1)):
          if s1[i]!=s2[i]:
            same=False
            break

if same:
    print(True)
else:
   print("False")

=======================================================================================
#43 Check if two strings are rotations of each other. S1 = "abcde", S2 = "cdeab" TRUE
s1=input("enter the string")
s2=input("enter second string")
if len(s1)!=len(s2):
   print("FAlse")
else:
  same=False
  for i in range(len(s1)):
    rotated=s1[i:] + s1[:i]
    if rotated==s2:
       same=True
       break
  
if same:
   print("True")
else:
   print("false")
==============================================================================================

#44 Check if two strings are anagrams. S1 = "listen", S2 = "silent" TRUE

s1=input("enter the string")
s2=input("enter second string")
if len(s1)!=len(s2):
   print("FAlse")
else:
   same=False

   if sorted(s1)==sorted(s2):
      same=True
   
if same:
  print("TRUE")
else:
   print("FAlse")
===================================================================================================

#45 Check whether a string starts/ends with another string. S = "apple pie", Prefix = "apple", Suffix = "pie" Start: True, End: True
s=input("enter a string")
pre=input("enter a prefix")
suff=input("enter a suffix")
samepre=True
for i in range(len(pre)):
    if s[i]!=pre[i]:
       samepre=False
       break
start=len(s)-len(suff)
sameend=True
for j in range(len(suff)):
    if s[start+j]!=suff[j]:
       sameend=False
if samepre:
   print("true")
else:
   print("False")
if sameend:
   print("True")
else:
   print("False:")

========================================================================================================
46 Check if a substring appears at both the start and end. S = "abcabca", Sub="abca" TRUE
s=input("enter a string")
sub=input("enter a sub")
for i in range(len(s)-len(sub)+1):
    found=False
    for j in range(len(sub)):
        if s[i+j]==sub[j]:
           found=True
if found :
  print("True")
else:
  print("False")
===============================================================================================

=========================================================================================
#47 Check for substring using concatenation trick. S1="CDAB", S2="ABCD" True (S1 is in S2+S2)
s1=input("enter string1")
s2=input("enter string 2")

s=s2+s2
print(s)

for i in s1:
   match=True
   if i not in s:
      match=False
      break

if match:
   print(True)
else:
   print(False)

========================================================================================
48 Remove all vowels. S = "aeiou XYZ" " XYZ"
s=input("enter string")
result=''
for i in s:
    if i in 'aeiou':
        continue
    else:
       result+=i

print(result)
==================================================================================
#49 Replace all consonants with '*' (Example suggests replacing non-vowels). S = "apple" "ap*le" (or similar output depending on implementation)
s=input("enter string")
result=''
for i in s:
    if i in 'bcdfjghjklmnpqrstvwxyz':
        result+="*"
    else:
       result+=i

print(result)
==================================================================================
#50 Remove all digits. S = "a1b2c3" "abc"
s=input("enter string")
result=''
for i in s:
    if '0'<=i<='9':
        continue
    else:
       result+=i

print(result)
=====================================================================================
#51 Extract only digits. S = "a1b2c3" "123"
s=input("enter string")
result=''
for i in s:
    if '0'<=i<='9':
        result+=i

print(result)
================================================================================
#52 Remove all special characters. S = "a!@b#c" "abc"
s=input("enter string").lower()
result=''
for i in s:
    if '0'<=i<='9':
        result+=i
    elif 'a'<=i<='z':
        result+=i
    else:
       continue

print(result)
==================================================================================

#53 Remove punctuation. S = "Hello, world!" "Hello world"
s=input("enter string: ")

result=''

for i in s:
    if ('a' <= i <= 'z') or ('A' <= i <= 'Z') or ('0' <= i <= '9') or i==" ":
        result+=i

print(result)
============================================================================================
#54 Replace duplicate chars with '$'. S = "hello" "he$lo"
s=input("enter string: ")
result=''
prev=''
for i in s:
  if  i in prev:
      result+="$"
      prev+=i
  else:
      result+=i
      prev+=i
print(result)
===========================================================================================
#55 Reverse only vowels. S = "hello" "holle"
s=input("enter string: ")
result=''
vowel=''
for i in s:
   if i in 'aeiou' or i in 'AEIOU':
        vowel+=i

rev=''
for i in range(len(vowel)-1,-1,-1):
    rev+=vowel[i]
k=0
for j in s:
   if j in 'aeiou' or j in 'AEIOU':
      result+=rev[k]
      k+=1
   else:
      result+=j
print(result)
=================================================================================================
#56 Reverse only consonants. S = "apple" "eplpa"
s=input("enter string: ")
result=''
conso=''
for i in s:
   if i in 'bcdfghjklmnpqrstvwxyz':
        conso+=i

rev=''
for i in range(len(conso)-1,-1,-1):
    rev+=conso[i]
k=0
for j in s:
   if j in 'bcdfghjklmnpqrstvwxyz':
      result+=rev[k]
      k+=1
   else:
      result+=j
print(result)
======================================================================================

#57 Merge two strings alternatively. S1 = "ABC", S2 = "def" "AdBeCf"
s1=input("enter 1st string: ")
s2=input("enter 2nd string: ")
result=''

for i in range(len(s1)):
       result+=s1[i]
       result+=s2[i]
print(result)
             
============================================================================================
#58 Rotate characters left by 2 positions. S = "abcde" "cdeab"
s=input("enter the string")
result1=''
result2=''
for i in range(2,len(s)):
    result1+=s[i]
for j in range(0,2):
    result2+=s[j]
print(result1+result2)
==========================================================================================
#59 Rotate characters right by 3 positions. S = "abcde" "cdeab"
s=input("enter the string")
result1=''
result2=''
for i in range(2,len(s)):
    result1+=s[i]
for j in range(0,2):
    result2+=s[j]
print(result1+result2)
===========================================================================================
#60 Append two strings but remove adjacent duplicates. S1="miss", S2="issippi" "misisipi"
s1=input("enter 1st  string")
s2=input("enter 2nd  string")

result=''
prev=''
s=s1+s2
for i in s:
   if i ==prev:
     continue
   else:
     result+=i
     prev=i
print(result)
===================================================================================================

#61 Count total alphabets, digits, and special characters. S = "a1b!c2" Alphabets: 3, Digits: 2, Special: 1
s=input("enter string").lower()
ac=dc=sc=0

for i in s:
    if 'a'<=i<='z':
        ac+=1
    elif '0'<=i<='9':
        dc+=1
    else:
       sc+=1
print("Alphabet :",ac)
print("Digit:",dc)
print("Special",sc)
===============================================================================================================
62 Count vowels and consonants. S = "apple" Vowels: 2, Consonants: 3
s=input("enter string").lower()
vowel=0
conso=0
for i in s:
    if i in 'aeiou':
        vowel+=1
    elif i in 'bcdfghjklmnpqrstvwxyz':
        conso+=1
    else:
        continue
print("Vowel :",vowel)
print("Conso:",conso)
===============================================================================================================
63 Count frequency of each character. S = "aabcc" a: 2, b: 1, c: 2
s=input("enter string")
prev=''
for i in range(len(s)):
    count=0

    for j in range(len(s)):
        if s[i]==s[j]:
            count+=1
    if s[i] not  in prev:
        print(s[i],":",count)
        prev+=s[i]    
=================================================================================================================
64 Count frequency of each vowel. S = "programming" o: 1, a: 1 (e, i, u: 0)

s=input("enter string")
prev=''
for i in range(len(s)):
   count=0
   if s[i] in 'aeiou':

    for j in range(len(s)):
           if s[i]==s[j]:
            count+=1
    if s[i] not  in prev:
          print(s[i],":",count)
          prev+=s[i]  
================================================================================================================== 
=========================================================================================================
65 Count palindromic substrings. S = "aaa" 6 (a, a, a, aa, aa, aaa)
s='aaa'
prev=''
count=0
for i in range(len(s)):
   sub=''
   for j in range(i,len(s)) :
       sub+=s[j]
       rev=''
       for k in range(len(sub)-1,-1,-1):
            rev+=sub[k]
       #print(rev)
       if rev==sub:
           count+=1
print(count)

==========================================================================================================
#66 Count number of sentences in a paragraph. P = "This. Is. Test." 3
s=input("enter string")
count=0
for i in range(len(s)):
     if s[i]=='.':
        count+=1
print(count)
==========================================================================================================
#67 Count how many times a substring appears. S = "abab", Sub = "ab" 2
s=input("enter string")
sub=input("enter string")
count=0
for  i in range(len(s)-len(sub)+1):
     match=1
     for j in range(len(sub)):
         if s[i+j]!=sub[j]:
            match=0
     if match==1:
          count+=1
print(count)
==========================================================================================================
#68 Count the sum of digits present in a string. S = "a1b2c3" 6 (1+2+3)
s=input("enter string")
sum=0
result=0
for i in s:
    if '0'<=i<='9':
      result+=int(i)  
print(result)
==========================================================================================================
#69 Count how many times 'life' appears in a string. S = "life is life" 2
s=input("enter string")
sub=input("enter string")
count=0
for i in range(len(s)-len(sub)+1):
    match=1
    for j in range(len(sub)):
        if s[i+j]!=sub[j]
           match=0
    if match==1:
       count+=1
print(count)
=======================================================================================================
#70 Compare the number of times 'the' and 'is' appear. S = "the cat is on the mat" the: 2, is: 1 (theis)
s=input("enter string")
words=s.split()
Tcount=0
Iscount=0
for i in range(len(words)):
   if words[i]=='the':
      Tcount+=1
   elif words[i]=='is':
      Iscount+=1
   else:
      continue
print("the",Tcount)
print("is",Iscount)

==========================================================================================================
=============================================================================================================

#71 Print all substrings. S = "abc" "a, b, c, ab, bc, abc"


s = input("enter string: ")

for i in range(len(s)):
    sub = ""
    for j in range(i, len(s)):
        sub += s[j]
        print(sub, end=", ")

====================================================================================================
#72 Print all substrings of length n. S = "abc", n = 2 "ab, bc"
s=input("enter the string")
for i in range(len(s)):
      sub=''
      for j in range(i,len(s)):
           sub+=s[j]
           if len(sub)==2:
              print(sub,end=",")
======================================================================================================
#73 Find the longest palindromic substring. S = "babad" "bab" (or "aba")
s = input("enter string: ")
longest=''
for i in range(len(s)):
    sub = ""
  
    for j in range(i, len(s)):
        sub += s[j]
        rev=''
   
        for k in range(len(sub)-1,-1,-1):
            rev+=sub[k]
        if rev==sub:
           if len(sub)>len(longest):
              longest=sub

print(longest, end=" ")
      
==============================================================================================================
#74 Find the longest substring without repeating characters. S = "abcabcbb" "abc"
s = "abcabcbb"
longest = 0
longest_sub = ""
for i in range(len(s)):
    sub = " "
    for j in range(i, len(s)):
        found = False
        for k in range(len(sub)):
            if sub[k] == s[j]:
                found = True
                break
        if found:
            break
        sub += s[j]
        if len(sub) > longest:
            longest = len(sub)
            longest_sub = sub

print(longest_sub)

====================================================================================================================
#75 Find the longest common prefix among strings. Strings = ["flower", "flow", "flight"] "fl"

strings = ["flower", "flow", "flight"]

prefix = strings[0]

for i in range(1, len(strings)):
    temp = ""

    j = 0
    while j < len(prefix) and j < len(strings[i]):
        if prefix[j] == strings[i][j]:
            temp = temp + prefix[j]
        else:
            break
        j += 1

    prefix = temp

print(prefix)
 
==========================================================================================================================
#76 Find the longest common suffix among strings. Strings = ["baking", "making", "taking"] "aking"


strings = ["baking", "making", "taking"]

suffix = strings[0]

for i in range(1, len(strings)):
    temp = ""

    p = len(suffix) - 1
    q = len(strings[i]) - 1

    while p >= 0 and q >= 0:
        if suffix[p] == strings[i][q]:
            temp = suffix[p] + temp
        else:
            break
        p -= 1
        q -= 1

    suffix = temp

print(suffix)

======================================================================================================================
#77 Find the longest substring that appears at both ends. S = "abracadabra" "abra"
s=input("enter the string: ")
longest=""


for i in range(1,len(s)):  
    prefix=s[:i]      
    suffix=s[-i:]     

    if prefix==suffix:
        longest=prefix
print(longest)
---------------------------------------------------------------------------------------------------------------------
#78 Find the longest mirror-image substring at both ends. S = "aabccbaa" "aab"

s='aabccbaa'
longest=''

k=len(s)//2
 
prefix=s[:k]
suffix=s[-k:]
#print(prefix)
rev=prefix[::-1]
#print(suffix)
if rev==suffix:
    longest=prefix

print(longest)
===========================================================================================================================

#79 Divide a string into n equal parts. S = "abcdef", n = 3 "ab", "cd", "ef"
s=input("enter the string")
n=int(input("enter n:"))

res = len(s)//n


for i in range(0,len(s),res):
    print(s[i:i+res])
===================================================================================================================================
#80 Print list items containing all characters of a given word. List = ["apple", "plea"], Word = "pal" "apple", "plea"
s=input("enter the list")
words=s.split()

word=input("enter the words")
match=0

for i in range(len(words)):
    for j in range(len(word)):
      
       if word[j] in words[i]:
           match=1

       print(words[i],end=" ")
       break

if match==0:
   print("not found")


=================================================================================================================================
#82 Create a string from a character array. Char[] = {'h', 'i'} "hi"

char=input("enter characters:").split()
result=''
for i in range(len(char)):
   
   result+=char[i]

print(result)

===========================another way

char=input("enter characters:").split()
print("".join(char))

================================================================================================================================
#83 Create a string from a byte array. Byte[] = {72, 101, 108} (ASCII for H, e, l) "Hel"

char=input("enter byte:").split()
s=""
for i in char:
    s=s+chr(int(i))
print(s)
======================================================================================================================================
#84 Print ASCII value of each character. S = "A" A: 65
s=input("enter string: ")
for i in s:
    asc=ord(i)
    print(asc,end=" ")
========================================================================================================================
#85 Convert string into a char array without built-in functions. S = "test" {'t', 'e', 's', 't'}
s=input("enter the string")
print("{",end='')
for i in range(len(s)):
     print(f"'{s[i]}'",end=',')

print("}",end="")
=========================================================================================================================

#86 Print all permutations of a string without repetition. S = "ab" "ab", "ba"
s = input("enter the string: ")

for i in range(len(s)):
    for j in range(len(s)):
        if i != j:
            print(s[i] + s[j])

===================================================================================================================================


==========================================================================================================================
#87 Print all permutations of a string with repetition. S = "aab" "aab", "aba", "baa"
s = input("enter the string: ")
prev=''
for i in range(len(s)):
    for j in range(len(s)):
        for k in range(len(s)):
            if i != j and j != k and i != k:
               if s[i] + s[j] + s[k] not in prev:
                print(s[i] + s[j] + s[k])
                prev+=s[i] + s[j] + s[k]
        
==================================
from itertools import permutations
s = input("enter the string: ")
seen = []
for p in permutations(s):
    perm = ""

    for ch in p:
        perm += ch

    if perm not in seen:
        print(perm)
        seen.append(perm)
======================================================================================================================= 
89 Remove 'b' and 'ac' from a string. S = "abacbb" "c"

s = input("enter string: ")

result = ""
i = 0

while i < len(s):

    if s[i] == 'b':
        i += 1

    elif i < len(s)-1 and s[i] == 'a' and s[i+1] == 'c':
        i += 2

    else:
        result += s[i]
        i += 1

print(result)


========================================================================================================================
90 Remove adjacent duplicates recursively. S = "azxxzy" "ay"
s=input("enter string")
prev=''
result=''
for i in s:
   if i==prev:
      continue
   else:
      result+=i
      prev=i
if 
for j in result:
     if 
print(result)
====================================================================================================================


91 Check if two strings are interleaving of another string. S1 = "aab", S2 = "axy", S3 = "aaxaby" TRUE
s1=input("enter s1")
s2=input("enter s2")
s3=input("enter s")
s=s1+s2
f=True
for i in s3:
   if s not in s3:
       f=False
       break
if f==True:
   print("True")
else:
   print("false")
==========================================================================================================================
#92 Check if two strings are pq-balanced. S1 = "pqqp", S2 = "qpqp" Example dependent on specific "pq-balanced" definition

s1 = input("enter first string: ")
s2 = input("enter second string: ")

p1 = q1 = 0
p2 = q2 = 0

for ch in s1:
    if ch == 'p':
        p1 += 1
    elif ch == 'q':
        q1 += 1

for ch in s2:
    if ch == 'p':
        p2 += 1
    elif ch == 'q':
        q2 += 1

if p1 == p2 and q1 == q2:
    print("pq-balanced")
else:
    print("not pq-balanced")
        
===========================================================================================================================================
#93 Match strings with wildcard characters ($\*$, ?). Pattern = "a?c", Text = "axcde" TRUE
pattern = input("enter pattern: ")
text = input("enter text: ")

found = False

for i in range(len(text) - len(pattern) + 1):

    match = True

    for j in range(len(pattern)):

        if pattern[j] != '?' and pattern[j] != text[i+j]:
            match = False
            break

    if match:
        found = True
        break

if found:
    print("TRUE")
else:
    print("FALSE")

============================================================================================================================================
#94 Find the smallest window containing all characters of another string. S1 = "ADOBECODEBANC", S2 = "ABC" "BANC"
s1 = input("enter first string: ")
s2 = input("enter second string: ")

smallest = s1 + "x"

for i in range(len(s1)):

    temp = ""

    for j in range(i, len(s1)):

        temp += s1[j]

        found = True

        for ch in s2:
            if ch not in temp:
                found = False
                break

        if found:

            if len(temp) < len(smallest):
                smallest = temp

            break

print(smallest)
===============================================================================================================================================

81 Generate a hash code or UUID. S = "test" Hash: 3556498 (Example hash code)

import uuid

while True:
    print("""
=================================
HASH CODE / UUID GENERATOR
=================================
1. Generate Hash Code
2. Generate UUID
3. Exit
""")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        s = input("Enter a string: ")
        print("Hash Code:", hash(s))

    elif ch == 2:
        print("UUID:", uuid.uuid4())

    elif ch == 3:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
==================================================================

#88 Rearrange a string so that identical characters are at least d distance apart. S = "aaabc", d = 2 "abaca" 

s = input("Enter string: ")
d = int(input("Enter distance: "))

result = ""

while len(s) > 0:

    ch = s[0]
    result += ch

    temp = ""

    count = 0
    for i in s:
        if i == ch and count == 0:
            count += 1
        else:
            temp += i

    s = temp

print("Rearranged String:", result)
============================================================
#90 Remove adjacent duplicates recursively. S = "azxxzy" "ay"

s = input("Enter string: ")

while True:
    res = ""
    i = 0
    changed = False

    while i < len(s):
        if i < len(s) - 1 and s[i] == s[i + 1]:
            ch = s[i]
            changed = True

            while i < len(s) and s[i] == ch:
                i += 1
        else:
            res += s[i]
            i += 1

    s = res

    if not changed:
        break

print(s)
==============================


#91 Check if two strings are interleaving of another string. S1 = "aab", S2 = "axy", S3 = "aaxaby" TRUE
s1=input("enter s1: ")
s2=input("enter s2: ")
s3=input("enter s3: ")

if len(s1)+len(s2)!=len(s3):
    print("False")

else:

    i=j=k=0

    while k<len(s3):

        if i<len(s1) and s1[i]==s3[k]:
            i+=1

        elif j<len(s2) and s2[j]==s3[k]:
            j+=1

        else:
            break

        k+=1

    if i==len(s1) and j==len(s2) and k==len(s3):
        print("True")

    else:
        print("False")
======================================

==========================================================================================================================
#92 Check if two strings are pq-balanced. S1 = "pqqp", S2 = "qpqp" Example dependent on specific "pq-balanced" definition

s1 = input("enter first string: ")
s2 = input("enter second string: ")

p1 = q1 = 0
p2 = q2 = 0

for ch in s1:
    if ch == 'p':
        p1 += 1
    elif ch == 'q':
        q1 += 1

for ch in s2:
    if ch == 'p':
        p2 += 1
    elif ch == 'q':
        q2 += 1

if p1 == p2 and q1 == q2:
    print("pq-balanced")
else:
    print("not pq-balanced")
===================================
===================================================================

#93 Match strings with wildcard characters ($\*$, ?). Pattern = "a?c", Text = "axcde" TRUE
p=input("enter pattern")
t=input("enter text")
i=0
j=0
f=True
while i<len(p) and j<len(t):
     if p[i]==t[j] or p[i]=='?':
         i+=1
         j+=1
     elif p[i]=='*':
         if p[i]==len(p)-1:
            j=len(t)
     else:
       f=False    
       break
if i==len(p) and j==len(t) and f:
    print(True)
else:
   print(False)
==========================================



#94 Find the smallest window containing all characters of another string. S1 = "ADOBECODEBANC", S2 = "ABC" "BANC"

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

min_window = ""

for i in range(len(s1)):
    for j in range(i, len(s1)):
        sub = s1[i:j+1]

        found = True

        for ch in s2:
            if ch not in sub:
                found = False
                break

        if found:
            if min_window == "" or len(sub) < len(min_window):
                min_window = sub

print("Smallest Window:", min_window)
====================================================
#95 Find the second most frequent character. S = "aabbccdde" c' or 'd'

s=input("enter string")
visited=''
max1=0
max2=0
char1=''
char2=''
for i in range(len(s)):
   
     if s[i] not in visited:
       count=0

       for j in range(len(s)):
          if s[i]==s[j]:
              count+=1
       visited+=s[i]

       if count>max1:
              max2=max1
              char2=char1 
              
              max1=count
              char1=s[i]  
       elif count>=max2 and s[i]!=max1:
            max2=count
            char2=s[i]

print("Second most frequent character:",char2)
              =========================================
#95 Find the second most frequent character. S = "aabbccdde" c' or 'd'

s=input("enter string")
visited=''
max1=0
max2=0
char1=''
char2=''
for i in range(len(s)):
   
     if s[i] not in visited:
       count=0

       for j in range(len(s)):
          if s[i]==s[j]:
              count+=1
       visited+=s[i]

       if count>max1:
              max2=max1
              char2=char1 
              
              max1=count
              char1=s[i]  
       elif count>=max2 and s[i]!=max1:
            max2=count
            char2=s[i]

print("Second most frequent character:",char2)
 ----------------------------------------------------

#96 Find the second most frequent word. S = "a b a c b" c'

s = input("Enter string: ")

words = s.split()

unique = []
counts = []

for i in words:
    if i not in unique:
        unique.append(i)

for i in unique:
    count = 0
    for j in words:
        if i == j:
            count += 1
    counts.append(count)

first = max(counts)

second = -1
for i in counts:
    if i < first and i > second:
        second = i

if second == -1:
    print("No second most frequent word")
else:
    for i in range(len(unique)):
        if counts[i] == second:
            print("Second most frequent word:", unique[i])
            break
-----------------------------------

#97 Check if two given strings appear at the end of each other (ignoring case). S1 = "abc", S2 = "Xabc" TRUE
s1 = input("Enter first string: ").lower()
s2 = input("Enter second string: ").lower()

if len(s1) > len(s2):
    small = s2
    large = s1
else:
    small = s1
    large = s2

end = ""

for i in range(len(large) - len(small), len(large)):
    end += large[i]

if end == small:
    print("TRUE")
else:
    print("FALSE")
---------------------------------------
#98 Check if the first 'z' is immediately followed by another 'z'. S1 = "zzyy", S2 = "zyzz" S1: True, S2: False

s1=input("enter the string")
s2=input("enter the string")

f1=False
if s1[0]=='z' and s1[0+1]=='z':
        f1=True

if f1==True:
   print("True")
else:
   print("False")



f2=False
if s2[0]=='z' and s2[0+1]=='z':
        f2=True

if f2==True:
   print("True")
else:
   print("False")
-------------------------------
#99 Check if a 'z' is happy (surrounded by same chars). S = "azzb" FALSE

s=input("enter the string")

f=False
for i in range(len(s)):

  if s[i]=='z' and s[i-1]=='z' and s[i+1]=='z' :
       f=True
  
if f:
  print("True")
else:
  print("False")
--------------------------------------
#100 Return true if string contains 'abc' not followed by '.'. S1 = "abcx", S2 = "abc." S1: True, S2: False
s1=input("enter the string1")
s2=input("enter the string2")

if 'abc' in s1:
       
     if s1[-1]==".":
        print("s1:False")
     else:
        print("s1:True")
if 'abc' in s2:
     if s2[-1]==".":
        print("s2:False")
     else:
        print("s2:True")
---------------------------------------

#101 Check if a string is a valid palindrome ignoring spaces and punctuation. S = "A man, a plan, a canal: Panama" TRUE

s = input("Enter string: ").lower()

orig = ""

for i in s:
    if i >= 'a' and i <= 'z':
        orig += i

rev = ""

for i in range(len(orig) - 1, -1, -1):
    rev += orig[i]

if orig == rev:
    print("True")
else:
    print("False")
-------------------------------------------------------
#102 Reverse a string using recursion. S = "abc" "cba"

s = input("Enter string: ")

rev = ""

for i in range(len(s) - 1#103 Check if a string contains balanced parentheses. S = "((()))" TRUE

s = input("Enter string: ")

count = 0
balanced = True

for i in s:

    if i == '(':
        count += 1

    elif i == ')':
        count -= 1

    if count < 0:
        balanced = False
        break

if count == 0 and balanced:
    print("TRUE")
else:
    print("FALSE"), -1, -1):
    rev += s[i]

print(rev)
=========================================

#104 Check if a string contains balanced brackets of all types ((), {}, []). S = "{[()]}" TRUE

s = input("Enter string: ")

stack = []
balanced = True

for ch in s:
    if ch in "({[":
        stack.append(ch)

    elif ch in ")}]":
        if len(stack) == 0:
            balanced = False
            break

        top = stack.pop()

        if (ch == ')' and top != '(') or \
           (ch == '}' and top != '{') or \
           (ch == ']' and top != '['):
            balanced = False
            break

if len(stack) != 0:
    balanced = False

if balanced:
    print("TRUE")
else:
    print("FALSE")
=========================================

#105 Find the longest valid parentheses substring. S = "()(())" 6

s = input("Enter parentheses string: ")

stack = [-1]
max_len = 0

for i in range(len(s)):

    if s[i] == '(':
        stack.append(i)

    else:
        stack.pop()

        if len(stack) == 0:
            stack.append(i)
        else:
            length = i - stack[-1]

            if length > max_len:
                max_len = length

print(max_len)

=========================================

#106 Generate all subsequences of a string. S = "ab" "", "a", "b", "ab"

s = input("Enter string: ")

print('""')

for i in range(len(s)):
    print(s[i])

for i in range(len(s)):
    sub = s[i]
    for j in range(i + 1, len(s)):
        sub += s[j]
        print(sub)

=========================================

#107 Check if a string is a pangram (contains every letter). S = "The quick brown fox jumps over the lazy dog" TRUE
 
s = input("enter string: ").lower()

alphabet = "abcdefghijklmnopqrstuvwxyz"

f = True

for ch in alphabet:

    if ch not in s:
        f = False
        break

if f:
    print("TRUE")
else:
    print("FALSE")

=========================================

#108 Check if a string is an isogram (no repeating letters). S = "ambidextrous" TRUE
s=input("enter the string")
prev=''
f=False
for i in s:
    if i not in prev:
        f=True

if f:
  print("True")
else:
  print("False")

=========================================

#109 Find the lexicographically smallest substring of length k. S = "banana", k = 3 "ana"


s = input("Enter string: ")
k = int(input("Enter k: "))

smallest = ""

for i in range(len(s) - k + 1):

    sub = ""

    for j in range(i, i + k):
        sub += s[j]

    if smallest == "" or sub < smallest:
        smallest = sub

print(smallest) '''

#=========================================

#110 Find the lexicographically largest substring of length k. S = "banana", k = 3 "nan"

s = input("Enter string: ")
k = int(input("Enter k: "))

largest = ""

for i in range(len(s) - k + 1):

    sub = ""

    for j in range(i, i + k):
        sub += s[j]

    if largest == "" or sub > largest:
        largest = sub

print(largest)

#=========================================
#111 Check if a string can be rearranged into a palindrome. S = "aabbc" TRUE

s = input("Enter string: ")

checked = ""
odd = 0

for i in s:

    if i not in checked:

        count = 0

        for j in s:
            if i == j:
                count += 1

        if count % 2 != 0:
            odd += 1

        checked += i

if odd <= 1:
    print("TRUE")
else:
    print("FALSE")

#=========================================
#113 Find the minimum number of insertions to make a string palindrome. S = "aebcbda" 2 (insert 'd', 'e' → "adebcbeda")

s = input("Enter string: ")

i = 0
j = len(s) - 1
count = 0

while i < j:
    if s[i] == s[j]:
        i += 1
        j -= 1
    else:
        count += 1
        i += 1
#=========================================

#114 Check if one string is a subsequence of another. S1 = "ace", S2 = "abcde" TRUE

s1 = input("Enter S1: ")
s2 = input("Enter S2: ")

i = 0
j = 0

while i < len(s1) and j < len(s2):
    if s1[i] == s2[j]:
        i += 1
    j += 1

if i == len(s1):
    print("TRUE")
else:
    print("FALSE")
#=========================================

#115 Find the edit distance (Levenshtein distance) between two strings. S1 = "kitten", S2 = "sitting" 3
s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

i = 0
j = 0
count = 0

while i < len(s1) and j < len(s2):
    if s1[i] == s2[j]:
        i += 1
        j += 1
    else:
        count += 1

        # try all 3 possibilities in simple way
        if len(s1) > len(s2):
            i += 1   # delete
        elif len(s1) < len(s2):
            j += 1   # insert
        else:
            i += 1
            j += 1  # replace

# remaining characters
count += (len(s1) - i) + (len(s2) - j)
print(count)

#=========================================

#116 Check if a string is a valid shuffle of two other strings. S1 = "xy", S2 = "12", S3 = "x1y2" TRUE

s1 = input("Enter S1: ")
s2 = input("Enter S2: ")
s3 = input("Enter S3: ")

i = j = 0
valid = True

if len(s3) != len(s1) + len(s2):
    valid = False
else:
    for k in s3:
        if i < len(s1) and k == s1[i]:
            i += 1
        elif j < len(s2) and k == s2[j]:
            j += 1
        else:
            valid = False
            break

if valid and i == len(s1) and j == len(s2):
    print("TRUE")
else:
    print("FALSE")

#======================================
#117 Check if a string contains duplicate substrings. S = "ababa" True (e.g., "aba")

s = input("Enter string: ")

found = False

for i in range(len(s)):
    for j in range(i + 1, len(s)):
        sub = s[i:j]

        if sub != "" and s.count(sub) > 1: #Checks how many times the substring appears in the string
            found = True
            break

    if found:
        break

if found:
    print("TRUE")
else:
    print("FALSE")
#========================

#118 Find the longest repeated substring. S = "banana" "ana"

s = input("Enter string: ")

longest = ""

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        sub = s[i:j]

        if s.count(sub) > 1 and len(sub) > len(longest):
            longest = sub

print(longest)

#==================
#119 Find the smallest substring containing all vowels. S = "aeiouy" "aeiou"

s = input("Enter string: ")

vowels = "aeiou"
smallest = ""

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        sub = s[i:j]

        ok = True
        for v in vowels:
            if v not in sub:
                ok = False
                break

        if ok:
            if smallest == "" or len(sub) < len(smallest):
                smallest = sub

print(smallest)
#==============
#120 Find the longest substring containing only vowels. S = "abaeiouy" "aeiou"


s = input("Enter string: ")

vowels = "aeiou"
longest = ""

for i in range(len(s)):
    sub = ""
    for j in range(i, len(s)):
        if s[j] in vowels:
            sub += s[j]
            if len(sub) > len(longest):
                longest = sub
        else:
            break

print(longest)
#===============

#121 Check if a string contains only binary digits (0/1). S1 = "1010", S2 = "102" S1: True, S2: False


s = input("Enter string: ")

valid = True

for ch in s:
    if ch != '0' and ch != '1':
        valid = False
        break

if valid:
    print("True")
else:
    print("False")

#======================
#122 Convert a binary string to decimal. S = "101" 5

s = input("Enter binary string: ")

decimal = 0
power = 0

for i in range(len(s) - 1, -1, -1):
    decimal += int(s[i]) * (2 ** power)
    power += 1

print("Decimal =", decimal)
#======================

#123 Convert a decimal number to binary string. N = 5 "101"

n = int(input("Enter decimal number: "))

binary = ""

while n > 0:
    rem = n % 2
    binary = str(rem) + binary
    n = n // 2

print(binary)
#======================
#124 Find the longest common subsequence of two strings. S1 = "AGGTAB", S2 = "GXTXAYB" "GTAB"

s1 = input("Enter S1: ")
s2 = input("Enter S2: ")

i = 0
j = 0
result = ""

while i < len(s1) and j < len(s2):
    if s1[i] == s2[j]:
        result += s1[i]
        i += 1
        j += 1
    else:
        j += 1

print(result) 
#======================
#125 Find the shortest common supersequence of two strings. S1 = "AGGTAB", S2 = " " "AGGXTXAYB"

s1 = input("Enter S1: ")
s2 = input("Enter S2: ")

i = j = 0
result = ""

while i < len(s1) and j < len(s2):
    if s1[i] == s2[j]:
        result += s1[i]
        i += 1
        j += 1
    else:
        result += s1[i]
        i += 1

# add remaining characters
while i < len(s1):
    result += s1[i]
    i += 1

while j < len(s2):
    result += s2[j]
    j += 1

print(result)
#======================
#126 Print all anagrams of a string. S = "cat" "cat, cta, act, atc, tca, tac"


s = input("Enter string: ")

a = list(s)
n = len(a)

for i in range(n):
    for j in range(n):
        for k in range(n):
            if i != j and j != k and i != k:
                print(a[i] + a[j] + a[k])

#======================
#127 Group words that are anagrams from an array of strings. Arr = ["eat", "tea", "tan", "ate", "nat"] [["eat", "tea", "ate"], ["tan", "nat"]]

arr = ["eat", "tea", "tan", "ate", "nat"]

visited = [False] * len(arr) #[False, False, False, False, False]

for i in range(len(arr)):
    if visited[i] == False:

        print("[", end="")
        print('"' + arr[i] + '"', end="")
        visited[i] = True

        for j in range(i + 1, len(arr)):
            if sorted(arr[i]) == sorted(arr[j]):
                print(', "' + arr[j] + '"', end="")
                visited[j] = True

        print("]")

#======================
#128 Check if a string follows a given pattern. Pattern = "abba", S = "dog cat cat dog" TRUE

pattern = input("Enter pattern: ")
s = input("Enter string: ")

words = s.split()


if len(pattern) != len(words):
    print("FALSE")
else:
    p = ""
    w = ""
    valid = True

    for i in range(len(pattern)):
        found = False

        for j in range(len(p)):
            if p[j] == pattern[i]:
                found = True

                if w[j] != words[i]:
                    valid = False

        if not found:
            for k in range(len(w)):
                if w[k] == words[i]:
                    valid = False

            p += pattern[i]
            w += words[i]

    if valid:
        print("TRUE")
    else:
        print("FALSE")
#======================
#129 Find the smallest window containing all distinct characters. S = "aabcbde" "abcbde"

s = input("Enter string: ")

# Count distinct characters
distinct = ""

for ch in s:
    if ch not in distinct:
        distinct += ch

required = len(distinct)    

smallest = s

for i in range(len(s)):
    chars = ""

    for j in range(i, len(s)):
        if s[j] not in chars:
            chars += s[j]

        if len(chars) == required:
            window = s[i:j+1]

            if len(window) < len(smallest):
                smallest = window

            break

print(smallest)
#======================
#130 Find the maximum occurring word. S = "a b a c a"  Output:a

s = input("Enter string: ")

words = s.split()

unique = []

for i in words:
    if i not in unique:
        unique.append(i)
    
max_count = 0
max_word = "" 

for i in unique:
    count = 0

    for j in words:
        if i == j:
            count += 1

    if count > max_count:
        max_count = count
        max_word = i

print("Maximum occurring word:", max_word)


for i in unique:
    for j in words:
        if i == j:
            count+=1
    
    if count > max_count:
        max_count = count
        max_word = i
#======================
#131 Check if a string is a valid email address. S = "test@example.com" TRUE
s = input("Enter email: ")

if '@' in s and '.' in s:
    
    at = s.index('@')
    
    if at > 0 and at < len(s)-1 and '.' in s[at+1:]:
        print("True")
    else:
        print("False")

else:
    print("False")

#======================

#132 Check if a string is a valid IP address. S = "192.168.1.1" TRUE
s = input("Enter IP Address: ")

parts = s.split('.')

valid = True

if len(parts) != 4:
    valid = False
else:
    for part in parts:
        if not part.isdigit():
            valid = False
            break

        num = int(part)

        if num < 0 or num > 255:
            valid = False
            break

if valid:
    print("TRUE")
else:
    print("FALSE")
#======================

#133 Convert a Roman numeral string to integer. S = "XIV" 14


s = "XIV"

total = 0

for i in range(len(s)):
    
    if s[i] == 'I':
        value = 1
    elif s[i] == 'V':
        value = 5
    elif s[i] == 'X':
        value = 10
    elif s[i] == 'L':
        value = 50
    elif s[i] == 'C':
        value = 100
    elif s[i] == 'D':
        value = 500
    else:
        value = 1000

    if i < len(s) - 1:

        if s[i+1] == 'I':
            next_value = 1
        elif s[i+1] == 'V':
            next_value = 5
        elif s[i+1] == 'X':
            next_value = 10
        elif s[i+1] == 'L':
            next_value = 50
        elif s[i+1] == 'C':
            next_value = 100
        elif s[i+1] == 'D':
            next_value = 500
        else:
            next_value = 1000

        if value < next_value:
            total -= value
        else:
            total += value
    else:
        total += value

print(total)

#======================
#134 Convert an integer to Roman numeral string. N = 14 "XIV"


n = 14

roman = ""

while n >= 1000:
    roman += "M"
    n -= 1000

if n >= 900:
    roman += "CM"
    n -= 900

if n >= 500:
    roman += "D"
    n -= 500

if n >= 400:
    roman += "CD"
    n -= 400

while n >= 100:
    roman += "C"
    n -= 100

if n >= 90:
    roman += "XC"
    n -= 90

if n >= 50:
    roman += "L"
    n -= 50

if n >= 40:
    roman += "XL"
    n -= 40

while n >= 10:
    roman += "X"
    n -= 10

if n >= 9:
    roman += "IX"
    n -= 9

if n >= 5:
    roman += "V"
    n -= 5

if n >= 4:
    roman += "IV"
    n -= 4

while n >= 1:
    roman += "I"
    n -= 1

print(roman)
#======================
#135 Check if two strings differ by exactly one character. S1 = "pale", S2 = "ple" False (differs by insertion/deletion)


s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if len(s1) != len(s2):
    print("FALSE")
else:
    count = 0

    for i in range(len(s1)):
        if s1[i] != s2[i]:
            count += 1

    if count == 1:
        print("TRUE")
    else:
        print("FALSE")
#======================

#136 Check if two strings are one edit distance apart. S1 = "pale", S2 = "ple" TRUE


s1 = input("Enter S1: ")
s2 = input("Enter S2: ")

i = j = 0
count = 0

while i < len(s1) and j < len(s2):
    if s1[i] == s2[j]:
        i += 1
        j += 1
    else:
        count += 1

        if len(s1) > len(s2):
            i += 1
        elif len(s1) < len(s2):
            j += 1
        else:
            i += 1
            j += 1

# add remaining characters
count += (len(s1) - i) + (len(s2) - j)

if count == 1:
    print("TRUE")
else:
    print("FALSE")

#======================

#137 Find the length of the longest substring with at most k distinct characters. S = "eceba", k = 2 3 ("ece")

s = "eceba"
k = 2

max_len = 0

for i in range(len(s)):

    distinct = ""

    for j in range(i, len(s)):

        if s[j] not in distinct:
            distinct += s[j]

        if len(distinct) > k:
            break

        curr_len = j - i + 1

        if curr_len > max_len:
            max_len = curr_len

print(max_len)


#======================

#138 Find all palindromic partitions of a string. S = "aab" ["a", "a", "b"], ["aa", "b"]

s = "aab"

result = []
stack = [(0, [])]

while stack:

    start, current = stack.pop()

    if start == len(s):
        result.append(current)
        continue

    for end in range(len(s), start, -1):

        part = s[start:end]

        if part == part[::-1]:
            stack.append((end, current + [part]))

print(result)

#======================
#139 Check if a string can be segmented into valid dictionary words. S = "applepenapple", Dict = ["apple", "pen"] TRUE


s = input("Enter string: ")
words = ["apple", "pen"]

i = 0
valid = True

while i < len(s):
    found = False

    for w in words:
        if s[i:i+len(w)] == w:
            i += len(w)
            found = True
            break

    if not found:
        valid = False
        break

if i == len(s) and valid:
    print("TRUE")
else:
    print("FALSE")


#======================

#140 Implement KMP algorithm for substring search. Text = "abcxabc", Pattern = "abc" 0, 4 (indices)
pattern = "abc"

lps = [0] * len(pattern)

length = 0
i = 1

while i < len(pattern):

    if pattern[i] == pattern[length]:
        length += 1
        lps[i] = length
        i += 1

    else:
        if length != 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1

print(lps)

#======================

#141 Implement Rabin-Karp algorithm for substring search. Text = "abcxabc", Pattern = "abc" 0, 4 (indices)

text = "abcxabc"
pattern = "abc"

m = len(pattern)
n = len(text)

for i in range(n - m + 1):

    pattern_hash = 0
    window_hash = 0

    for j in range(m):
        pattern_hash += ord(pattern[j])
        window_hash += ord(text[i + j])

    if pattern_hash == window_hash:

        match = True

        for j in range(m):
            if pattern[j] != text[i + j]:
                match = False
                break

        if match:
            print(i)

#======================

#142 Implement Z algorithm for substring search. Text = "aabaaab", Pattern = "aab" 0, 4 (indices)

text = "aabaaab"
pattern = "aab"

s = pattern + "$" + text

n = len(s)
z = [0] * n

l = 0
r = 0

for i in range(1, n):

    if i <= r:
        z[i] = min(r - i + 1, z[i - l])

    while i + z[i] < n and s[z[i]] == s[i + z[i]]:
        z[i] += 1

    if i + z[i] - 1 > r:
        l = i
        r = i + z[i] - 1

for i in range(n):
    if z[i] == len(pattern):
        print(i - len(pattern) - 1)

#======================

#143 Check if a string is valid JSON format (basic check). S = '{\text{"key"}: \text{"value"}}' TRUE

s = '{"key":"value"}'

valid = True

if s[0] != '{' or s[-1] != '}':
    valid = False

if ':' not in s:
    valid = False

if s.count('"') < 4:
    valid = False

if valid:
    print("TRUE")
else:
    print("FALSE")

#======================

#145 Remove HTML tags from a string. S = "<h1>Title</h1>" "Title"

s = input("Enter string: ")

result = ""
inside_tag = False

for ch in s:

    if ch == '<':
        inside_tag = True

    elif ch == '>':
        inside_tag = False

    elif not inside_tag:
        result += ch

print(result)

#======================

#146 Compress a string using run-length encoding. S = "aaabbc" "a3b2c1"

s = input("Enter string: ")

result = ""
count = 1

for i in range(len(s) - 1):

    if s[i] == s[i + 1]:
        count += 1
    
    else:
        result += s[i] + str(count)
        count = 1
    
result += s[-1] + str(count)

print(result) 

#======================

#147 Decompress a run-length encoded string. S = "a3b2c1" "aaabbc"

s = input("Enter string: ")

result = ""

for i in range(0, len(s), 2):
    ch = s[i]
    count = int(s[i + 1])

    result += ch * count

print(result) 

#======================

#148 Find the first recurring substring of length k. S = "abcab", k = 2 "ab"


s = input("Enter string: ")
k = int(input("Enter k: "))

for i in range(len(s) - k + 1):
    sub = s[i:i+k]

    if s.count(sub) > 1:
        print(sub)
        break
else:
    print("No recurring substring")


#======================

#150 Find the lexicographically next permutation of a string. S = "abc" "acb"
'''
s = input("Enter string")

arr = list(s)

i = len(arr)-2

while i>=0 and arr[i] >= arr[i+1]:
    i-=1

if i == -1:
    print("no permutaion")

else:

    j = len(arr)-1

    while arr[j]<= arr[i]:
        j-=1

    arr[j],arr[i]= arr[i],arr[j]

    arr[i+1:] = reversed(arr[i+1:])

    print("Next Permutation","".join(arr)) '''

#======================

#149 Check if two strings are scrambled versions of each other. S1 = "great", S2 = "rgeat" TRUE

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if len(s1) != len(s2):
    print("False")

else:
    if sorted(s1) == sorted(s2):
        print("True")
    else:
        print("False")

#======================

#150 Find the lexicographically next permutation of a string. S = "abc" "acb"

s = input("Enter string")

arr = list(s)

i = len(arr)-2

while i>=0 and arr[i] >= arr[i+1]:
    i-=1

if i == -1:
    print("no permutaion")

else:

    j = len(arr)-1

    while arr[j]<= arr[i]:
        j-=1

    arr[j],arr[i]= arr[i],arr[j]

    arr[i+1:] = reversed(arr[i+1:])

    print("Next Permutation","".join(arr))

#======================

'''151 Find the lexicographically previous permutation of a string. S = "acb" "abc"'''

s = input("Enter string: ")

arr = list(s)

i = len(arr) - 2

while i >= 0 and arr[i] <= arr[i + 1]:
    i -= 1

if i == -1:
    print("No previous permutation")
else:
    j = len(arr) - 1 

    while arr[j] >= arr[i]:
        j -= 1

    arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1:] = reversed(arr[i + 1:])

    print("Previous Permutation =", "".join(arr))

'''