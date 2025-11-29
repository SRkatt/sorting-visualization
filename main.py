import os
import time
from algorithms.bubble_sort import bubble_sort_file
from algorithms.selection_sort import selection_sort_file
from algorithms.insertion_sort import insertion_sort_file
from algorithms.merge_sort import merge_sort_file
from algorithms.quick_sort import quick_sort_file
from utils.visualizer import create_sorting_animation, create_simple_visualization, create_comparison_chart
from utils.file_handler import read_numbers, save_numbers

def display_menu():
    """Отображает меню выбора алгоритмов"""
    print("\n" + "="*50)
    print("          СИСТЕМА ВИЗУАЛИЗАЦИИ СОРТИРОВОК")
    print("="*50)
    print("1. Пузырьковая сортировка")
    print("2. Сортировка выбором")
    print("3. Сортировка вставками")
    print("4. Сортировка слиянием")
    print("5. Быстрая сортировка")
    print("6. Сравнить все алгоритмы")
    print("7. Выход")
    print("="*50)

def get_user_choice():
    """Получает и проверяет выбор пользователя"""
    while True:
        try:
            choice = int(input("Выберите алгоритм (1-7): "))
            if 1 <= choice <= 7:
                return choice
            else:
                print("Пожалуйста, введите число от 1 до 7")
        except ValueError:
            print("Пожалуйста, введите корректное число")

def get_input_file():
    """Получает путь к файлу с числами от пользователя"""
    while True:
        file_path = input("Введите путь к файлу с числами (или 'input/numbers.txt' для теста): ").strip()
        
        if not file_path:
            file_path = "input/numbers.txt"
        
        # Создаем тестовый файл, если он не существует
        if file_path == "input/numbers.txt" and not os.path.exists(file_path):
            print("Создаю тестовый файл с числами...")
            os.makedirs("input", exist_ok=True)
            with open(file_path, "w") as f:
                f.write("5\n3\n8\n1\n2\n9\n4\n7\n6\n")
            print(f"Создан тестовый файл: {file_path}")
        
        if os.path.exists(file_path):
            numbers = read_numbers(file_path)
            if numbers:
                print(f"Загружено {len(numbers)} чисел из файла {file_path}")
                return file_path, numbers
            else:
                print(f"Файл {file_path} пуст или содержит некорректные данные")
        else:
            print(f"Файл {file_path} не найден")

def run_single_algorithm(choice, file_path, numbers):
    """Запускает выбранный алгоритм сортировки"""
    algorithms = {
        1: ("Пузырьковая сортировка", bubble_sort_file),
        2: ("Сортировка выбором", selection_sort_file),
        3: ("Сортировка вставками", insertion_sort_file),
        4: ("Сортировка слиянием", merge_sort_file),
        5: ("Быстрая сортировка", quick_sort_file)
    }
    
    algorithm_name, sort_function = algorithms[choice]
    
    print(f"\nЗапуск {algorithm_name}...")
    print(f"Исходный массив: {numbers}")
    
    # Замеряем время выполнения
    start_time = time.time()
    history, sorted_array = sort_function(file_path)
    end_time = time.time()
    
    execution_time = end_time - start_time
    
    if history and sorted_array:
        print(f"Отсортированный массив: {sorted_array}")
        print(f"Время выполнения: {execution_time:.4f} секунд")
        print(f"Количество шагов: {len(history)}")
        
        # Создаем визуализацию
        print("Создание визуализации...")

        # Создаем файлы (GIF и PNG)
        create_sorting_animation(history, algorithm_name)
        create_simple_visualization(history, algorithm_name)

        # Показываем текстовую анимацию в терминале
        from utils.visualizer import show_text_animation
        show_text_animation(history, algorithm_name)
        
        # Сохраняем результат
        output_file = f"output/sorted_{algorithm_name.replace(' ', '_').lower()}.txt"
        os.makedirs("output", exist_ok=True)
        if save_numbers(sorted_array, output_file):
            print(f"Результат сохранен в {output_file}")
        
        return execution_time
    else:
        print("Ошибка при выполнении сортировки")
        return None
def compare_all_algorithms(file_path, numbers):
    """Сравнивает все алгоритмы сортировки"""
    algorithms = [
        ("Пузырьковая", bubble_sort_file),
        ("Выбором", selection_sort_file),
        ("Вставками", insertion_sort_file),
        ("Слиянием", merge_sort_file),
        ("Быстрая", quick_sort_file)
    ]
    
    results = {}
    
    print("\n" + "="*50)
    print("      СРАВНЕНИЕ АЛГОРИТМОВ СОРТИРОВКИ")
    print("="*50)
    
    for name, sort_function in algorithms:
        print(f"\nЗапуск {name} сортировки...")
        
        # Замеряем время выполнения
        start_time = time.time()
        history, sorted_array = sort_function(file_path)
        end_time = time.time()
        
        execution_time = end_time - start_time
        
        if history and sorted_array:
            results[name] = execution_time
            print(f"  Время: {execution_time:.4f} секунд")
            print(f"  Шагов: {len(history)}")
        else:
            print(f"  Ошибка при выполнении {name} сортировки")
    
    # Создаем сравнительную диаграмму
    if results:
        create_comparison_chart(results, list(results.keys()))
        
        # Находим самый быстрый алгоритм
        fastest = min(results, key=results.get)
        print(f"\nСамый быстрый алгоритм: {fastest} ({results[fastest]:.4f} секунд)")
    
    return results

def main():
    """Основная функция программы"""
    print("Добро пожаловать в систему визуализации алгоритмов сортировки!")
    
    # Получаем файл с числами
    file_path, numbers = get_input_file()
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 7:
            print("Выход из программы. До свидания!")
            break
        elif choice == 6:
            # Сравнение всех алгоритмов
            compare_all_algorithms(file_path, numbers)
        else:
            # Запуск одного алгоритма
            run_single_algorithm(choice, file_path, numbers)
        
        input("\nНажмите Enter чтобы продолжить...")

if __name__ == "__main__":
    main()
