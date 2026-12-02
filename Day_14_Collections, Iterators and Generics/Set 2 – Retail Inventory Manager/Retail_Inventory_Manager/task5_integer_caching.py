
# Integer caching demonstration

a = 100
b = 100

print("Small Integer:")
print("a == b:", a == b)
print("a is b:", a is b)


x = 1000
y = 1000

print("\nLarge Integer:")
print("x == y:", x == y)
print("x is y:", x is y)


# Difference between is and ==

list1 = [10, 20, 30]
list2 = [10, 20, 30]
list3 = list1

print("\nList Comparison:")

print("list1 == list2:", list1 == list2)
print("list1 is list2:", list1 is list2)

print("list1 == list3:", list1 == list3)
print("list1 is list3:", list1 is list3)
