import asyncio
from typing import Optional
from googletrans import Translator, LANGUAGES

translator = Translator()


async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        if not text:
            return "Error: empty text"

        if scr != 'auto' and scr.lower() in LANGUAGES.values():
            scr = [k for k, v in LANGUAGES.items() if v.lower() == scr.lower()][0]
        if dest.lower() in LANGUAGES.values():
            dest = [k for k, v in LANGUAGES.items() if v.lower() == dest.lower()][0]

        result = await translator.translate(text, src=scr, dest=dest)
        return result.text
    except Exception as e:
        return f"Error: {str(e)}"


async def LangDetect(text: str, set: str = "all") -> str:
    try:
        if not text:
            return "Error: empty text"

        detection = await translator.detect(text)
        lang = getattr(detection, "lang", None)
        confidence = getattr(detection, "confidence", None)

        if set == "lang":
            return str(lang)
        elif set == "confidence":
            return str(confidence)
        else:
            return f"Language: {lang}, Confidence: {confidence}"
    except Exception as e:
        return f"Error: {str(e)}"


def CodeLang(lang: str) -> str:
    try:
        lang_lower = lang.lower()

        if lang_lower in LANGUAGES:
            return LANGUAGES[lang_lower]

        for code, name in LANGUAGES.items():
            if name.lower() == lang_lower:
                return code

        return f"Error: Language '{lang}' not found"
    except Exception as e:
        return f"Error: {str(e)}"


async def LanguageList(out: str = "screen", text: Optional[str] = None) -> str:
    try:
        rows = []

        for code, name in LANGUAGES.items():
            if text:
                try:
                    translation = await translator.translate(text, dest=code)
                    rows.append((code, name, translation.text))
                except:
                    rows.append((code, name, "—"))
            else:
                rows.append((code, name))

        if out == "screen":
            if text:
                col1 = max(len(r[0]) for r in rows) if rows else 4
                col2 = max(len(r[1]) for r in rows) if rows else 8
                col3 = max(len(r[2]) for r in rows) if rows else 11
                fmt = f"{{:<{col1}}}  {{:<{col2}}}  {{:<{col3}}}"
                print(fmt.format("Code", "Language", "Translation"))
                print("-" * (col1 + 2 + col2 + 2 + col3))
                for r in rows:
                    print(fmt.format(r[0], r[1], r[2]))
            else:
                col1 = max(len(r[0]) for r in rows) if rows else 4
                col2 = max(len(r[1]) for r in rows) if rows else 8
                fmt = f"{{:<{col1}}}  {{:<{col2}}}"
                print(fmt.format("Code", "Language"))
                print("-" * (col1 + 2 + col2))
                for r in rows:
                    print(fmt.format(r[0], r[1]))
            return "Ok"
        elif out == "file":
            with open("languages.txt", "w", encoding="utf-8") as f:
                if text:
                    for r in rows:
                        f.write(f"{r[0]}\t{r[1]}\t{r[2]}\n")
                else:
                    for r in rows:
                        f.write(f"{r[0]}\t{r[1]}\n")
            return "Ok"
        else:
            return "Error: unknown output type"
    except Exception as e:
        return f"Error: {str(e)}"
