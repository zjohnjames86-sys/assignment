pressure ='a'
volume ='b'
force ='c'
power ='d'
torque ='e'


print(
    'a = pressure'
    'b = volume'
    'c = force'
    'd = power'
    'e = torque'
)

user=input("enter which formula you want: ")
if user == pressure:
    force = int(input('enter your force'))
    area = int(input('entere your area'))
    pressure = force/area
    print(pressure)

elif user == volume:
    length = int(input('enter length'))
    breadth = int(input('enter breadth'))
    height = int(input('enter height'))
    volume = length*breadth*height
    print(volume)

elif user == force:
    mass= int(input('enter your mass'))
    acceleration = int(input("enter your acceleration"))
    force = mass/acceleration 
    print(force)

elif user == power:
    workdone = int(input("enter your workdone"))
    time = int(input("enter your time "))
    power = workdone/time
    print(power)

elif user == torque:
    force = int(input("enter your force"))
    distance = int(input("enter your distance"))
    torque = force*distance
    print(torque)
