#practicse1
s="data analyst"
vowels="aeiouAEIOU"
w=list(s)
count=0
for item in s:
    if item in vowels:
        count+=1
print("number of vowels:",count)
#practicse 2
s="dataAnalyst"
rev=s[::-1]
print(rev)
#practicse 3
s="dataanalyst"
w=list(s)
print(w)
#practicse 4
a=[1,2,3]
b=[1,2,3]
b[0]=99
print(b)
#practicse 5
s="data analyst"
print(s.startswith("data"))
#practicse 6
# lst=[1,2,2,3,1,4]
# d=[]
# for item in lst :
#     if item not in d:
#       d.append(item)
# print(d)
#practicse 7
s="data analayst"
si="".join(reversed(s))
print(si)

#practicse 8
lst=[1,2,2,3,1,4]
f=set(list(lst))
print(f)
#practicse 9
from collections import Counter
s = "dataanalyst"
print(Counter(s))


