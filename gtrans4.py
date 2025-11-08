import asyncio
from translator_package import NAME, AUTHOR
from translator_package.gtrans_module import TransLate, LangDetect, CodeLang, LanguageList


async def demo():
    print("=" * 50)
    print(f"Назва пакету: {NAME}")
    print(f"Розробник: {AUTHOR}")
    print("=" * 50)

    test_text = "Добрий день"

    lang_info = await LangDetect(test_text, set="all")
    print(f"\nВизначення мови: {lang_info}")

    only_lang = await LangDetect(test_text, set="lang")
    print(f"Тільки мова: {only_lang}")

    translated = await TransLate(test_text, scr="auto", dest="en")
    print(f"\nПереклад '{test_text}' на англійську: {translated}")

    print(f"\nКод мови 'ukrainian': {CodeLang('ukrainian')}")
    print(f"Назва мови за кодом 'ja': {CodeLang('ja')}")

    print("\n" + "=" * 50)
    print("Таблиця мов з перекладом:")
    print("=" * 50)
    status = await LanguageList("screen", test_text)
    print(f"\nСтатус виконання: {status}")


if __name__ == "__main__":
    asyncio.run(demo())
