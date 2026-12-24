text = "hello world hello ok world"

word_counts = {}

for word in text.split():
    if word in word_counts:
        word_counts[word] += 1

    else:
        word_counts[word] = 1

    print(word_counts)