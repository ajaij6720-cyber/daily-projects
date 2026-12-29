import collections
import re

text = input("Enter a sentence: ").lower()
words = re.findall(r'\w+', text)
counts = collections.Counter(words)

print("\nWord frequencies:")
for word, count in counts.items():
    print(f"{word}: {count}")
