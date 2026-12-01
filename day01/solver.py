nums=[]
dictionary={}
with open("input.txt") as f:
    contents=f.readlines()
    for i in contents:
        nums.append(int(i))


for i in range(len(nums)):
    counter=0
    for chck in nums:
        if nums[i]==chck:
            counter+=1
            dictionary[nums[i]]=counter

top_values=sorted(dictionary.values(), reverse=True)[0:3]
least_values=sorted(dictionary.values())[0:3]

print(least_values)
#for i in dictionary:
#    for m in top_values:
#        if dictionary.get(i) == m:
#            print(i, m)

for i in dictionary:
    for m in least_values:
        if dictionary.get(i) == m:
            print(i, m)
print(606*856*567)
