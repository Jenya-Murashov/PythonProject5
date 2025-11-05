from collections import Counter


def analyze_text(text, top_n=10):
    text = text.lower()

    words = text.split()

    word_count = len(words)

    char_count = len(text)

    freq_dict = Counter(words)

    most_common_words = freq_dict.most_common(top_n)

    return {
        'word_count': word_count,
        'char_count': char_count,
        'freq_dict': dict(freq_dict),
        'most_common_words': most_common_words
    }


sample_text = """
Пример текста.Я ехал в вуз и на улице была плохая погода.Я добрался успешно.
"""

result = analyze_text(sample_text)
print("Количество слов:", result['word_count'])
print("Количество символов:", result['char_count'])
print("\nТоп-10 самых частых слов:")
for word, count in result['most_common_words']:
    print(f"{word}: {count}")

