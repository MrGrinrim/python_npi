class Shape:
    def area(self):
        return 0

class Square(Shape):
    def __init__(self, length):
        self.length = length
    
    def area(self):
        return self.length * self.length

def main():
    print("Калькулятор площади фигур")
    print("=" * 30)
    
    while True:
        try:
            choice = input("\n1 - Площадь Shape\n2 - Площадь Square\n3 - Выход\nВыберите действие: ")
            
            if choice == '3':
                print("Выход из программы...")
                break
            
            if choice == '1':
                shape = Shape()
                print(f"Площадь Shape: {shape.area()}")
            
            elif choice == '2':
                length = float(input("Введите длину стороны квадрата: "))
                square = Square(length)
                print(f"Площадь квадрата: {square.area()}")
            
            else:
                print("Неверный выбор")
                
        except ValueError:
            print("Ошибка: введите число")
        except Exception as e:
            print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()