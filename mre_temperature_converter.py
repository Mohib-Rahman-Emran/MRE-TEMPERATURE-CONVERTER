name = input("What is your full name?")
print( f"Hello {name}!\nWELCOME TO MRE TEMPERATURE CONVERTER")

choice = input("Do you want to convert to 'Celsius' or 'Fahrenheit'? ").strip().lower()
if choice == "fahrenheit":
    celsius= float(input(" Enter the temperature in Celsius:"))
    print( f"{celsius} degrees Celsius equals:", ((celsius * 9/5) +32), "Fahrenheit" )

elif choice == "celsius":
    fahrenheit= float(input("Enter the temperature in Fahrenheit:"))
    print(f"{fahrenheit} degrees Fahrenheit equals:", ((fahrenheit-32)*5/9), "Celsius")

else:
    print("Please type 'Celsius' or 'Fahrenheit'.")
