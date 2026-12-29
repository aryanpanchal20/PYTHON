# #generator-->value one by one valur generate
# #yiels-->memory
# #next()


# def xyz():
#     yield 10
#     yield 20

# x=xyz()
# print(next(x))
# op=next(x)
# print(op**2)


def data():
    yield "rahul"
    yield "ram"
    yield "gita"



x=iter(data())
print("hello",next(x))
print("hi",next(x))
print("how are you",next(x))


