# ЦЕ СИНХРОННА ВЕРСІЯ ДЛЯ DOCKER (PYTHON <= 3.12)

from googletrans import Translator, LANGUAGES

def TransLate(str_text, lang):
    """
    Функція для перекладу тексту. (Синхронна версія)
    """
    try:
        translator = Translator()
        
        dest_lang_code = ''
        if lang.lower() in LANGUAGES:
            dest_lang_code = lang.lower()
        # Використовуємо .title() для назв, оскільки в старій 
        # бібліотеці вони були з великої літери
        elif lang.title() in LANGUAGES.values():
            for code, name in LANGUAGES.items():
                if name == lang.title():
                    dest_lang_code = code
                    break
        else:
            return f"Помилка: Мова '{lang}' не знайдена або не підтримується."

        translation = translator.translate(str_text, dest=dest_lang_code)
        return translation.text
        
    except Exception as e:
        return f"Помилка під час перекладу: {e}"

def LangDetect(txt):
    """
    Функція, яка повертає мову тексту txt і його confidence. (Синхронна версія)
    """
    try:
        translator = Translator()
        detection = translator.detect(txt)
        # Форматуємо як у прикладі
        return f"Detected(lang={detection.lang}, confidence={detection.confidence})"
    except Exception as e:
        return f"Помилка визначення мови: {e}"

def CodeLang(lang):
    """
    Функція пошуку коду/назви. (Синхронна версія)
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
        if lang_lower_name in LANGUAGES.values():
            for code, name in LANGUAGES.items():
                if name == lang_lower_name:
                    return code # Повертаємо 'en'
        
        # 3. Якщо нічого не знайдено
        return f"Помилка: Мова або код '{lang}' не знайдені."
        
    except Exception as e:
        return f"Помилка пошуку мови/коду: {e}"
# --- Приклад коду для перевірки ---
if __name__ == "__main__":
    txt = "Доброго дня. Як справи?"
    lang = "en"
    
    print("--- Початок виконання (Docker/Sync) ---")
    print(f"Оригінал: {txt}")
    
    print(f"Визначення мови: {LangDetect(txt)}")
    
    print(f"Переклад ({lang}): {TransLate(txt, lang)}")
    
    print(f"Пошук за кодом ('En'): {CodeLang('En')}")
    
    print(f"Пошук за назвою ('English'): {CodeLang('English')}")
    print("--- Кінець виконання ---")
