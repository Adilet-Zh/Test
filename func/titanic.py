def read_file(file):
    with open(file,'r') as f:
        p = f.readlines()
        p.pop(0)
    return p

def convert(data):
    users = []
    for i in data:
        id,pclass,age,sex = i.split(',')
        users.append({'Номер':int(id),'Класс':int(pclass),'Возраст':int(age) if age !=' ' else None,'Пол':sex.replace('\n','')})
    return users

def clear_age(age):
    users = []
    for i in age:
        if i['Возраст'] != None:
            users.append(i)
    return users

def analitica(data,flag):
    male_count = 0
    female_count = 0
    if flag:
        print(len(data))
        for i in data:
            if i['Пол'] == 'male':
                male_count+=1
            else:
                female_count+=1
        print(f'Муж: {male_count}\nЖен: {female_count}')


  
users = read_file('titanic_simple_int_age.txt')
users1 = convert(users)
users2 = clear_age(users1)
users3 = analitica(users1, flag = True)
# print(users2)
