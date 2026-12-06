with open('dataset/input.txt', 'r', encoding='utf-8') as f:
    text = f.read()

#these are all the unique characters that occurs in the text
chars = sorted(list(set(text)))
vocab_size = len(chars)
print(''.join(chars))
print('vocab_size:', vocab_size)
