import subprocess
import platform
import matplotlib
matplotlib.use('Agg')  # Используем бэкенд без графического интерфейса
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import os

def create_sorting_animation(history, algorithm_name):
    """
    Создает GIF-анимацию процесса сортировки и пытается ее открыть
    """
    if not history:
        print("Нет данных для визуализации")
        return
    
    print("Создание GIF-анимации...")
    
    # Используем бэкенд Agg
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import matplotlib.animation as animation
    import numpy as np
    
    # Создаем фигуру и оси
    fig, ax = plt.subplots(figsize=(10, 6))
    
    n = len(history[0]['array'])
    x = np.arange(n)
    
    def update(frame):
        ax.clear()
        step = history[frame]
        array = step['array']
        
        colors = ['lightblue'] * n
        if step.get('compared'):
            for idx in step['compared']:
                if idx < n: colors[idx] = 'yellow'
        if step.get('swapped'):
            for idx in step['swapped']:
                if idx < n: colors[idx] = 'red'
        if step.get('pivot') is not None:
            idx = step['pivot']
            if idx < n: colors[idx] = 'orange'
        if step.get('current_min') is not None:
            idx = step['current_min']
            if idx < n: colors[idx] = 'purple'
        if step.get('key_index') is not None:
            idx = step['key_index']
            if idx < n: colors[idx] = 'green'
        
        bars = ax.bar(x, array, color=colors, edgecolor='black')
        ax.set_title(f'{algorithm_name} - Шаг {frame}/{len(history)-1}')
        ax.set_ylim(0, max(array) * 1.1)
        
        return bars
    
    anim = animation.FuncAnimation(
        fig, update, frames=len(history), blit=False, repeat=False, interval=300
    )
    
    os.makedirs("output", exist_ok=True)
    output_file = f"output/{algorithm_name.replace(' ', '_').lower()}.gif"
    
    try:
        anim.save(output_file, writer='pillow', fps=3)
        print(f"✓ GIF создан: {output_file}")
        print(f"✓ Размер файла: {os.path.getsize(output_file)} байт")
        
        # Пытаемся открыть GIF
        print("Пытаюсь открыть GIF...")
        open_gif(output_file)
        
    except Exception as e:
        print(f"✗ Ошибка: {e}")
    
    plt.close(fig)

def open_gif(file_path):
    """Пытается открыть GIF файл с помощью системного просмотрщика"""
    try:
        # Пробуем разные команды для открытия изображения
        import subprocess
        import platform
        
        system = platform.system().lower()
        if system == 'linux':
            # Для Linux пробуем xdg-open (требует GUI)
            subprocess.Popen(['xdg-open', file_path])
            print("GIF должен открыться в просмотрщике по умолчанию.")
        elif system == 'darwin':  # macOS
            subprocess.Popen(['open', file_path])
        elif system == 'windows':
            os.startfile(file_path)
        else:
            print(f"Неизвестная ОС: {system}. Не могу открыть GIF.")
    except Exception as e:
        print(f"Не удалось открыть GIF: {e}")
        print("Скопируйте файл вручную на устройство с графическим интерфейсом.")


def show_text_animation(history, algorithm_name):
    """Показывает анимацию сортировки прямо в терминале"""
    if not history:
        return
    
    import time
    import os
    
    print(f"\n🎬 Запуск текстовой анимации: {algorithm_name}")
    print("Нажмите Ctrl+C для остановки\n")
    
    try:
        for i, step in enumerate(history):
            # Очищаем экран (работает в большинстве терминалов)
            os.system('clear')
            
            print(f"🔢 {algorithm_name} - Шаг {i+1}/{len(history)}")
            print(f"📝 {step['description']}")
            print("\n" + "="*50)
            
            array = step['array']
            n = len(array)
            
            # Визуализация в виде столбцов
            max_val = max(array) if array else 1
            scale = 20 / max_val  # Масштабируем для терминала
            
            for j, val in enumerate(array):
                bar_length = int(val * scale)
                bar = "█" * bar_length
                
                # Добавляем индикаторы
                indicators = []
                if step.get('compared') and j in step['compared']:
                    indicators.append("🟡 СРАВНЕНИЕ")
                if step.get('swapped') and j in step['swapped']:
                    indicators.append("🔴 ОБМЕН")
                if step.get('pivot') == j:
                    indicators.append("🟠 ОПОРНЫЙ")
                if step.get('current_min') == j:
                    indicators.append("🟣 МИНИМАЛЬНЫЙ")
                if step.get('key_index') == j:
                    indicators.append("🟢 КЛЮЧЕВОЙ")
                
                indicator_text = " | " + ", ".join(indicators) if indicators else ""
                
                print(f"{j:2d}: {bar} {val:6.1f}{indicator_text}")
            
            print("="*50)
            print(f"📊 Всего элементов: {n}")
            
            # Пауза между шагами (кроме последнего)
            if i < len(history) - 1:
                time.sleep(0.5)
        
        print("\n✅ Сортировка завершена!")
        
    except KeyboardInterrupt:
        print("\n⏹️ Анимация остановлена пользователем")



def create_simple_visualization(history, algorithm_name):
    """
    Простая визуализация начального и конечного состояния
    """
    if not history:
        return
    
    # Создаем график с двумя subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Начальное состояние
    initial = history[0]['array']
    x = np.arange(len(initial))
    ax1.bar(x, initial, color='lightblue', edgecolor='black')
    ax1.set_title('Начальное состояние')
    ax1.set_xlabel('Индекс')
    ax1.set_ylabel('Значение')
    
    # Конечное состояние
    final = history[-1]['array']
    ax2.bar(x, final, color='lightgreen', edgecolor='black')
    ax2.set_title('Отсортированный массив')
    ax2.set_xlabel('Индекс')
    ax2.set_ylabel('Значение')
    
    plt.suptitle(f'Алгоритм: {algorithm_name}')
    plt.tight_layout()
    
    # Сохраняем изображение
    os.makedirs("output", exist_ok=True)
    plt.savefig(f"output/{algorithm_name.replace(' ', '_').lower()}_comparison.png")
    print(f"Визуализация сохранена как output/{algorithm_name.replace(' ', '_').lower()}_comparison.png")
    plt.close(fig)

def create_comparison_chart(results, algorithms):
    """
    Создает сравнительную диаграмму эффективности алгоритмов
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Создаем столбцы
    bars = ax.bar(algorithms, [results.get(algo, 0) for algo in algorithms])
    
    # Настройки графика
    ax.set_title('Сравнение времени выполнения алгоритмов сортировки', fontsize=16)
    ax.set_ylabel('Время выполнения (секунды)', fontsize=12)
    
    # Добавляем значения на столбцы
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.4f}s', ha='center', va='bottom')
    
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Сохраняем диаграмму
    os.makedirs("output", exist_ok=True)
    plt.savefig("output/algorithms_comparison.png")
    print("Диаграмма сравнения сохранена как output/algorithms_comparison.png")
    plt.close(fig)

