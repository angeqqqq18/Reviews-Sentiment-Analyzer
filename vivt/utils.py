import re
from config import EMOTIONAL_WORDS, SENTIMENT_LABELS

def find_emotional_words(text):
    """Поиск эмоциональных слов в тексте"""
    text_lower = text.lower()
    words = set(re.findall(r'\b[а-яёa-z]+\b', text_lower))
    
    found = {'positive': [], 'negative': []}
    
    for lang in ['ru', 'en']:
        for word in EMOTIONAL_WORDS['positive'][lang]:
            if word in words:
                found['positive'].append(word)
        for word in EMOTIONAL_WORDS['negative'][lang]:
            if word in words:
                found['negative'].append(word)
    
    return found

def format_result(analysis_result, emotional_words):
    """Форматирование результатов для вывода"""
    sentiment = analysis_result['sentiment']
    label = sentiment['label']
    score = sentiment['score']
    
    # Форматирование тональности
    if label in SENTIMENT_LABELS:
        text, emoji = SENTIMENT_LABELS[label]
    else:
        text, emoji = 'Неизвестно', '⚪'
    
    confidence = score * 100
    
    # Форматирование ключевых слов
    keywords_formatted = []
    if analysis_result['keywords']:
        for word, count in analysis_result['keywords'][:5]:
            keywords_formatted.append(f"'{word}' ({count})")
    
    return {
        'sentiment': {
            'text': text,
            'emoji': emoji,
            'confidence': f"{confidence:.1f}%"
        },
        'stats': analysis_result['stats'],
        'keywords': keywords_formatted,
        'emotional_words': emotional_words
    }

def generate_advice(analysis_result):
    """Генерация рекомендаций"""
    sentiment = analysis_result['sentiment']['label']
    score = analysis_result['sentiment']['score']
    
    advice = []
    
    if sentiment == 'NEGATIVE':
        advice.append("💡 Совет: Обратите внимание на негативные моменты")
        advice.append(f"Уверенность анализа: {score*100:.1f}%")
    elif sentiment == 'POSITIVE':
        advice.append("💡 Совет: Используйте положительный отзыв в рекламе")
        advice.append(f"Уверенность анализа: {score*100:.1f}%")
    else:
        advice.append("💡 Совет: Запросите более детальный отзыв")
    
    return advice