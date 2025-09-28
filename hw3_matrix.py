def multiply_matrix(a, b):
    """
    Умножение двух матриц
    """
    # Проверка возможности умножения матриц
    # Количество столбцов А долно быть равно количеству строк B
    cols_a = len(a[0])
    rows_b = len(b)
    if cols_a != rows_b:
        return None
    
    # Определяем размеры результирующего массива
    rows_result = len(a)        # Количество строк результата = строк в матрице A
    cols_result = len(b[0])     # Количество столбцов результата = столбцов в матрице B
    common_dimension = cols_a   # Общая размерность (столбцы A = строки B)
    
    # Создаем результирующую матрицу  
    result = []
    for i in range(rows_result):
        new_row = []
        for j in range(cols_result):
            new_row.append(0)
        result.append(new_row)
    
    # Выполняем умножение матриц
    for i in range(rows_result):
        for j in range(cols_result):
            for k in range(common_dimension):
                result[i][j] += a[i][k] * b[k][j]
    
    return result

def main():
    # Пример использования
    matrix_a = [
        [1, 2, 3],
        [4, 5, 6]
    ]

    matrix_b = [
        [7, 8],
        [9, 10],
        [11, 12]
    ]
    print("Матрица А:")
    for row in matrix_a:
        print(row)

    print("Матрица B:")
    for row in matrix_b:
        print(row)

    result = multiply_matrix(matrix_a, matrix_b)
    if result == None:
        print("Ошибка! Такие матрицы нельзя умножить")
        print("Количество столбцов А долно быть равно количеству строк B")
    else:
        print("Результат умножения:")
        for row in result:
            print(row)

if __name__ == "__main__":
    main()