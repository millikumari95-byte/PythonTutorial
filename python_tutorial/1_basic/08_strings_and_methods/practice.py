#concatenate strings
name = "Milli"
#print("Hello " + name)          # using +
#print("Hello {}".format(name))  # using format
#print(f"Hello {name}")          # using f-string (best)
#find and index
s = "python is a programming language"
print(s.find("milli "))   # 1
#print(s.index("milli"))  # 1

#split & join
k= "a,b,c"
parts = k.split(",")
print(type (parts)  )                   # ['a','b','c']
joined = "-".join(parts)
print(type(joined)   )
#string-slicing
email = "milli@example.com"
domain=email.split("@")[1]
print(domain)
#palindrome
a=input("enter a string:\n")
b=a[::-1]
if a==b:
   print(f"a is palindrome:{a}")
else:
    print("not palindrome")


s = "10,20,30,40"
nums = list(map(int, s.split(",")))
print(nums)   # [10, 20, 30, 40]
num=len(nums)
print(sum(nums))


