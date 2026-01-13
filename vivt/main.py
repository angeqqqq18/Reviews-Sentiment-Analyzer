from install import install_requirements
from analyzer import SentimentAnalyzer
from utils import find_emotional_words, format_result, generate_advice
from cli import get_user_choice, input_text_manual, input_from_file, use_example, display_results

def main():
    try:
        # Установка зависимостей
        install_requirements()
        
        print("\n" + "=" * 50)
        print("   АНАЛИЗАТОР ТОНАЛЬНОСТИ ОТЗЫВОВ")
        print("=" * 50)
        
        # Инициализация анализатора
        analyzer = SentimentAnalyzer()
        
        # Получение текста
        choice = get_user_choice()
        
        if choice == "1":
            text = input_text_manual()
        elif choice == "2":
            text = input_from_file()
            if text is None:
                print("\n🚫 Программа завершена из-за ошибки с файлом")
                return
        elif choice == "3":
            text = use_example()
        else:
            print("❌ Неверный выбор")
            return
        
        if not text or not text.strip():
            print("❌ Текст пустой!")
            return
        
        # Анализ
        print("\n🔍 Анализ текста...")
        analysis_result = analyzer.analyze(text)
        
        if not analysis_result:
            print("❌ Не удалось проанализировать текст")
            return
        
        # Дополнительный анализ
        emotional_words = find_emotional_words(text)
        
        # Форматирование
        formatted_result = format_result(analysis_result, emotional_words)
        
        # Рекомендации
        advice = generate_advice(analysis_result)
        
        # Вывод
        display_results(formatted_result, advice)
        
        print("\n" + "=" * 50)
        print("✅ Анализ завершен!")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n❌ Произошла ошибка: {e}")
        print("Попробуйте запустить программу снова")

if __name__ == "__main__":
    main()