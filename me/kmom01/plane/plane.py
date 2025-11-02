""" planeuppgiften  """
print("Hello and welcome to the unit converter")

meters = float(input("Enter current hight in meters over sea, and press enter:"))
feet = 3.28084 * meters

hight = round(feet, 2)
print(hight)


#print(f"meters over sea is equivalent to  {feet:.2f}  feet over sea.")

velocity = float(input("Enter current velocity in km/h, and press enter:"))
velocity = velocity * 0.62137

speed = round(velocity, 2)
print(speed)


#print(f"velocity is equivalent to  {velocity:.2f}  mph.")

temp = float(input("Enter current outside temperature in °C, and press enter:"))
temp_farenheit = (temp * (9/5)) + 32

temperature = round(temp_farenheit, 2)
print(temperature)

#print(f"Temperature is equivalent to  {temp_farenheit:.2f} °F.")
