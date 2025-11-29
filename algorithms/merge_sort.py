from utils.file_handler import read_numbers

def merge_sort_with_steps(numbers):
    """
    Сортировка слиянием с сохранением шагов
    Возвращает историю шагов для визуализации
    """
    n = len(numbers)
    arr = numbers.copy()
    history = []
    
    # Сохраняем начальное состояние
    history.append({
        'array': arr.copy(),
        'left': None,
        'mid': None,
        'right': None,
        'merging': None,
        'description': 'Начальное состояние'
    })
    
    def merge(left_idx, mid, right_idx):
        nonlocal arr, history
        
        # Копируем левую и правую части
        left_vals = arr[left_idx:mid+1]
        right_vals = arr[mid+1:right_idx+1]
        
        i = j = 0
        k = left_idx
        
        # Сохраняем начало слияния
        history.append({
            'array': arr.copy(),
            'left': left_idx,
            'mid': mid,
            'right': right_idx,
            'merging': [left_idx, right_idx],
            'description': f'Начало слияния подмассивов [{left_idx}:{mid}] и [{mid+1}:{right_idx}]'
        })
        
        # Слияние двух отсортированных частей
        while i < len(left_vals) and j < len(right_vals):
            # Сохраняем сравнение элементов
            history.append({
                'array': arr.copy(),
                'left': left_idx,
                'mid': mid,
                'right': right_idx,
                'merging': [left_idx + i, mid + 1 + j],
                'description': f'Сравнение элементов {left_vals[i]} и {right_vals[j]}'
            })
            
            if left_vals[i] <= right_vals[j]:
                arr[k] = left_vals[i]
                i += 1
            else:
                arr[k] = right_vals[j]
                j += 1
            
            # Сохраняем состояние после помещения элемента
            history.append({
                'array': arr.copy(),
                'left': left_idx,
                'mid': mid,
                'right': right_idx,
                'merging': [k],
                'description': f'Элемент {arr[k]} помещен на позицию {k}'
            })
            
            k += 1
        
        # Копируем остатки из левой части
        while i < len(left_vals):
            arr[k] = left_vals[i]
            history.append({
                'array': arr.copy(),
                'left': left_idx,
                'mid': mid,
                'right': right_idx,
                'merging': [k],
                'description': f'Остаток из левой части {left_vals[i]} помещен на позицию {k}'
            })
            i += 1
            k += 1
        
        # Копируем остатки из правой части
        while j < len(right_vals):
            arr[k] = right_vals[j]
            history.append({
                'array': arr.copy(),
                'left': left_idx,
                'mid': mid,
                'right': right_idx,
                'merging': [k],
                'description': f'Остаток из правой части {right_vals[j]} помещен на позицию {k}'
            })
            j += 1
            k += 1
        
        # Сохраняем состояние после полного слияния
        history.append({
            'array': arr.copy(),
            'left': left_idx,
            'mid': mid,
            'right': right_idx,
            'merging': [left_idx, right_idx],
            'description': f'Завершено слияние подмассивов [{left_idx}:{mid}] и [{mid+1}:{right_idx}]'
        })
    
    def merge_sort_recursive(left, right):
        if left < right:
            mid = (left + right) // 2
            
            # Сохраняем разделение
            history.append({
                'array': arr.copy(),
                'left': left,
                'mid': mid,
                'right': right,
                'merging': None,
                'description': f'Разделение массива на [{left}:{mid}] и [{mid+1}:{right}]'
            })
            
            merge_sort_recursive(left, mid)
            merge_sort_recursive(mid + 1, right)
            merge(left, mid, right)
    
    # Запускаем рекурсивную сортировку
    merge_sort_recursive(0, n - 1)
    
    # Финальное состояние
    history.append({
        'array': arr.copy(),
        'left': None,
        'mid': None,
        'right': None,
        'merging': None,
        'description': 'Сортировка завершена'
    })
    
    return history, arr

# Функция для прямого вызова из main.py
def merge_sort_file(filename):
    """Сортировка слиянием с чтением из файла"""
    numbers = read_numbers(filename)
    if not numbers:
        return None, None
    return merge_sort_with_steps(numbers)

