# # # #MATH MODULE

# # # import math as m

# # # print(m.sqrt(625))
# # # print(m.ceil(4.4))
# # # print(m.floor(4.4))
# # # print(m.factorial(4))
# # # print(m.pow(2,3))
# # # print(m.pi)
# # # print(round(78.9))


# # #RANDOM MODULE

# # import random as r

# # print(r.random())
# # print(r.randint(1,5))
# # print(r.randrange(1,5,2))

# # x=["red","green","blue","red"]

# # print(r.choice(x))
# # print(r.choices(x,k=2))
# # print(r.sample(x,k=2))


# # y=[10,20,30,40]

# # print(y)

# # r.shuffle(y)
# # print(y)



# #DATE AND TIME MODULE

import datetime as d

today=d.datetime.now()  #current time stamp
# print(today)

# print(today.date())
# print(today.year)  #current year
# print(today.month) #current month
# print(today.day)   #current date


# print(today.strftime("%d-%b-%y"))
# print(today.strftime("%H:%M:%S"))



#timedelta()-->add/sub


# future_date=today+d.timedelta(days=10)
# print(future_date)

#age calculator
# birthyear=int(input("Enter your birth year"))

# age=today.year-birthyear

# print("Your age is : ",age)



#expiry date
# one way:
# mfg=today-d.timedelta(days=27)

# expiry=mfg+d.timedelta(days=36)
# print("Expiry date : ",expiry)


#another way:

# mfg=d.date(2026,12,1)
# expiry=mfg+d.timedelta(days=36)
# print(expiry.strftime("%d %b %y"))


#iter and now

x=[10,20,30]
for i in x:
    print(i)


nos=iter(x)
print(nos)
print