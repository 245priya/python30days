#tuple

# t= ()
# print(t)
# t= tuple()
# print(t)

# t= (12)  #int
# t= (12,) #tuple
# print(type(t))  
# sis= ('Pallavi',)
# bro= ('Abhishek','Anuj')
# sib = sis + bro
# # print(sib)
# # print(len(sib))
# sib = list(sib)

# sib.extend(['Deepu', 'Aarti'])

# # print(sib)
# sib = tuple(sib)
# # print(sib)

# sis, bro1, bro2, papa, mummy = sib
# print(sis, bro1, bro2, papa, mummy)

fruits = ('apple', 'mango','banana','orange')
veges = ('potato', 'onion','chilli','okra')
animal_prod = ('egg','meat','chicken','eggcurry')

food_stuff = fruits + veges + animal_prod
# print(food_stuff)

food_stuff_l = list(food_stuff)

# print('from list', food_stuff_l[len(food_stuff_l)//2-1])
# print('from tuple', food_stuff[len(food_stuff)//2-1])

# print(food_stuff_l[:3])
# print(food_stuff_l[-3:])

# del food_stuff
# print(food_stuff)

# nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')

# print('Estonia' in nordic_countries)
# print('Iceland' in nordic_countries)