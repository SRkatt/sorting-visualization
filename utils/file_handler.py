def read_numbers(filename):
    """
    Читает числа из текстового файла
    Поддерживает целые, дробные и отрицательные числа
    """
    try:
        with open(filename, 'r') as f:
            numbers = []
            for line in f:
                stripped = line.strip()
                if stripped:
                    # Поддержка целых, дробных и отрицательных чисел
                    temp = stripped.replace('-', '', 1)
                    if temp.replace('.', '', 1).isdigit() or temp == '':
                        try:
                            numbers.append(float(stripped))
                        except ValueError:
                            continue
            return numbers
    except FileNotFoundError:
        print(f"Ошибка: Файл {filename} не найден")
        return []
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return []

def save_numbers(numbers, filename):
    """
    Сохраняет список чисел в файл
    """
    try:
        with open(filename, 'w') as f:
            for number in numbers:
                f.write(f"{number}\n")
        return True
    except Exception as e:
        print(f"Ошибка при сохранении файла: {e}")
        return False

def save_sorting_steps(steps, filename):
    """
    Сохраняет историю шагов сортировки в файл (для отладки)
    """
    try:
        with open(filename, 'w') as f:
            for i, step in enumerate(steps):
                f.write(f"Шаг {i}: {step['description']}\n")
                f.write(f"Массив: {step['array']}\n")
                if step.get('compared'):
                    f.write(f"Сравниваются: {step['compared']}\n")
                if step.get('swapped'):
                    f.write(f"Обмен: {step['swapped']}\n")
                f.write("\n")
        return True
    except Exception as e:
        print(f"Ошибка при сохранении шагов: {e}")
        return False
