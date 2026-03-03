import pandas as pd
import matplotlib.pyplot as plt

def solve_task_5():
    print("--- Аналіз датасету Титанік ---")
    
    # 1. Завантаження даних. 
    # Читаємо за прямим посиланням з репозиторію. 
    # Якщо файл лежить у твоїй папці, просто зміни url на 'titanic.csv'
    url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
    
    try:
        df = pd.read_csv(url)
    except Exception as e:
        print(f"Помилка завантаження файлу: {e}")
        return

    # 1) Загальна інформація про базу даних
    print("\n=== 1) Загальна інформація про DataFrame ===")
    df.info()

    # 2) Перші 5 та останні 10 записів
    print("\n=== 2) Перші 5 записів ===")
    print(df.head(5))
    
    print("\n=== 2) Останні 10 записів ===")
    print(df.tail(10))

    # 3) Тільки ті, хто вижив, у окремому DataFrame
    print("\n=== 3) Збереження інформації про тих, хто вижив ===")
    survivors_df = df[df['Survived'] == 1].copy()
    print(f"Кількість пасажирів, що вижили: {len(survivors_df)}")

    # 4) Кількість людей, які вижили, за класами білетів
    print("\n=== 4) Вижили за класами білетів ===")
    # Рахуємо кількість унікальних значень у колонці Pclass і сортуємо за індексом (1, 2, 3)
    class_survival = survivors_df['Pclass'].value_counts().sort_index()
    for pclass, count in class_survival.items():
        print(f"Клас {pclass}: {count} людей")

    # 5) Секторна діаграма (вікові групи тих, хто вижив)
    print("\n=== 5) Генерація секторної діаграми... ===")
    
    # Визначаємо межі вікових категорій (bins) та їхні назви (labels)
    # Діти (0-12), Підлітки (13-17), Молодь (18-35), Працездатні (36-59), Пенсіонери (60+)
    bins = [0, 12, 17, 35, 59, 150]
    labels = ['Діти (0-12)', 'Підлітки (13-17)', 'Молодь (18-35)', 'Працездатні (36-59)', 'Пенсіонери (60+)']
    
    # Додаємо нову колонку AgeGroup до нашого DataFrame з тими, хто вижив
    survivors_df['AgeGroup'] = pd.cut(survivors_df['Age'], bins=bins, labels=labels)
    
    # Рахуємо кількість пасажирів у кожній віковій групі
    age_counts = survivors_df['AgeGroup'].value_counts()
    
    # Видаляємо групи, де 0 осіб, щоб діаграма виглядала охайно
    age_counts = age_counts[age_counts > 0]

    # Побудова графіка
    plt.figure(figsize=(9, 7))
    plt.pie(
        age_counts, 
        labels=age_counts.index, 
        autopct='%1.1f%%', # Формат відсотків (один знак після коми)
        startangle=140, 
        colors=['#ff9999','#66b3ff','#99ff99','#ffcc99','#c2c2f0'],
        wedgeprops={'edgecolor': 'black'}
    )
    plt.title('Вікові категорії пасажирів, що вижили на Титаніку', fontsize=14)
    plt.axis('equal') # Забезпечує правильну форму кола
    
    print("Графік відкрито у новому вікні. Закрийте його, щоб завершити роботу програми.")
    
    plt.show()

if __name__ == "__main__":
    solve_task_5()