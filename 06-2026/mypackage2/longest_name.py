def longest_name(name):
    from functools import reduce
    x=reduce (lambda x,y:x if len(x)>len(y) else y, name)
    return x