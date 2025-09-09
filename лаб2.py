def main():
  
    n = int(input("Сколько чисел вы хотите ввести? "))
    
    integers = []    
    floats = []     
    
    for i in range(n):
        while True:
            try:
                num = float(input(f"Введите число {i+1}: "))
                break
            except ValueError:
                print("Пожалуйста, введите число!")
        
        
        if num.is_integer():
            integers.append(int(num)) 
        else:
            floats.append(num)         
    
    
    print("\n" + "="*40)
    print(f"Целые числа ({len(integers)}): {integers}")
    print(f"Дробные числа ({len(floats)}): {floats}")


if __name__ == "__main__":
    main()