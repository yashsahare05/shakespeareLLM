import data as _data
import tokenizer as _tokenizer

text = _data.text
#Encode the entire text dataset and store it into a torch.tensor
import torch
data = torch.tensor(_tokenizer.encode(text), dtype=torch.long)
print(data.shape,data.dtype)
print(data[:1000])                                  # the 1000 characters we looked at earlier will to the GPT look like this

# Let's now split up the data into train and validate sets
n=int(0.9*len(data))
train_data = data[:n]
val_data = data[n:]
