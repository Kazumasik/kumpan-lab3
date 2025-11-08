from translator_package import NAME, AUTHOR
from translator_package.deeptr_old import TransLate, CodeLang, LanguageList


def demo():
    print("=" * 50)
    print(f"Назва пакету: {NAME}")
    print(f"Розробник: {AUTHOR}")
    print("=" * 50)

    sample_text = "Доброго ранку"

    result = TransLate(sample_text, scr="auto", dest="de")
    print(f"\nПереклад '{sample_text}' на німецьку: {result}")

    print(f"\nКод мови 'spanish': {CodeLang('spanish')}")
    print(f"Назва мови за кодом 'it': {CodeLang('it')}")

    print("\n" + "=" * 50)
    print("Таблиця підтримуваних мов:")
    print("=" * 50)
    status = LanguageList("screen", sample_text)
    print(f"\nРезультат: {status}")


if __name__ == "__main__":
    demo()
