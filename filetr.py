import asyncio
import json
import os
import importlib
import inspect


def count_sentences(text):
    sentence_endings = ['.', '!', '?']
    count = 0
    for char in text:
        if char in sentence_endings:
            count += 1
    return count


def read_text_with_limits(file_path, max_chars=None, max_words=None, max_sentences=None):
    with open(file_path, 'r', encoding='utf-8') as f:
        full_text = f.read()

    text = full_text
    reason = "кінець файлу"

    if max_chars and len(text) > max_chars:
        text = full_text[:max_chars]
        reason = f"ліміт символів ({max_chars})"

    if max_words:
        words = text.split()
        if len(words) > max_words:
            text = ' '.join(words[:max_words])
            reason = f"ліміт слів ({max_words})"

    if max_sentences:
        sentences_count = 0
        for i, char in enumerate(text):
            if char in ['.', '!', '?']:
                sentences_count += 1
                if sentences_count >= max_sentences:
                    text = text[:i+1]
                    reason = f"ліміт речень ({max_sentences})"
                    break

    return text, full_text, reason


async def main():
    try:
        with open('config.json', 'r', encoding='utf-8') as f:
            config = json.load(f)
    except Exception as e:
        print(f"Помилка завантаження конфігурації: {e}")
        return

    input_file = config.get('input_file')
    target_lang = config.get('target_language')
    module_name = config.get('module')
    output_mode = config.get('output', 'screen')
    max_chars = config.get('max_chars')
    max_words = config.get('max_words')
    max_sentences = config.get('max_sentences')

    print("=" * 70)
    print("ІНФОРМАЦІЯ ПРО ФАЙЛ")
    print("=" * 70)

    if not os.path.exists(input_file):
        print(f"Помилка: Файл '{input_file}' не знайдено!")
        return

    try:
        file_size = os.path.getsize(input_file)

        with open(input_file, 'r', encoding='utf-8') as f:
            full_content = f.read()

        char_count = len(full_content)
        word_count = len(full_content.split())
        sentence_count = count_sentences(full_content)

        module = importlib.import_module(f'translator_package.{module_name}')

        if inspect.iscoroutinefunction(module.LangDetect):
            detected_lang = await module.LangDetect(full_content[:200], "lang")
        else:
            detected_lang = module.LangDetect(full_content[:200], "lang")

        print(f"Назва файлу: {input_file}")
        print(f"Розмір файлу: {file_size} байт")
        print(f"Символів: {char_count}")
        print(f"Слів: {word_count}")
        print(f"Речень: {sentence_count}")
        print(f"Виявлена мова: {detected_lang}")

    except Exception as e:
        print(f"Помилка читання файлу: {e}")
        return

    print("\n" + "=" * 70)
    print("ЧИТАННЯ ТЕКСТУ З ОБМЕЖЕННЯМИ")
    print("=" * 70)

    try:
        text_to_translate, full_text, stop_reason = read_text_with_limits(
            input_file, max_chars, max_words, max_sentences
        )

        print(f"Причина зупинки: {stop_reason}")
        print(f"Прочитано символів: {len(text_to_translate)}")
        print(f"Прочитано слів: {len(text_to_translate.split())}")
        print(f"Прочитано речень: {count_sentences(text_to_translate)}")

    except Exception as e:
        print(f"Помилка читання тексту: {e}")
        return

    print("\n" + "=" * 70)
    print("ПЕРЕКЛАД")
    print("=" * 70)

    try:
        print(f"Перекладаємо з 'auto' на '{target_lang}'...")

        if inspect.iscoroutinefunction(module.TransLate):
            translated_text = await module.TransLate(text_to_translate, "auto", target_lang)
        else:
            translated_text = module.TransLate(text_to_translate, "auto", target_lang)

        if translated_text.startswith("Error:"):
            print(f"Помилка перекладу: {translated_text}")
            return

        print("Переклад виконано успішно!")

    except Exception as e:
        print(f"Помилка під час перекладу: {e}")
        return

    print("\n" + "=" * 70)
    print("ВИВІД")
    print("=" * 70)

    try:
        if output_mode == "screen":
            print(f"Цільова мова: {target_lang}")
            print(f"Використаний модуль: {module_name}")
            print(f"\nПерекладений текст:\n{'-' * 70}")
            print(translated_text)
            print("-" * 70)
        else:
            lang_code = module.CodeLang(target_lang)
            if lang_code.startswith("Error:"):
                lang_code = target_lang

            base_name = os.path.splitext(input_file)[0]
            output_file = f"{base_name}_{lang_code}.txt"

            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(translated_text)

            print(f"Переклад збережено до: {output_file}")
            print("Ok")

    except Exception as e:
        print(f"Помилка під час виводу: {e}")
        return

    print("\n" + "=" * 70)


if __name__ == "__main__":
    asyncio.run(main())
