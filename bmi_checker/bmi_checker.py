def bmi_checker():
    # Taking user input
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    height = float(input("Enter your height in meters: "))
    weight = float(input("Enter your weight in kg: "))

    # Age Category
    if age < 13:
        age_category = "Child"
    elif 13 <= age < 20:
        age_category = "Teenager"
    elif 20 <= age < 60:
        age_category = "Adult"
    else:
        age_category = "Senior Citizen"

    # BMI Calculation
    bmi = weight / (height ** 2)

    # BMI Category
    if bmi < 18.5:
        bmi_status = "Underweight"
    elif 18.5 <= bmi < 24.9:
        bmi_status = "Normal weight"
    elif 25 <= bmi < 29.9:
        bmi_status = "Overweight"
    else:
        bmi_status = "Obese"

    # Output
    print("\n===== RESULT =====")
    print(f"Name: {name}")
    print(f"Age: {age} ({age_category})")
    print(f"Height: {height} m")
    print(f"Weight: {weight} kg")
    print(f"BMI: {bmi:.2f} ({bmi_status})")

# Run the function
bmi_checker()
