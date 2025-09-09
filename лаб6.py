import sqlite3

def get_records_by_field(table_name, field_name):
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        
        cursor.execute(f"SELECT * FROM {table_name}")
        records = cursor.fetchall()
        column_names = [description[0] for description in cursor.description]
        
        conn.close()
        
        if field_name not in column_names:
            return None
        
        field_index = column_names.index(field_name)
        field_values = [record[field_index] for record in records]
        
        return field_values
        
    except sqlite3.Error:
        return None

def main():
    print("Работа с базой данных SQLite")
    print("=" * 40)
    
    while True:
        try:
            table_name = input("\nВведите название таблицы (или 'exit' для выхода): ")
            
            if table_name.lower() == 'exit':
                print("Выход из программы...")
                break
            
            field_name = input("Введите имя поля: ")
            
            result = get_records_by_field(table_name, field_name)
            
            if result is None:
                print("Ошибка: таблица или поле не найдены, либо ошибка базы данных")
            else:
                print(f"\nЗначения поля '{field_name}' из таблицы '{table_name}':")
                for i, value in enumerate(result, 1):
                    print(f"{i}. {value}")
                print(f"\nВсего записей: {len(result)}")
                
        except Exception as e:
            print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()