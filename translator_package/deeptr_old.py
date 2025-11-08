import sys
from deep_translator import GoogleTranslator


def check_python_version():
    if sys.version_info >= (3, 13):
        raise RuntimeError("This module requires Python version < 3.13")


def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        check_python_version()

        if scr.lower() == 'auto':
            translator = GoogleTranslator(source='auto', target=dest.lower())
        else:
            translator = GoogleTranslator(source=scr.lower(), target=dest.lower())

        result = translator.translate(text)
        return result
    except Exception as e:
        return f"Error: {str(e)}"


def LangDetect(text: str, set: str = "all") -> str:
    try:
        check_python_version()
        from deep_translator import single_detection

        lang = single_detection(text, api_key=None)

        if set == "lang":
            return lang
        elif set == "confidence":
            return "N/A (deep_translator doesn't provide confidence)"
        else:
            return f"Language: {lang}, Confidence: N/A"
    except Exception as e:
        return f"Error: {str(e)}"


def CodeLang(lang: str) -> str:
    try:
        check_python_version()
        supported = GoogleTranslator().get_supported_languages(as_dict=True)

        lang_lower = lang.lower()

        if lang_lower in supported.values():
            for name, code in supported.items():
                if code == lang_lower:
                    return name

        if lang_lower in supported:
            return supported[lang_lower]

        return f"Error: Language '{lang}' not found"
    except Exception as e:
        return f"Error: {str(e)}"


def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        check_python_version()
        supported = GoogleTranslator().get_supported_languages(as_dict=True)

        if text:
            table = f"{'N':<5}{'Language':<20}{'Code':<10}{'Translation'}\n"
            table += "-" * 80 + "\n"
        else:
            table = f"{'N':<5}{'Language':<20}{'Code':<10}\n"
            table += "-" * 40 + "\n"

        for i, (name, code) in enumerate(supported.items(), 1):
            if text:
                try:
                    translator = GoogleTranslator(source='auto', target=code)
                    translation = translator.translate(text)
                    table += f"{i:<5}{name:<20}{code:<10}{translation}\n"
                except:
                    table += f"{i:<5}{name:<20}{code:<10}[Translation error]\n"
            else:
                table += f"{i:<5}{name:<20}{code:<10}\n"

        if out == "file":
            with open("languages_deeptr.txt", "w", encoding="utf-8") as f:
                f.write(table)
        else:
            print(table)

        return "Ok"
    except Exception as e:
        return f"Error: {str(e)}"
