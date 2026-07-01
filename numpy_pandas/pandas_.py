import pandas as pd
import numpy as np


# df = pd.read_excel('titanic.xlsx')
# # print(df)

# # array_1d = pd.Series([123,45,67,1,2,34])
# # # print(array_1d)

# # array_2D1 = pd.DataFrame({
# #     'name':['Time','Saule','Sultan'],
# #     'age':[20,30,25]
# # })


# # columns = ['name','age']
# # array_2D = pd.DataFrame([['Tima',20],['Sultan',30],['Saule',26]],columns=columns)

# # # print(array_2D)

# # array_2D = pd.DataFrame([
# #     {'name':'Time','age':20},
# #     {'name':'Sultan','age':30},
# #     {'name':'Saule','age':26}
# # ])
# # print(array_2D)

# # print(df.head(7))
# # print(df.tail(7))
# # print(df.shape)
# # print(df.columns)
# # print(df.info())

# # print(df[df['age']>20])
# # print(df[df['age'] == df['age'].max()])


# # print(df['age'])   #Если нужен 1 столбец, используем только одни квадратные скобки
# # print(df[['gender','age','id']])  #Если нужны несколько столбцов, используемся две квадратные скобки(листы)

# df.dropna() #Удаляет пустые значение в таблице
# bool_array = (df['gender']==1) & (df['age']<18)
# female = len(df[bool_array])
# # or female = len(df[bool_array])
# #print(female)
# # print(len(female))

# bool_array = (df['pclass']==1)|(df['age']<10)
# count = len(df[bool_array])
# # print(len(count))


# bool_array = (df['survived']==0)&(df['pclass']==3)
# count_1 = len(df[bool_array])
# # print(count_1)

# res = pd.DataFrame({
#     'Кол-во пассажиров женского пола младше 18 лет':[female],'Кол-во пассажиров первого класса или младше 10 лет':[count],'Кол-во умерших пассажиров 3 класса':[count_1]
# })
# # res.to_excel('Primer1.xlsx',index=False)


# c1 = len(df[df['pclass']==1])
# c2 = len(df[df['pclass']==2])
# c3 = len(df[df['pclass']==3])


# male = len(df[df['gender']==0])
# female = len(df[df['gender']==1])

# sur_c1 = len(df[(df['survived']==1)&(df['pclass']==1)])
# sur_c2 = len(df[(df['survived']==1)&(df['pclass']==2)])
# sur_c3 = len(df[(df['survived']==1)&(df['pclass']==3)])

# avg_total_pas = df['age'].mean()

# avg_sur_pas = df[(df['survived']==1)]['age'].mean()

# avg_not_sur_pas = df[(df['survived']==0)]['age'].mean()

# res = pd.DataFrame({
#     'Кол-во пассажиров в 1 классе':[c1],'Кол-во пассажиров во 2 классе':[c2],'Кол-во пассажиров в 3 классе':[c3],'Кол-во мужчин':[male],
#     'Кол-во женщин':[female],'Кол-во выживших в 1 классе':[sur_c1],'Кол-во выживших во 2 классе':[sur_c2],'Кол-во выживших в 3 классе':[sur_c3],
#     'Средний возраст всех пассажиров':[avg_total_pas],'Средний возраст выживших':[avg_sur_pas],'Средний возраст умерших':[avg_not_sur_pas]
# })

# res.to_excel('Result.xlsx',index=False)

# '==========================================================================OR=====================================================================================' 
# # res ={
# #     'Кол-во пассажиров в 1 классе':[c1],'Кол-во пассажиров во 2 классе':[c2],'Кол-во пассажиров в 3 классе':[c3],'Кол-во мужчин':[male],
# #     'Кол-во женщин':[female],'Кол-во выживших в 1 классе':[sur_c1],'Кол-во выживших во 2 классе':[sur_c2],'Кол-во выживших в 3 классе':[sur_c3],
# #     'Средний возраст всех пассажиров':[avg_total_pas],'Средний возраст выживших':[avg_sur_pas],'Средний возраст умерших':[avg_not_sur_pas]
# # }
# # df = pd.DataFrame(res)
# # df.to_excel('Result2.xlsx',index=False)
# '=================================================================================================================================================================='


# df = pd.read_excel('titanic.xlsx')
# # print(df['age'].describe())

