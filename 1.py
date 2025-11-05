def process_words(words):
    lower_words = map(lambda word: word.lower(), words)
    filtered_words = filter(lambda word: len(word) > 3, lower_words)
    sorted_words = sorted(filtered_words)
    return sorted_words



words = ["Супер","ты","лучший"]
print(process_words(words))
