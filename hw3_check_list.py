def is_first_list_in_second_simple(list1, list2):
    """
    Проверка вхождения списков.
    """
    # Проходим по всем элементам первого списка
    for element in list1:
        # Если элемент встречается в первом списке чаще, чем во втором
        if list1.count(element) > list2.count(element):
            return False  # Первый список не входит во второй
    
    return True  # Все элементы первого списка входят во второй
def view_res(list1,list2):
    #Вывод результата проверки
    
    result =  is_first_list_in_second_simple(list1,list2)
    status = "Входит" if result == True else "Не входит"
    print(f"Список 1: {list1} Список 2: {list2} Результат: {status}")
    print("-" * 40)

def main():
    # Пример использования
    print("Пример 1:")
    list1 = [1, 2, 3, 3, 4]
    list2 = [1, 2, 3, 7, 4, 3]
    view_res(list1, list2)
    
    print("Пример 2:")
    list1 = [1, 2, 3, 3, 4, 3]
    list2 = [1, 2, 3, 7, 4, 3]
    view_res(list1, list2)

    print("Пример 3:")
    list1 = [1, 2, 3, 3, 8, 4]
    list2 = [1, 2, 3, 7, 4, 3]
    view_res(list1, list2)

    print("Пример 3:")
    list1 = [1, 2, 3, "3", 4]
    list2 = [1, 2, 3, 7, 4, 3]
    view_res(list1, list2)

if __name__ == "__main__":
    main()