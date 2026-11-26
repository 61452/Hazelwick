
highest=0
total=0
frostydays=0
days=int(input("How many days?: "))
for i in range(1, days + 1):
    print("Day", i)
    temp=(float(input("What was the temperature?: ")))
    total+=temp
    if temp > highest:
        highest=temp
    elif temp < 0:
        frostydays += 1
averagetemperature=total/days
print ("the average temperature was ", averagetemperature)
print ("the highest temperature was ", highest)
print ("the number of frosty days was ", frostydays)
