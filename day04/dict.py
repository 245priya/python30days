dog = {}
# print(type(dog))
dog = {
    'Name':'Pluto', 
    'Colour': 'White',
    'Breed': 'Bulldog',
    'Legs': 4,
    'Age': 3}
# print(dog)

std= {
    'first_name': 'Priya',
    'last_name': 'Upadhyay',
    'gender': 'Female',
    'age': 21,
    'marital status': 'Unmarried',
    'skills': ['Python' ,'SQL', 'ML','Power BI','Excel'],
    'country': 'India',
    'city': 'Gurgaon',
    'address': {
        'street': '15A',
        'locality': 'East'
        }
    }
# print(std)

# print(len(std))

# print(type(std['skills']))

std['skills'].append('Azure')
# print(std['skills'])

# print(std.keys())
# print(std.values())
# print(std.items())

std.popitem()
# print(std)

del dog
# print(dog)

std.clear()
# print(std)