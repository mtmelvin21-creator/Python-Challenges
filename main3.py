s1 = int(input("Enter first speed: "))
s2 = int(input("Enter second speed: "))
s3 = int(input("Enter third speed: "))

avg = (s1+s2+s3)/3
print("The average speed is: ",avg)

if s1 < avg:
    print("The first speed is slower than average with the difference of: ",avg - s1)
if s2 < avg:
    print("The second speed is slower than average with the difference of: ",avg - s2)
if s3 < avg:
    print("The third speed is slower than average with the difference of: ",avg - s3)