# # print(df.isna())  #Показывает пустые значения как True
# # print(df.dropna()) #Удаляет пустые значения
# # print(df.fillna(0))   #Заполняет пустые значения тем, что ставится в скобках
# # df['is_adult'] = df['age'] >= 18
# # print(df)

# # df['status'] = ['adult' if age>=18 else 'child' for age in df['age']]
# # print(df)

# grp = df.groupby('gender')['age'].max()
# # print(grp)

# grp1 = df.groupby('gender')['gender'].count()
# # print(grp1)

# classes = df.groupby('pclass')['id'].count()
# # print(classes)

# sur_gender = df.groupby('gender')['survived'].sum()
# # print(sur_gender)

# # res = pd.pivot_table(
# #     df,                                     # датафрейм, по которой выполняется функция
# #     values='age',                           # это столбец по которому работает функция
# #     index = 'pclass',                       # группировка с правой части (индекс)
# #     columns='survived',                       # группировка сверху (столбец)
# #     aggfunc='max'                           # функция, выполняющаяся на таблицу
# # )

# # print(res)

# # res.to_excel('result6.xlsx',index=True)



# df = pd.read_excel('123.xlsx')
# # print(df[0:1])
# # print('===========================================')
# # df = df.set_index('Название')
# # print(df[0:1])

# # print(df.loc['Велошлем C-426'])
# print(df.iloc[92,1])                    #До set_index все столбцы остаются на месте
# df = df.set_index('Название')
# print(df.iloc[92,0])                    #После set_index другие столбцы тоже сдвигаются
# print(df.loc['Планшет C-291','Цена'])

import pandas as pd


# ================================
# ЗАДАЧИ ПО PANDAS (СТУДЕНТЫ)
# Файл: students.xlsx
# Столбцы:
# id, first_name, last_name, age, gender, group, q1, q2, q3, q4

# q1,q2,q3,q4 - это столбцы которые хранят оценки за четверть

# ================================

# 1. Загрузить Excel файл в DataFrame и вывести первые 10 строк
df = pd.read_excel('students.xlsx')
# print(df.head(10))
# --------------------------------
# 2. Добавить новый столбец avg_score (средний балл q1-q4)
df['avg_score'] = (df['q1']+df['q2']+df['q3']+df['q4'])/4
# print(df)
# # --------------------------------
# 3. Вывести студентов, у которых avg_score >= 4.5 (отличники)
df['status'] = ['Отличник' if i >=4.5 else '' for i in df['avg_score']]
print(df[df['status']=='Отличник'])
# # --------------------------------
# 4. Отфильтровать студентов по группе (например group == "A1")
group_a1 = df[df['group']=='A1']
group_b1 = df[df['group']=='B1']
group_c1 = df[df['group']=='C1']
group_a2 = df[df['group']=='A2']
group_b2 = df[df['group']=='B2']
# print(group_a1,'\n',group_a2,'\n',group_b1,'\n',group_b2,'\n',group_c1)
# # --------------------------------
# # 5. Найти максимальный балл по каждой четверти (q1, q2, q3, q4)
df['max_score'] = df[['q1', 'q2', 'q3', 'q4']].max(axis=1)
# print(df)
# --------------------------------
# # 6. Найти самого младшего студента (min age)
min_age = df[df['age']==min(df['age'])]
# print(min_age)
# # --------------------------------
# 7. Посчитать средний avg_score по каждой группе (groupby group)
avg_score = df.groupby('group')['avg_score'].mean()
# print(avg_score)
# # --------------------------------
# 8. Посчитать количество студентов по полу (gender)
# print(df.groupby('gender')['id'].count())
# # --------------------------------
# 9. Найти сумму всех оценок по каждой четверти (q1-q4)
df['sum_score'] = df['q1']+df['q2']+df['q3']+df['q4']
# print(df)
# # --------------------------------
# 10. Вывести топ-3 студентов в каждой группе по avg_score
df_sorted = df.sort_values(by='avg_score',ascending=False)
top_b1 = df_sorted[df_sorted['group']=='B1'].head(3)
top_c1 = df_sorted[df_sorted['group']=='C1'].head(3)
top_a2 = df_sorted[df_sorted['group']=='A2'].head(3)
top_b2 = df_sorted[df_sorted['group']=='B2'].head(3)
top_a1 = df_sorted[df_sorted['group']=='A1'].head(3)
print(top_b1,'\n',top_b2,'\n',top_a1,'\n',top_a2,'\n',top_c1)
# # # =================================
