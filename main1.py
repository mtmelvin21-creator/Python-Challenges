print("Please enter a numerator.")
numn = int(input())
print("Please enter a denominator.")
deno = int(input())

if numn % deno == 0:
    print("The numbers are divisible.")
else:
    print("The numbers are not divisible.")