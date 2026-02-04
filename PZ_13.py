import random

def print_matrix(matrix):
    for row in matrix:
        print(row)

def task1():
    rows = 4
    cols = 4
    matrix = [[random.randint(-5, 10) for _ in range(cols)] for _ in range(rows)]
    
    print("Исходная матрица:")
    print_matrix(matrix)
    
    for i in range(rows):
        for j in range(cols):
            if i != j:
                matrix[i][j] *= 2
    
    print("\nМатрица после увеличения недиагональных элементов в 2 раза:")
    print_matrix(matrix)

def task2():
    rows = 3
    cols = 3
    matrix = [[random.randint(-10, 5) for _ in range(cols)] for _ in range(rows)]
    
    print("\nМатрица для проверки наличия положительных элементов:")
    print_matrix(matrix)
    
    has_positive = any(element > 0 for row in matrix for element in row)
    
    print(f"\nНаличие положительных элементов: {has_positive}")
    if has_positive:
        print("TRUE")
    else:
        print("FALSE")

if __name__ == '__main__':
    print("Практическое занятие №13. Вариант 4")
    print("=" * 50)
    task1()
    task2()
    print("=" * 50)
    print("Работа завершена.")