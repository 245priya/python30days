# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25,26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

# print(len(it_companies))

# it_companies.add('Twitter')

# # print(it_companies)

# it_companies.update(['Infosys' ,'AON' ,'Meta' ,'NIQ'])

# # print(it_companies)

# # it_companies.pop()
# print(it_companies)

# # J= A.union(B)
# print(J)

# print(A.intersection(B))
# print(A)
# print(A.issubset(B))

# print(A|B)
# print(B|A)

# print(A.symmetric_difference(B))

# del A
# del B

# # print(A,B)

# st= set(age)

# print(len(st), len(age))

sen = 'I am a teacher and I love to inspire and teach people.'
s= set()
s.update(sen.split())
print('unique words:',s ,'\nlength:', len(s))