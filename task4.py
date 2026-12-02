def find_saddle_points(matrix):
    n = len(matrix)
    saddle_points = []

    for i in range(n):
        row_min = min(matrix[i])

        for j in range(n):
            if matrix[i][j] == row_min:
                column_max = max(matrix[k][j] for k in range(n))

                if matrix[i][j] == column_max:
                    saddle_points.append((matrix[i][j], i + 1, j + 1))

    return saddle_points


def main():
    n = int(input("Введите размер матрицы N: "))

    if n <= 0:
        print("Размер матрицы должен быть положительным.")
        return

    print(f"Введите элементы матрицы ({n} строк по {n} чисел):")
    matrix = []

    for i in range(n):
        row = list(map(int, input().split()))

        if len(row) != n:
            print(f"Ошибка: в строке должно быть ровно {n} элементов.")
            return

        matrix.append(row)

    print("\nИсходная матрица:")
    for row in matrix:
        print(*row)

    saddle_points = find_saddle_points(matrix)

    if saddle_points:
        print("\nНайденные седловые точки:")
        for value, row, column in saddle_points:
            print(
                f"Значение: {value}, "
                f"координаты: строка {row}, столбец {column}"
            )
    else:
        print("\nСедловые точки не найдены.")


if __name__ == "__main__":
    main()
