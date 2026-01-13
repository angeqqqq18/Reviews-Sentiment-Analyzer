# Конфигурация приложения
MODEL_CONFIG = {
    'ru_model': "blanchefort/rubert-base-cased-sentiment",
    'en_model': "distilbert-base-uncased-finetuned-sst-2-english",
    'max_length': 512,
    'truncation': True
}

STOP_WORDS_RU = {
    'это', 'как', 'так', 'для', 'что', 'или', 'был', 'быть', 'была',
    'были', 'есть', 'мне', 'меня', 'тут', 'где', 'очень', 'более'
}

STOP_WORDS_EN = {
    'the', 'is', 'are', 'was', 'were', 'been', 'be', 'have', 'has',
    'had', 'do', 'does', 'did', 'will', 'would', 'could'
}

EMOTIONAL_WORDS = {
    'positive': {
        'ru': ['отлично', 'прекрасно', 'замечательно', 'супер', 'хорошо'],
        'en': ['excellent', 'great', 'good', 'amazing', 'perfect']
    },
    'negative': {
        'ru': ['плохо', 'ужасно', 'отвратительно', 'кошмар', 'провал'],
        'en': ['terrible', 'bad', 'awful', 'horrible', 'worst']
    }
}

SENTIMENT_LABELS = {
    'POSITIVE': ('😊 Позитивный', '🟢'),
    'NEGATIVE': ('😞 Негативный', '🔴'),
    'NEUTRAL': ('😐 Нейтральный', '🟡')
}