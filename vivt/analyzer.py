import re
from transformers import pipeline
from collections import Counter
from config import MODEL_CONFIG, STOP_WORDS_RU, STOP_WORDS_EN

class SentimentAnalyzer:
    def __init__(self, model_type='ru'):
        """Инициализация анализатора"""
        print("🔄 Загрузка нейросети...")
        try:
            if model_type == 'ru':
                model_name = MODEL_CONFIG['ru_model']
            else:
                model_name = MODEL_CONFIG['en_model']
            
            self.analyzer = pipeline(
                "sentiment-analysis",
                model=model_name,
                truncation=MODEL_CONFIG['truncation'],
                max_length=MODEL_CONFIG['max_length']
            )
            print("✅ Нейросеть загружена!")
        except Exception as e:
            print(f"Ошибка: {e}")
            raise
    
    def analyze(self, text):
        """Основной анализ текста"""
        if not text.strip():
            return None
        
        # Тональность
        sentiment = self._analyze_sentiment(text)
        
        # Ключевые слова
        keywords = self._extract_keywords(text)
        
        # Статистика
        stats = {
            'words': len(text.split()),
            'chars': len(text),
            'sentences': len(re.split(r'[.!?]+', text))
        }
        
        return {
            'sentiment': sentiment,
            'keywords': keywords,
            'stats': stats
        }
    
    def _analyze_sentiment(self, text):
        """Анализ тональности"""
        chunks = self._split_text(text, max_length=400)
        results = []
        
        for chunk in chunks:
            try:
                result = self.analyzer(chunk)[0]
                results.append(result)
            except:
                continue
        
        if not results:
            return {'label': 'NEUTRAL', 'score': 0.5}
        
        # Агрегация результатов
        return self._aggregate_results(results)
    
    def _split_text(self, text, max_length=400):
        """Разбивка длинного текста"""
        sentences = re.split(r'[.!?]+', text)
        chunks = []
        current = ""
        
        for sentence in sentences:
            if len(current) + len(sentence) < max_length:
                current += sentence + ". "
            else:
                if current:
                    chunks.append(current.strip())
                current = sentence + ". "
        
        if current:
            chunks.append(current.strip())
        
        return chunks if chunks else [text[:max_length]]
    
    def _aggregate_results(self, results):
        """Объединение результатов по частям"""
        pos_score = sum(r['score'] for r in results if 'POSITIVE' in r['label'].upper())
        neg_score = sum(r['score'] for r in results if 'NEGATIVE' in r['label'].upper())
        
        if pos_score > neg_score:
            return {'label': 'POSITIVE', 'score': pos_score / len(results)}
        elif neg_score > pos_score:
            return {'label': 'NEGATIVE', 'score': neg_score / len(results)}
        else:
            return {'label': 'NEUTRAL', 'score': 0.5}
    
    def _extract_keywords(self, text):
        """Извлечение ключевых слов"""
        words = re.findall(r'\b[а-яёa-z]{3,}\b', text.lower())
        all_stop_words = STOP_WORDS_RU.union(STOP_WORDS_EN)
        filtered = [w for w in words if w not in all_stop_words]
        
        word_freq = Counter(filtered)
        return word_freq.most_common(10)