"""List Functions """

subject=["c","c++","python","java","android"]
print(len(subject))


subject=["c","c++","python","java","android"]
subject.append("os")
print(subject)

subject=["c","c++","python","java","android"]
subject.insert(2,"os")
print(subject)

subject=["c","c++","python","java","android"]
subject.insert(2,"c++")
subject.insert(3,"python")
print(subject)

subject=["c","c++","python","java","android"]
subject.remove("android")
print(subject)

subject=["c","c++","python","java","android"]
subject.sort()
print(subject)

subject=[7,5,2,4,8,9,10]
subject.sort()
print(subject)

subject=[7,5,2,4,8,9,10]
subject.reverse()
print(subject)

subject=[7,5,2,4,8,9,10]
subject.pop()
print("POP is :"+str(subject))

subject=[7,5,2,4,8,9,10]
subject.clear()
print(subject)

subject=[7,5,2,4,8,9,10]
subject2 =subject.copy()
print(subject2)

subject=[7,5,2,4,8,2,2,10]
pos=subject.index(4)
print(pos)

subject=[7,5,2,4,8,2,2,10]
pos=subject.count(2)
print(pos)