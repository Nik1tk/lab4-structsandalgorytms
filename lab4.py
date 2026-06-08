def count_words(text):
    words = text.lower().split()
    word_count = {}
    
    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    
    return word_count

def print_sorted_results(word_count):
    sorted_words = sorted(word_count.keys())
    
    for word in sorted_words:
        print(f"{word} -> {word_count[word]}")

def main():
    
    print("\nВведите текст для анализа:")
    user_text = input("> ")
    
    if not user_text.strip():
        print("Ошибка: Вы не ввели текст!")
        return
    
    result = count_words(user_text)
    
    print("\nРезультат подсчета слов:")
    print("-" * 30)
    print_sorted_results(result)
    
    print("-" * 30)
    print(f"Всего уникальных слов: {len(result)}")#
    print(f"Всего слов в тексте: {sum(result.values())}")#

if __name__ == "__main__":
    main()
