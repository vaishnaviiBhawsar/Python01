import re
text = "python is easy "

res = re.match("python",text)
print(res.group())