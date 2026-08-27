'''
5.

=========================================
WORD LENGTH GROUPING
====================

A content management system stores article tags.

tags = ["python","java","api","react","html","css"]

Write a program to:

* Group words according to their length.
* Store result in dictionary.

Sample Output:
{
3:['api','css'],
4:['java','html'],
5:['react'],
6:['python']
}
'''
lst = input("Enter elements: ").split()

g = {}

for w in lst:
    l = len(w)
    if l not in g:
        g[l] = []
    g[l].append(w)


print("{")

for k, v in sorted (g.items()):
    print(k, ":", v)

print("}")