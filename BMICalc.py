

def heightToInches(feet, inches):
    return (feet * 12) + inches

def calcBmi(weight, height):
    return (weight * 703) / (height ** 2)

def determineCat(bmi):
    if bmi < 18.6:
        return "Underweight"
    elif bmi < 25:
        return "Normal weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"