while True:
     print("Простой калькулятор")
     print("Доступные операции: ")
     print("1. Сложение")
     print("2. Вычитание")
     print("3. Умнажение")
     print("4. Деление")
     print("5. Выход")

     op = input("Выбирите операсию(1/2/3/4/5): ")
     if op == "5":
         print("5. Выход") 
         break
     list1 = int(input("Введите первое число: "))
     list2 = int(input("Введите второе число: "))

     if op == "1":
         e = list1 + list2
         print(f"Результат: {list1} + {list2} = {e}")
     elif op == "2":
         e = list1 - list2
         print(f"Результат: {list1} - {list2} = {e}")
     elif op == "3":
         e = list1 * list2
         print(f"Результат: {list1} * {list2} = {e}")
     elif op == "4":
         e = list1 / list2
         print(f"Результат: {list1} / {list2} = {e}")
