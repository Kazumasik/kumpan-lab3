from translator_package import NAME, AUTHOR
from translator_package.deeptr_new import TransLate, LangDetect, CodeLang, LanguageList


def demo():
    print("=" * 50)
    print(f"Назва пакету: {NAME}")
    print(f"Розробник: {AUTHOR}")
    print("=" * 50)

    phrase = "Гарного вечора"

    detected = LangDetect(phrase, set="all")
    print(f"\nВизначення мови для '{phrase}': {detected}")

    lang_only = LangDetect(phrase, set="lang")
    print(f"Тільки код мови: {lang_only}")

    translation = TransLate(phrase, scr="auto", dest="en")
    print(f"\nПереклад на англійську: {translation}")

    print(f"\nНазва мови 'ja': {CodeLang('ja')}")
    print(f"Код для 'polish': {CodeLang('polish')}")

    print("\n" + "=" * 50)
    print("Список мов з перекладом фрази:")
    print("=" * 50)
    LanguageList("screen", phrase)


if __name__ == "__main__":
    demo()
