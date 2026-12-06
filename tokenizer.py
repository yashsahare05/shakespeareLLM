import data as _data

#TOKENIZER - a simple one
#create a mapping from characters to integers
s_to_i = {ch:i for i,ch in enumerate(_data.chars)}      #String to Integer
i_to_s = {i:ch for i,ch in enumerate(_data.chars)}      #Integer to String
encode = lambda s: [s_to_i[c]for c in s]          #encoder: take a string, output a list of integers
decodes = lambda l: ''.join([i_to_s[i]for i in l])#decoder: take a list of integers, output a string

print(encode('hi there'))
print(decodes(encode('hi there')))