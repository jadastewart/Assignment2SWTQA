from BMICalc import heightToInches, calcBmi, determineCat

def main():
    print("Welcome to the BMI Calculator!")

    feet = int(input("Please enter your amount of feet in your height: "))
    inches = int(input("Please enter your amount of inches in height: "))
    weight = float(input("Please enter your weight in pounds: "))

    totalHeight = heightToInches(feet, inches)
    bmi = calcBmi(weight, totalHeight)
    category = determineCat(bmi)

    print(f"Your BMI is: {bmi:.2f}")
    print(f"You are categorized as: {category}")


if __name__ == "__main__":
    main()

