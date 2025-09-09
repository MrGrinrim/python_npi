from datetime import datetime

def get_days_difference_from_console():


    date1_str = input("Введите первую дату (формат: ГГГГ-ММ-ДД ЧЧ:ММ:СС): ")

    date2_str = input("Введите вторую дату (формат: ГГГГ-ММ-ДД ЧЧ:ММ:СС): ")
    
    try:

        date1 = datetime.strptime(date1_str, "%Y-%m-%d %H:%M:%S")
        date2 = datetime.strptime(date2_str, "%Y-%m-%d %H:%M:%S")
        

        difference = abs(date1 - date2)
        return difference.days
        
    except ValueError:
        print("Ошибка: Неверный формат даты. Используйте ГГГГ-ММ-ДД ЧЧ:ММ:СС")
        return None

result = get_days_difference_from_console()
if result is not None:
    print(f"Разница в днях: {result}")