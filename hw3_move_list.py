def move_lists(list1, list2):
    print("До обмена:")
    print("list1 =", list1)
    print("list2 =", list2)

    # Сохраняем исходные длины списков
    len1 = len(list1)
    len2 = len(list2)

    # Добавляем все элементы из list1 в конец list2
    for i in range(len1):
        list2.append(list1[i])

    # Переносим первые len2 элементов из list2 в list1
    list1=[]
    for i in range(len2):
        list1.append(list2[i])

    # Удаляем первые len2 элементов из list2
    for i in range(len2):
        list2.pop(0)

    print("\nПосле обмена:")
    print("list1 =", list1)
    print("list2 =", list2)
    print('-' * 40)

def main():
    # Примеры запуска
    list1 = [1, 2, 3, 3, 4]
    list2 = [1, 2, 3, 7, 4, 3]
    move_lists(list1, list2)

    list1 = [1, '2', 3, 3, 4]
    list2 = [1, 2, 3, '7', [4, 4], 3]
    move_lists(list1, list2)

if __name__ == "__main__":
    main()