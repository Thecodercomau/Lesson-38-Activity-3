setc1 = {"green", "blue"}
setc2 = {"blue", "yellow"}
print("Original Sets")
print(setc1)
print(setc2)
setc = setc1.union(setc2)
print("\nUnion of above sets:")
print(setc)

print("\nIntersection of above sets:")
setz = setc1.intersection(setc2)
print(setz)