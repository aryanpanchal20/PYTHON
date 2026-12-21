l = [1,2,[3,4,[5,6]]]   # o = [1,2,3,4,5,6]


def flatten(l):
    res = []
    for i in l:
        if isinstance(i, list):
            res.extend(flatten(i))
        else:
            res.append(i)

    return res

a=flatten(l)
print(a)
