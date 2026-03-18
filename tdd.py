from BMICalc import heightToInches, calcBmi, determineCat

#test all scenarios

def test_heightToInches():
    assert heightToInches(6, 3) == 75
    assert heightToInches(5, 0) == 60
    assert heightToInches(5, 7) == 67


def test_calcBmi():
    bmi = calcBmi(180, 75)
    assert bmi == 24.0


def test_underweight():
    assert determineCat(16.0) == "Underweight"

def test_normal_weight():
    assert determineCat(24.0) == "Normal weight"

def test_overweight():
    assert determineCat(27.0) == "Overweight"

def test_obese():
    assert determineCat(38.0) == "Obese"