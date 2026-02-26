# x={"apple","orange","pine apple"}
# print(x)

##acces set items

# x={"apple","orange"}
# for a in x:
#     print (a)
# x={"apple","banana"}
# print ("apple" in x)
# print("apple" not in x)

##add set

# x={"apple","baanba"}
# x.add("carrot")
# print(x)
x={"apple","banana"}
y={"orange","beans"}
# x.update(y)
# print(x)

##remove set

# x={"apple","orange"}
# x.remove("orange")
# print(x)
# x={"apple","orange"}
# x.discard("orange")
# print(x)
# x={"apple"}
# x.clear()
# print(x)
# x={"apple","orange"}
# y=x.pop()
# print(x)
# print(y)
# x={"apple"}
# del x
# print("x")
# x={"apple"}
# y=x.pop()
# print(x)
# print(y)

#join set union

# set1={1,2,3}
# set2={4,5,6}
# set3=set1.union(set2)
# print(set3)
# set1={1,2,3}
# set2={4,5,6}
# set3={7,8,9}
# x=set1|set2|set3
# print(x)

# set1={1,2,3}
# set2=(4,5)
# x=set1.union(set2)
# print(x)

## intersection

# x={1,2,3}
# y={3,4,5}
# z=x. intersection(y)
# print(z)
# x={1,2,3}
# y={2,3,4}
# z=x&y
# print(z)
# x={1,2,3}
# y={2,3,4}
# x.intersection_update(y)
# print(x)

##differnce

# x={1,2,3}
# y={3,4,5}
# z=x.difference(y)
# print(z)
# x={1,2,3}
# y={2,3,4}
# x.difference_update(y)
# print(x)
# x={1,2,3}
# y={3,4,5}
# z=x-y
# print(z)

##symmetric difference
# set1={1,2,3}
# set2={2,3,4}
# set3=set1.symmetric_difference(set2)
# print(set3)
# x={1,2,3}
# y={3,4,5}
# z=x^y
# print(z)
# x={1,2,3}
# y={2,3}
# x.symmetric_difference_update(y)
# print(x)

##frozen set

# x=frozenset({1,2,3})
# print(x)
# print(type(x))
# x=frozenset({1,2,3})
# y=frozenset({3,4,5})
# print(x.difference(y))
# print(x-y)
# x=frozenset({1,2,3})
# y=x.copy()
# print(y)
# print(x)
# x=frozenset({1,2,3})
# y=frozenset({6,7,8})
# z=frozenset({9,4})
# print(x.intersection (y,z))
# print(x&y&z) 

## issubset,superset,isdisjoint

# a=frozenset({1,2,3})
# b=frozenset({4,5,6})
# print(a.issubset(b))
# print(a<b)
# print(a<=b)
# a=frozenset({1,2,3})
# b=frozenset({3,4,5})
# print(a.isdisjoint(b))