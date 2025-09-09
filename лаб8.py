import os
import sys

def install_pillow():
    try:
        import pip
        print("Установка библиотеки Pillow...")
        os.system(f'"{sys.executable}" -m pip install Pillow')
        print("Библиотека Pillow успешно установлена!")
        return True
    except Exception:
        print("Не удалось установить библиотеку Pillow")
        return False

def rotate_image(image_path):
    try:
        if not os.path.exists(image_path):
            return False
        
        from PIL import Image
        image = Image.open(image_path)
        rotated_image = image.rotate(90, expand=True)
        rotated_image.save(image_path)
        return True
        
    except ImportError:
        print("Библиотека Pillow не установлена")
        if install_pillow():
            return rotate_image(image_path)
        return False
    except Exception:
        return False

def main():
    print("Поворот изображения на 90 градусов")
    print("=" * 40)
    
    while True:
        try:
            image_path = input("\nВведите путь к изображению (или 'exit' для выхода): ")
            
            if image_path.lower() == 'exit':
                print("Выход из программы...")
                break
            
            result = rotate_image(image_path)
            
            if result:
                print("Изображение успешно повернуто и сохранено")
            else:
                print("Ошибка: не удалось обработать изображение")
                
        except Exception as e:
            print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()