from utils.file_handler import read_numbers

def bubble_sort_with_steps(numbers):
    """
    Пузырьковая сортировка с сохранением шагов
    Возвращает историю шагов для визуализации
    """
    n = len(numbers)
    arr = numbers.copy()
    history = []
    
    # Сохраняем начальное состояние
    history.append({
        'array': arr.copy(),
        'compared': None,
        'swapped': None,
        'description': 'Начальное состояние'
    })
    
    for i in range(n):
        for j in range(0, n - i - 1):
            # Сохраняем состояние перед сравнением
            history.append({
                'array': arr.copy(),
                'compared': [j, j + 1],
                'swapped': None,
                'description': f'Сравнение элементов {j} и {j + 1}'
            })
            
            if arr[j] > arr[j + 1]:
                # Обмен элементов
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                
                # Сохраняем состояние после обмена
                history.append({
                    'array': arr.copy(),
                    'compared': [j, j + 1],
                    'swapped': [j, j + 1],
                    'description': f'Обмен элементов {j} и {j + 1}'
                })
    
    # Финальное состояние
    history.append({
        'array': arr.copy(),
        'compared': None,
        'swapped': None,
        'description': 'Сортировка завершена'
    })
    
    return history, arr

# Функция для прямого вызова из main.py
def bubble_sort_file(filename):
    """Сортировка пузырьком с чтением из файла"""
    numbers = read_numbers(filename)
    if not numbers:
        return None, None
    return bubble_sort_with_steps(numbers)

