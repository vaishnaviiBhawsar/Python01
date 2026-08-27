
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