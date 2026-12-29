#iterator=fetch one by one
#sequentially-->list,tuple,string-->iterable
#iter()-->iterator
#access-->next(objext if iterator)

x=[10,20,30]

x=iter(x)

print(x)

print(next(x))
print(next(x))
print(next(x))