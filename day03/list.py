# ls = []
# print(ls)
# ls= list()
# print(ls)

# lst = ['Apple', 'Mango','Banana', 'Orange','Guava', 'Kiwi']
# print(len(lst))

# print(lst[0],lst[-1], lst[len(lst)//2])

# mixed_data_types =['Priya', 21,175.2, 'Unmarried', 'Gurgaon']

# print(mixed_data_types)

it_companies= ['Facebook' ,'Google','Microsoft','Apple','IBM','Oracle','Amazon']

# print(it_companies)

# print('No of companies:', len(it_companies))

# print(it_companies[0], it_companies[len(it_companies)//2], it_companies[-1])
# it_companies[4] = 'Infosys'
# print(it_companies)

# it_companies.append('AON')
# it_companies[1] = it_companies[1].upper()
# print(it_companies)

# print(' # '.join(it_companies))

# print('IBM' in it_companies)

# it_companies.sort()
# print(it_companies)

# it_companies.reverse()
# print(it_companies)

# print(it_companies[:3])
# print(it_companies[-3:])

# print(it_companies[len(it_companies)//2])

# del it_companies[0]
# print(it_companies)

#del it_companies[len(it_companies)//2]

#it_companies.pop()

#it_companies.clear()

# del it_companies
# print(it_companies)


# front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
# back_end = ['Node','Express', 'MongoDB']
# full_stack = front_end + back_end
# # print(full_stack)

# full_stack.extend(['Python' ,'SQL'])

# print(full_stack)



# ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]



# print(ages)
# print(min(ages))
# print(max(ages))

# ages.extend([19,26])
# # print(ages)
# ages.sort()
# print(ages[len(ages)//2] if len(ages)%2==1 else (ages[len(ages)//2-1] + ages[len(ages)//2])/2)

# print('avg age:', sum(ages)/len(ages))

# print ('range :', max(ages)- min(ages))
# minage,maxage, avgage = min(ages), max(ages) , sum(ages)/len(ages)

# print(abs(minage-avgage))
# print(abs(maxage-avgage))

countries = [
  'Afghanistan',
  'Albania',
  'Algeria',
  'Andorra',
  'Angola',
  'Antigua and Barbuda',
  'Argentina',
  'Armenia',
  'Australia',
  'Austria',
  'Azerbaijan',
  'Bahamas',
  'Bahrain',
  'Bangladesh',
  'Barbados',
  'Belarus',
  'Belgium',
  'Belize',
  'Benin',
  'Bhutan',
  'Bolivia',
  'Bosnia and Herzegovina',
  'Botswana',
  'Brazil',
  'Brunei',
  'Bulgaria',
  'Burkina Faso',
  'Burundi',
  'Cabo Verde',
  'Cambodia',
  'Cameroon',
  'Canada',
  'Central African Republic',
  'Chad',
  'Chile',
  'China',
  'Colombia',
  'Comoros',
  'Congo, Democratic Republic of the',
  'Congo, Republic of the',
  'Costa Rica',
  "Côte d'Ivoire",
  'Croatia',
  'Cuba',
  'Cyprus',
  'Czech Republic',
  'Denmark',
  'Djibouti',
  'Dominica',
  'Dominican Republic',
  'East Timor (Timor-Leste)',
  'Ecuador',
  'Egypt',
  'El Salvador',
  'Equatorial Guinea',
  'Eritrea',
  'Estonia',
  'Eswatini',
  'Ethiopia',
  'Fiji',
  'Finland',
  'France',
  'Gabon',
  'Gambia',
  'Georgia',
  'Germany',
  'Ghana',
  'Greece',
  'Grenada',
  'Guatemala',
  'Guinea',
  'Guinea-Bissau',
  'Guyana',
  'Haiti',
  'Honduras',
  'Hungary',
  'Iceland',
  'India',
  'Indonesia',
  'Iran',
  'Iraq',
  'Ireland',
  'Israel',
  'Italy',
  'Jamaica',
  'Japan',
  'Jordan',
  'Kazakhstan',
  'Kenya',
  'Kiribati',
  'Korea, North',
  'Korea, South',
  'Kuwait',
  'Kyrgyzstan',
  'Laos',
  'Latvia',
  'Lebanon',
  'Lesotho',
  'Liberia',
  'Libya',
  'Liechtenstein',
  'Lithuania',
  'Luxembourg',
  'Madagascar',
  'Malawi',
  'Malaysia',
  'Maldives',
  'Mali',
  'Malta',
  'Marshall Islands',
  'Mauritania',
  'Mauritius',
  'Mexico',
  'Micronesia',
  'Moldova',
  'Monaco',
  'Mongolia',
  'Montenegro',
  'Morocco',
  'Mozambique',
  'Myanmar',
  'Namibia',
  'Nauru',
  'Nepal',
  'Netherlands',
  'New Zealand',
  'Nicaragua',
  'Niger',
  'Nigeria',
  'North Macedonia',
  'Norway',
  'Oman',
  'Pakistan',
  'Palau',
  'Palestine',
  'Panama',
  'Papua New Guinea',
  'Paraguay',
  'Peru',
  'Philippines',
  'Poland',
  'Portugal',
  'Qatar',
  'Romania',
  'Russia',
  'Rwanda',
  'Saint Kitts and Nevis',
  'Saint Lucia',
  'Saint Vincent and the Grenadines',
  'Samoa',
  'San Marino',
  'Sao Tome and Principe',
  'Saudi Arabia',
  'Senegal',
  'Serbia',
  'Seychelles',
  'Sierra Leone',
  'Singapore',
  'Slovakia',
  'Slovenia',
  'Solomon Islands',
  'Somalia',
  'South Africa',
  'South Sudan',
  'Spain',
  'Sri Lanka',
  'Sudan',
  'Suriname',
  'Sweden',
  'Switzerland',
  'Syria',
  'Tajikistan',
  'Tanzania',
  'Thailand',
  'Togo',
  'Tonga',
  'Trinidad and Tobago',
  'Tunisia',
  'Turkey',
  'Turkmenistan',
  'Tuvalu',
  'Uganda',
  'Ukraine',
  'United Arab Emirates',
  'United Kingdom',
  'United States',
  'Uruguay',
  'Uzbekistan',
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe'
]
# n= len(countries)
# print(n)
# print(countries[n//2]if n%2==1 else countries[n//2-1]+ 'and' + countries[n//2])
# l1 =[]
# l2 =[]

# if n%2==0:
#     l1.extend(countries[:n//2])
#     l2.extend(countries [n//2:])
# else:
#     l1.extend(countries[:n//2+1])
#     l2.extend(countries[n//2+1:])
# print(l1)
# print(l2)

# con =['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']

# a,b,c,*scandic = con
# print(a,b,c)