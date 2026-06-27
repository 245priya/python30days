# age = int(input('Enter your age:'))
# if age>18:
#     print('Your are old enough to learn to drive')
# elif 0<age<18:
#     print(f'You need {18-age} more years to learn to drive')
# else:
#     print("Invalid input. Please enter a positive no")



# my_age = 21
# your_age = int(input('Enter your age: '))

# if my_age>your_age:
#     if abs(my_age- your_age) ==1:
#         print(f'I am {my_age-your_age} year older than you')
#     else:
#         print(f'I am {my_age- your_age} years older than you')
# elif my_age<your_age:
#     if abs(my_age- your_age) ==1:
#         print(f'You are {your_age- my_age} year older than me ')
#     else:
#         print(f'You are {abs(my_age- your_age)} years older than me')
# else:
#     print("We're of same age")


# a= int(input('enter no one: '))
# b= int(input('enter no two: '))
# if a>b:
#     print(f'{a} is greater than {b}')
# elif a<b:
#     print(f'{b} is greater than {a}')
# else:
#     print(f'Both no are same')

# score = int(input('Enter the total percentage:'))
# if score in range(90,101):
#     print(f'You scored {score} % with grade A')
# elif score in range(80,90):
#     print(f'You scored {score} % with grade B')
# elif score in range(70,80):
#     print(f'You scored {score} % with grade C')
# elif score in range(60,70):
#     print(f'You scored {score} % with grade D')
# elif score in range(0,60):
#     print(f'You scored {score} % with grade F. You are fail.')
# else:
#     print('Invalid Input')


# month = input('Enter the month name: ').capitalize

# if (month in ('September','October','November')):
#     print('Autumn Season')
# elif (month in ('December','January','February')):
#     print('Winter Season')
# elif (month in ('March', 'April')):
#     print('Spring Season')
# elif (month in ('May' ,'June')):
#     print('Summer Season')
# elif (month in ('July', 'August')):
#     print('Rainy Season')
# else:
#     print('Invalid Input. Please check your spelling')

# seasons = {
#     "September":"Autumn", "October":"Autumn", "November":"Autumn",
#     "December":"Winter", "January":"Winter", "February":"Winter",
#     "March":"Spring", "April":"Spring",
#     "May":"Summer", "June":"Summer",
#     "July":"Rainy", "August":"Rainy"
# }

# month = input("Enter the month name: ").capitalize()
# print(seasons.get(month, "Invalid Input. Please check your spelling"))

# fruits = ['banana', 'orange', 'mango', 'lemon']

# new = input('Enter the fruit you want to add:').strip().lower()
# if new in fruits:
#     print(f'{new} already exists in the fruits cart')
# else:
#     fruits.append(new)
#     print(f'Here is you updated fruits cart: {fruits}')

person={
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'SQL' ,'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}

# if 'skills' in person: print(person['skills'][len(person['skills'])//2])
# if 'skills' in person: 
#     if 'Python' in person['skills']: print('Yes he knows python')

# if 'skills' in person:
#     skills = person['skills']

#     if set(skills) =={'JavaScript', 'React'}:
#         print('Front end dveloper')
#     elif {'Node' ,'Python', 'MongoDB'}.issubset(skills):
#         print('Backend Developer')
#     elif {'React' ,'Node', 'MongoDB'}.issubset(skills):
#         print('Fullstack Developer')
#     else:
#         print('unknown title')

if person['is_married'] is True:
    if person['country'] == 'Finland':
        print(f'{person['first_name']} lives in {person['country']}. He is married')



