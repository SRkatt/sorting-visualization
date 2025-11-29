from utils.file_handler import read_numbers

def insertion_sort_with_steps(numbers):
    """
    Сортировка вставками с сохранением шагов
    Возвращает историю шагов для визуализации
    """
    n = len(numbers)
    arr = numbers.copy()
    history = []
    
    # Сохраняем начальное состояние
    history.append({
        'array': arr.copy(),
        'key_index': None,
        'compared': None,
        'shifted': None,
        'description': 'Начальное состояние'
    })
    
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        
        # Сохраняем выбранный ключевой элемент
        history.append({
            'array': arr.copy(),
            'key_index': i,
            'compared': None,
            'shifted': None,
            'description': f'Выбран ключевой элемент {key} на позиции {i}'
        })
        
        # Перемещаем элементы, которые больше key
        while j >= 0 and arr[j] > key:
            # Сохраняем сравнение
            history.append({
                'array': arr.copy(),
                'key_index': i,
                'compared': [j, j + 1],
                'shifted': None,
                'description': f'Сравнение: {arr[j]} > {key} - сдвигаем'
            })
            
            # Сдвигаем элемент
            arr[j + 1] = arr[j]
            
            # Сохраняем сдвиг
            history.append({
                'array': arr.copy(),
                'key_index': i,
                'compared': None,
                'shifted': [j, j + 1],
                'description': f'Сдвиг элемента {arr[j]} с позиции {j} на {j + 1}'
            })
            
            j -= 1
        
        # Вставляем key на правильную позицию
        arr[j + 1] = key
        
        # Сохраняем вставку
        history.append({
            'array': arr.copy(),
            'key_index': j + 1,
            'compared': None,
            'shifted': None,
            'description': f'Вставка ключевого элемента {key} на позицию {j + 1}'
        })
    
    # Финальное состояние
    history.append({
        'array': arr.copy(),
        'key_index': None,
        'compared': None,
        'shifted': None,
        'description': 'Сортировка завершена'
    })
    
    return history, arr

# Функция для прямого вызова из main.py
def insertion_sort_file(filename):
    """Сортировка вставками с чтением из файла"""
    numbers = read_numbers(filename)
    if not numbers:
        return None, None
    return insertion_sort_with_steps(numbers)

