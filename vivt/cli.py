import os

def get_user_choice():
    """Получение выбора пользователя"""
    print("=" * 50)
    print("ВЫБЕРИТЕ СПОСОБ ВВОДА:")
    print("1. Ввести текст")
    print("2. Загрузить из файла")
    print("3. Использовать пример")
    
    choice = input("👉 Ваш выбор (1/2/3): ").strip()
    return choice

def input_text_manual():
    """Ручной ввод текста"""
    print("\n" + "=" * 50)
    print("Введите текст (дважды Enter для завершения):")
    
    lines = []
    empty_count = 0
    
    while empty_count < 2:
        line = input()
        if line == "":
            empty_count += 1
        else:
            empty_count = 0
            lines.append(line)
    
    return "\n".join(lines)

def input_from_file():
    """Ввод из файла"""
    filename = input("\n📁 Введите имя файла: ").strip()
    
    # Проверяем разные варианты имени файла
    possible_files = [
        filename,
        f"{filename}.txt",
        f"files/{filename}",
        f"files/{filename}.txt"
    ]
    
    content = None
    for filepath in possible_files:
        if os.path.exists(filepath):
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                print(f"✅ Файл найден: {filepath}")
                break
            except Exception as e:
                print(f"❌ Ошибка чтения файла: {e}")
                return None
    
    if content is None:
        print("❌ Файл не найден. Проверьте:")
        print("  1. Правильность имени файла")
        print("  2. Что файл находится в папке с программой")
        print("  3. Попробуйте указать полный путь к файлу")
    
    return content

def use_example():
    """Использование примера"""
    example = """Заказывал пиццу в этой доставке. 
    Пицца вкусная, доставка быстрая. 
    Единственный минус - забыли салфетки. 
    В целом рекомендую!"""
    
    print(f"\n📄 Пример отзыва:\n{example}\n")
    return example

def display_results(formatted_result, advice):
    """Вывод результатов"""
    print("\n" + "=" * 50)
    print("📊 РЕЗУЛЬТАТЫ:")
    print("=" * 50)
    
    # Тональность
    sentiment = formatted_result['sentiment']
    print(f"\n{sentiment['emoji']} Тональность: {sentiment['text']}")
    print(f"   Уверенность: {sentiment['confidence']}")
    
    # Статистика
    stats = formatted_result['stats']
    print(f"\n📈 Статистика:")
    print(f"   • Слов: {stats['words']}")
    print(f"   • Символов: {stats['chars']}")
    
    # Ключевые слова
    if formatted_result['keywords']:
        print(f"\n🔑 Ключевые слова:")
        for kw in formatted_result['keywords']:
            print(f"   • {kw}")
    
    # Эмоциональные слова
    emotional = formatted_result['emotional_words']
    if emotional['positive']:
        print(f"\n✅ Позитивные слова: {', '.join(emotional['positive'][:3])}")
    if emotional['negative']:
        print(f"\n❌ Негативные слова: {', '.join(emotional['negative'][:3])}")
    
    # Рекомендации
    print("\n" + "=" * 50)
    print("💡 РЕКОМЕНДАЦИИ:")
    print("=" * 50)
    for item in advice:
        print(f"   {item}")