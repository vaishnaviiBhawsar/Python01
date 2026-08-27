#8 Toggle the case of each character. S = "MiXED" "mIxeD"
'''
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
 
print(result)'''

#---------------------------------------------------------------------------------------
'''9 Check whether a string is empty. S1 = "", S2 = "A" S1: True, S2: False

s=input("enter string")

if s == "":
   print("True")

else:
   print("False")'''

#-------------------------------------------------------------------------------------
'''10 Trim leading, trailing, or extra spaces. S = " hello world " "hello world"

s = input("enter string: ")

ls = s.split()
result = ""

for i in ls:
       result += i + " "

print(result.strip())

#=================================
s = input("Enter string: ")
" ".join(s.split())
'''
#--------------------------------------------------------------------------------
'''
11 Get the character at a given index. S = "Python", Index = 2 t 
s=input("string:")
i=int(input("enter index"))
print("index=",i,s[i])'''

#------------------------------------------------------------------------------------
'''12 Get the Unicode code point of a character at index. S = "A", Index = 0 65

s=input("enter  String:")

for i in range(len(s)):
   code=ord(s[i])
   print(i,code,end=" ")'''
#------------------------------------------------------------------------------------
'''13 Get the Unicode code point before index. S = "Hello", Index = 1 72 (Unicode for 'H')

s=input("enter string: ")
index = int(input("Enter index: "))
for i in range(1,len(s)+1):
    if i == index:
        code = ord(s[i-1])
        print(index,code,"(unicode for ",str(s[i-1]),")")'''
#------------------------------------------------------------------------------------
'''14 Find the first occurrence of a character. S = "banana", Char = 'a' 1 (index)

s=input("enter string")
c=input("enter char")
for i in range(len(s)):
   if s[i]==c:
        print("char = ",char,i,"(index)")
        break  
========================================================================='''
'''15 Find the last occurrence of a character. S = "banana", Char = 'a' 5 (index)

s=input("enter string ")
c=input("char")
for i in range(len(s)):
     if s[i]==c:
         prev=i
print("char = ",c,prev,"index")
        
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
result = "
greater = 0
count = s.count(i)
    if count > greater:
       greater = count
       result = i
    elif count == greater and  i not in result:
        result+=i

print("Highest frequency:", result)  
       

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
========
s=input("enter string")

lowest = 9
result = ""
for i in s:
    count = s.count(i)

    if count < lowest:
        lowest  = count
        result = i
    elif count == lowest and i not in result:
        result+=i

print("Lowest frequency:", result)
===================================================================================

21 Find the first non-repeating character. S = "aabbcde" c 

s = input("enter string")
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

for i in range(len(s)-1,-1,-1):
    count = 0

    for j in range(len(s)):
    if s[i] == s[j]:
        count += 1
    
    if count > 1:
        print(s)[i]
        break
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

=============
s=input("enter a string")
words=s.split()
print(len(words))

----------------------------------------------------------------------------
26 Find the first occurrence of a word. S = "Test this test", Word = "test" 10 (index)


s = input("enter a string: ")
word = input("enter a word: ")
for i in range(len(s)):
    if s[i:i+len(word)] == word:
        print(i)
        break    

========================================================================'''

#27 Find the last occurrence of a word. S = "Test this test test", Word = "test" 15 (index)
'''
s = input("enter a string: ")
word = input("enter a word: ")

for i in range(len(s) - len(word),-1,-1):
    if s[i:i+len(word)] == word:
        print(i)
        break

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
          
          print(words[i],':',count)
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
#---------

s = input("string:")
words = s.split()
for word in words:
    if word == word[::-1]:
        print(word)
        break
else:
    print("no palindrome found")

=============================================================================
#36 Reverse order of words. S = "one two three" "three two one"
s=input("string:")
result=''
words=s.split()

for i in range(len(words)-1,-1,-1):
     result+=words[i]+" "
print(result)
========================================================================
37 Reverse each word. S = "cat dog" "tac god"

s=input("string : ")
words=s.split()

for word in words:
print(word[::-1],end=" " )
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
#============
s = input("Enter string: ")
word = input("Enter word: ")

for i in range(len(s) - len(word) + 1):
    if s[i:i + len(word)] == word:
        print(i, end=" ")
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
   print("false")'''

#------------
'''s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if len(s1) == len(s2) and s2 in s1 + s1:
    print("True")
else:
    print("False")'''
'''==============================================================================================

#44 Check if two strings are anagrams. S1 = "listen", S2 = "silent" TRUE

s1=input("enter the string")
s2=input("enter second string")

if len(s1)!=len(s2):
   print("False")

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

=========================================================================================
#47 Check for substring using concatenation trick. S1="CDAB", S2="ABCD" True (S1 is in S2+S2)

s1=input("enter 1st string")
s2=input("enter 2nd string")
s3=s1+s2
if s1 in s3:
    print("True")
else:
    print("False")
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
================================================================================================================='''
'''64 Count frequency of each vowel. S = "programming" o: 1, a: 1 (e, i, u: 0)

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
s=input("enter string")
prev=''
count=0
for i in range(len(s)):
    
    for j in range(len(s)):
       sub=s[i] + s[j]
       rev=''
       for k in range(len(sub)-1,-1,-1):
           rev+=sub[k]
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
s = input("enter string: ")

longest = ""
for i in range(len(s)):
    sub = ""
    for j in range(i, len(s)):
        if s[j] in sub:
            break
        
        sub += s[j]
        
        if len(sub) > len(longest):
            longest = sub

print("Longest unique substring:", longest)
====================================================================================================================
#75 Find the longest common prefix among strings.
# Strings = ["flower", "flow", "flight"] "fl"

s = input("enter string: ").split()

prefix = ""

for i in range(len(s[0])):
     ch=s[0][i]
     for j in s[1:]:
         if i>=len(j) or ch!=j[i]:
            print(prefix)lc  
            exit()
     prefix+=ch
 
==========================================================================================================================
#76 Find the longest common suffix among strings. Strings = ["baking", "making", "taking"] "aking"

s = input("enter string: ").split()

prefix = ""

for i in range(len(s[0])-1,-1,-1):
     ch=s[0][i]
     for j in s[1:]:
         if i>len(j) or ch!=j[i]:
            print(prefix)
            exit()
     prefix = ch+prefix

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

s=input("enter the string: ")

longest=""
k=len(s)//2

prefix=s[:k]      
suffix=s[-k:]     

if prefix==suffix:
        longest=prefix
print(longest)
===========================================================================================================================

=============================================================================================================================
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
'''
'''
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
==============================================================================================================================================='''




