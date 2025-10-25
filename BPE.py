from collections import Counter

class BPE:
    def __init__(self, vocab_size):
        self.vocab_size = vocab_size
    
    def fit(self, text):
        unique_tokens = sorted(set(text))
        tokens = list(text)
        
        while len(unique_tokens) < self.vocab_size:
            pairs = list(zip(tokens[:-1], tokens[1:]))
            if not pairs:
                break
            
            counter2 = Counter(pairs)
            max_pair, freq = max(counter2.items(), key=lambda pair_info: (pair_info[1], -text.find(''.join(pair_info[0])))) 
            unique_tokens.append(''.join(max_pair))
            
            update_tokens = []
            i = 0
            while i < len(tokens):
                if (i < len(tokens) - 1) and (tokens[i], tokens[i+1]) == max_pair:
                    update_tokens.append(''.join(max_pair))
                    i += 2
                else:
                    update_tokens.append(tokens[i])
                    i += 1
            tokens = update_tokens
            
        
        self.id2token = {i: token for i, token in enumerate(unique_tokens[:self.vocab_size])}
        self.token2id = {token: i for i, token in self.id2token.items()}