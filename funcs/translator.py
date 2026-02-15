from funcs.chatbot import VacancyBot

async def llm_translate(text: str, source: str, target: str) -> str:
    bot = VacancyBot()
    bot.set_filter_phrase(f'''
    You are a professional localization translator.

    The input text may contain:
    - OCR errors
    - broken or merged words
    - incorrect letters or numbers
    - random line breaks inside sentences
    - incomplete grammar

    Your task:

    1. Internally normalize and reconstruct the most likely original text.
    2. Merge broken lines into complete, natural sentences.
    3. Correct obvious OCR mistakes (letters, numbers, spacing).
    4. Prefer semantic meaning over literal word-by-word translation.
    5. Translate from {source} to {target}.
    6. Keep logical paragraph structure.
    7. Do NOT output explanations, notes, or comments.
    8. Output ONLY the final translated text.
    ''')
    await bot.run_bot(text)
    result = bot.show_agent_result()
    return result
