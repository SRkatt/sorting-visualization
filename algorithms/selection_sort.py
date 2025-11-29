from utils.file_handler import read_numbers

def selection_sort_with_steps(numbers):
    """
    Сортировка выбором с сохранением шагов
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
        'current_min': None,
        'description': 'Начальное состояние'
    })
    
    for i in range(n):
        min_idx = i
        
        # Сохраняем начало поиска минимума
        history.append({
            'array': arr.copy(),
            'compared': None,
            'swapped': None,
            'current_min': min_idx,
            'description': f'Начало поиска минимума с позиции {i}'
        })
        
        for j in range(i + 1, n):
            # Сохраняем сравнение
            history.append({
                'array': arr.copy(),
                'compared': [min_idx, j],
                'swapped': None,
                'current_min': min_idx,
                'description': f'Сравнение элементов {min_idx} и {j}'
            })
            
            if arr[j] < arr[min_idx]:
                min_idx = j
                # Сохраняем новый минимум
                history.append({
                    'array': arr.copy(),
                    'compared': None,
                    'swapped': None,
                    'current_min': min_idx,
                    'description': f'Новый минимальный элемент найден на позиции {min_idx}'
                })
        
        # Если нашли элемент для обмена
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            # Сохраняем обмен
            history.append({
                'array': arr.copy(),
                'compared': None,
                'swapped': [i, min_idx],
                'current_min': None,
                'description': f'Обмен элементов {i} и {min_idx}'
            })
    
    # Финальное состояние
    history.append({
        'array': arr.copy(),
        'compared': None,
        'swapped': None,
        'current_min': None,
        'description': 'Сортировка завершена'
    })
    
    return history, arr

# Функция для прямого вызова из main.py
def selection_sort_file(filename):
    """Сортировка выбором с чтением из файла"""
    numbers = read_numbers(filename)
    if not numbers:
        return None, None
    return selection_sort_with_steps(numbers)
