# ДЗ 8.1. Додати 1 до числа
def add_one(some_list):
   add_1=1 #доданок 1
   number="".join([str(y) for y in some_list]) #записуємо список числом
   number=int(number)+add_1 #додаємо до числа доданок
   str1=str(number) #робимо число рядком, щоб порахувати довжину
   lst1=[] #порожній список
   i=0
   while i < len(str1): #в циклі створюємо новий список
       lst1.append(int(str1[i])) #додаємо елементи у список
       i += 1 # крок
   return lst1 #повертаємо новий список
assert add_one([1, 2, 3, 4]) == [1, 2, 3, 5], 'Test1'
assert add_one([9, 9, 9]) == [1, 0, 0, 0], 'Test2'
assert add_one([0]) == [1], 'Test3'
assert add_one([9]) == [1, 0], 'Test4'
print("ОК")