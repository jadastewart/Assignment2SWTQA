from BMICalc import heightToInches, calcBmi, determineCat

#test all scenarios

def test_heightToInches():
    assert heightToInches(6, 3) == 75
    assert heightToInches(5, 0) == 60
    assert heightToInches(5, 7) == 67


def test_calcBmi():
    bmi = calcBmi(180, 75)
    assert bmi == (180 * 703) / (75 ** 2)


def test_underweight():
    assert determineCat(17.0) == "Underweight"
    assert determineCat(18.4) == "Underweight"

def test_normal_weight():
    assert determineCat(18.5) == "Normal weight"
    assert determineCat(24.9) == "Normal weight"

def test_overweight():
    assert determineCat(25.0) == "Overweight"
    assert determineCat(29.9) == "Overweight"

def test_obese():
    assert determineCat(30.0) == "Obese"