import asyncio
from googletrans import Translator, LANGUAGES

# Всі функції 'async', оскільки бібліотека асинхронна
async def TransLate(str_text, lang):
    """
    Функція для перекладу тексту. (Асинхронна версія)
    """
    try:
        translator = Translator()
        
        dest_lang_code = ''
        if lang.lower() in LANGUAGES:
            dest_lang_code = lang.lower()
        elif lang.title() in LANGUAGES.values():
            for code, name in LANGUAGES.items():
                if name == lang.title():
                    dest_lang_code = code
                    break
        else:
            return f"Помилка: Мова '{lang}' не знайдена або не підтримується."

        # Використовуємо 'await' для асинхронного виклику
        translation = await translator.translate(str_text, dest=dest_lang_code)
        return translation.text
        
    except Exception as e:
        return f"Помилка під час перекладу: {e}"

async def LangDetect(txt):
    """
    Функція, яка повертає мову тексту txt і його confidence. (Асинхронна версія)
    """
    try:
        translator = Translator()
        # Використовуємо 'await'
        detection = await translator.detect(txt)
        return f"Detected(lang={detection.lang}, confidence={detection.confidence})"
    except Exception as e:
        return f"Помилка визначення мови: {e}"

def CodeLang(lang):
    """
    Ця функція не взаємодіє з бібліотекою,
    тому вона залишається звичайною (синхронною).
    (Виправлена версія)
    """
    try:
        # 1. Шукаємо за кодом (наприклад, 'en', 'En', 'EN')
        lang_lower = lang.lower()
        if lang_lower in LANGUAGES:
            # Повертаємо назву з капіталізацією, як у прикладі ('English')
            return LANGUAGES[lang_lower].title()
            
        # 2. Шукаємо за назвою (наприклад, 'English', 'english')
        # Приводимо вхідну назву до нижнього регістру для порівняння
        lang_lower_name = lang.lower() 
        
        # `LANGUAGES` - це {'en': 'english', 'uk': 'ukrainian', ...}
        # Нам треба перевірити, чи є 'english' серед значень
        if lang_lower_name in LANGUAGES.values():
            for code, name in LANGUAGES.items():
                # Порівнюємо 'english' == 'english'
                if name == lang_lower_name:
                    return code # Повертаємо 'en'
        
        # 3. Якщо нічого не знайдено
        return f"Помилка: Мова або код '{lang}' не знайдені."
        
    except Exception as e:
        return f"Помилка пошуку мови/коду: {e}"
    """
    Ця функція не взаємодіє з бібліотекою,
    тому вона залишається звичайною (синхронною).
    """
    try:
        lang_lower = lang.lower()
        if lang_lower in LANGUAGES:
            return LANGUAGES[lang_lower].title()
            
        lang_title = lang.title()
        if lang_title in LANGUAGES.values():
            for code, name in LANGUAGES.items():
                if name == lang_title:
                    return code
        
        return f"Помилка: Мова або код '{lang}' не знайдені."
        
    except Exception as e:
        return f"Помилка пошуку мови/коду: {e}"

# --- Головна функція для запуску асинхронного коду ---
async def main():
    txt = "Доброго дня. Як справи?"
    lang = "en"
    
    print("--- Початок виконання (async) ---")
    print(f"Оригінал: {txt}")
    
    # Отримуємо результати асинхронних функцій
    detect_result = await LangDetect(txt)
    translate_result = await TransLate(txt, lang)
    
    print(f"Визначення мови: {detect_result}")
    print(f"Переклад ({lang}): {translate_result}")
    
    # Синхронні функції викликаються як зазвичай
    print(f"Пошук за кодом ('En'): {CodeLang('En')}")
    print(f"Пошук за назвою ('English'): {CodeLang('English')}")
    print("--- Кінець виконання ---")

# --- Спеціальний запуск для 'main' ---
if __name__ == "__main__":
    # asyncio.run() - це те, що запускає весь наш асинхронний код
    asyncio.run(main())