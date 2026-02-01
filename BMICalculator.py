Height=float(input('Enter your height'))
Weight=float(input('Enter your Weight'))
BMI=Weight/(Height/100)**2
print(BMI)
if BMI <=18.4:
    print('You are underwight')
elif BMI <=24.9:
    print('You are healty')
elif BMI <=29.9:
    print('you are overweight')
elif BMI <=34.9:
    print('you arer severky overweight')
elif BMI <=39.9:
    print('you are obese')
else:
    print('you are severly obese')