weight=int(input())
people = int(input())
order= list(map(int,input().split()))
s=0
v=0
for i in range(people):
    if s + order[i] <= weight:
       s+=order[i]
       v+=1
    else:
        break
    waiting = people-v
if waiting == 0:
    print("All in", s)
else:
    print(v,s,"waiting",v)
    