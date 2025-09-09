import os
import sys

def install_numpy_matplotlib():
    try:
        print("Установка библиотек NumPy и Matplotlib...")
        os.system(f'"{sys.executable}" -m pip install numpy matplotlib')
        print("Библиотеки успешно установлены!")
        return True
    except Exception:
        print("Не удалось установить библиотеки")
        return False

def calculate_determinant(matrix):
    try:
        import numpy as np
        np_matrix = np.array(matrix, dtype=float)
        if np_matrix.shape[0] != np_matrix.shape[1]:
            return None
        
        determinant = np.linalg.det(np_matrix)
        return determinant
    except ImportError:
        print("Библиотека NumPy не установлена")
        if install_numpy_matplotlib():
            return calculate_determinant(matrix)
        return None
    except:
        return None

def plot_matrix(matrix, determinant):
    try:
        import matplotlib.pyplot as plt
        import numpy as np
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        np_matrix = np.array(matrix)
        im = ax1.matshow(np_matrix, cmap='viridis')
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                ax1.text(j, i, f'{matrix[i][j]:.1f}', ha='center', va='center', color='white')
        ax1.set_title('Матрица')
        ax1.set_xlabel('Столбцы')
        ax1.set_ylabel('Строки')
        
        ax2.bar(['Определитель'], [abs(determinant)], color='skyblue')
        ax2.set_title(f'Определитель матрицы: {determinant:.2f}')
        ax2.set_ylabel('Значение')
        ax2.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        plt.show()
        
    except ImportError:
        print("Библиотека Matplotlib не установлена")
        if install_numpy_matplotlib():
            plot_matrix(matrix, determinant)
    except Exception as e:
        print(f"Ошибка при построении графика: {e}")

def main():
    print("Вычисление определителя матрицы")
    print("=" * 40)
    
    while True:
        try:
            print("\nВведите матрицу построчно (числа через пробел)")
            print("Для завершения ввода введите 'end'")
            print("Для выхода введите 'exit'")
            
            matrix = []
            row_count = 0
            
            while True:
                row_input = input(f"Строка {row_count + 1}: ")
                
                if row_input.lower() == 'exit':
                    print("Выход из программы...")
                    return
                
                if row_input.lower() == 'end':
                    if len(matrix) > 0:
                        break
                    else:
                        print("Матрица не может быть пустой")
                        continue
                
                try:
                    row = list(map(float, row_input.split()))
                    if row_count > 0 and len(row) != len(matrix[0]):
                        print("Количество элементов должно совпадать с предыдущими строками")
                        continue
                    
                    matrix.append(row)
                    row_count += 1
                    
                except ValueError:
                    print("Ошибка: введите числа через пробел")
            
            if not matrix:
                continue
            
            determinant = calculate_determinant(matrix)
            
            if determinant is None:
                print("Ошибка: матрица должна быть квадратной")
                continue
            
            print(f"\nОпределитель матрицы: {determinant:.2f}")
            
            plot_matrix(matrix, determinant)
                
        except Exception as e:
            print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()