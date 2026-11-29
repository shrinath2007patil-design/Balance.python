acc1 = float(input("Enter Account 1 balance: "))
acc2 = float(input("Enter Account 2 balance: "))

print(f"Before Swapping -> Account 1: {acc1}, Account 2: {acc2}")

temp = acc1
acc1 = acc2
acc2 = temp

print(f"After Swapping  -> Account 1: {acc1}, Account 2: {acc2}")

