import random

# The BMI function below here is doing the math to calculating the users bmi index, also the elif statement is putting them into the correct category corresponding to their bmi index.

def BMI(height,weight):
    
    # Math for calculating users BMI index which is their height in inches * pounds. the "** 2 which stands for sqaured."
    
    bmi = weight/(height ** 2 ) * 703
    
    # Checks for users bmi category, keeps going down until it is true.
    
    if (bmi < 16): # under 16
        return 'very underweight', bmi

    elif (bmi >= 16 and bmi < 18.5): # 16 to 18.49
        return 'underweight', bmi 

    elif (bmi >= 18.5 and bmi < 25): # 18.5 to 24.9
        return 'healthy', bmi

    elif (bmi >= 25 and bmi < 30): # 25 to 29.9
        return 'overweight', bmi

    else: # 30 or above
        return 'obese', bmi
    
    # This is where users actually interact and put their actual height and weight.

def main():
    
    # Input here lets me add text but when also adding a float that is what changes the text so it is a number.

    height = float(input('Enter height in Inches:'))
    weight = float(input('Enter weight in lbs:'))

    # Quote here holds the category and returns that while bmi is returning the bmi index.
    # The print is displaying the message as how I want it which is below.

    quote, bmi = BMI(height, weight)
    print('your BMI is: {} and you are: {}'.format(bmi,quote))
    
    # Below this is where I test my test cases with random individuals.

def testcases():
    
    people = ['Bob', 'Ana', 'Rick', 'Olivia', 'Jesse']
    category = ['very underweight', 'underweight', 'healthy', 'overweight', 'obese']

    # This is where my loop is where it keeps running tests on the people 4 times with different outcomes each time.
    # The "i" here is what lets us repeat it 4 times because it's in the range from 1 through 4 (5 doesn't count).

    for i in range(1,5):
        name = random.choice(people)    # picks a random individuals name
        height = random.randint(21,107) # smallest/highest height in inches
        weight = random.randint(50,700) # lowest/highest in lbs

        quote, bmi = BMI(height, weight)

        # This time when we are running the test cases this is how it will display as.

        print('Person {}:, {}, {} inches, {} lbs, BMI {}, they are {}'
              .format(i, name, height, weight, bmi, quote))

# Recalling the functions so it runs the test.
# main is for the bmi calculator for the user running this program.
# testcases is for the people in the list and randomdly checking the tests I set.
main()
testcases()     

