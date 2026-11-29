import random

def BMI(height,weight):
    bmi = weight/(height ** 2 ) * 703

    if (bmi < 16):
        return 'very underweight', bmi

    elif (bmi >= 16 and bmi < 18.5):
        return 'underweight', bmi 

    elif (bmi >= 18.5 and bmi < 25):
        return 'healthy', bmi

    elif (bmi >= 25 and bmi < 30):
        return 'overweight', bmi

    else:
        return 'obese', bmi

def main():

    height = float(input('Enter height in Inches:'))
    weight = float(input('Enter weight in lbs:'))

    quote, bmi = BMI(height, weight)
    print('your BMI is: {} and you are: {}'.format(bmi,quote))

def testcases():
    
    people = ['Bob', 'Ana', 'Rick', 'Olivia', 'Jesse']
    category = ['very underweight', 'underweight', 'healthy', 'overweight', 'obese']

    for i in range(1,5):
        name = random.choice(people)
        height = random.randint(21,107) # smallest/highest height in inches
        weight = random.randint(50,700) # lowest/highest in lbs

        quote, bmi = BMI(height, weight)

        print('Person {}:, {}, {} inches, {} lbs, BMI {}, they are {}'
              .format(i, name, height, weight, bmi, quote))

main()
testcases()     

