balance = input("введите ваш баланс: ")
while True:
    print("\n1 - баланс, 2 - пополнить, 3 - снять, 4 - выход ")
    choice = input("выберите действие от 1 до 4: ")
    if choice == "1":
        print(f"{balance}")
    elif choice == "2":
        add = int(input("введите сумму: "))
        balance = add + balance
        print(f"теперь ваш баланс: {balance}")
    elif choice == "3":
        amount = int(input("Введите сумму для снятия: "))
        
        if amount > balance:
            print("Ошибка: Недостаточно средств на счете!")
        else:
            balance = balance - amount
            print(f"Возьмите ваши деньги. Остаток на счете: {balance} руб.")
    elif choice == "4":
        print("спасибо за использование нашего  банкомата!")
        break
    else:
        не работает нихуя потом мб обновлю или доработаю 
        
        
