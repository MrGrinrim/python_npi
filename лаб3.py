def generate_values_list(input_dict):
    return [value for value in input_dict.values()]

def main():
    print("Генератор значений из словаря")
    print("=" * 40)
    
    while True:
        try:
            input_str = input("\nВведите пары ключ:значение через запятую (или 'exit' для выхода): ")
            
            if input_str.lower() == 'exit':
                print("Выход из программы...")
                break
            
            pairs = [pair.strip() for pair in input_str.split(',')]
            
            input_dict = {}
            for pair in pairs:
                if ':' in pair:
                    key, value = pair.split(':', 1)
                    key = key.strip()
                    value = value.strip()
                    
                    try:
                        if value.isdigit():
                            input_dict[key] = int(value)
                        elif value.replace('.', '', 1).isdigit():
                            input_dict[key] = float(value)
                        else:
                            input_dict[key] = value
                    except:
                        input_dict[key] = value
            
            result_list = generate_values_list(input_dict)
            
            print(f"\nИсходный словарь: {input_dict}")
            print(f"Список значений: {result_list}")
            
        except Exception as e:
            print(f"Ошибка: {e}. Попробуйте еще раз.")

if __name__ == "__main__":
    main()