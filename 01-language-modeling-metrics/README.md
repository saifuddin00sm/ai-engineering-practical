## Language modeling metrics

 ### 1. Overview
Language model's metrics are use to meause the uncertainity of a model on predicting it's next token.

### 2. My understanding
Throughout my practice and experiments, I saw how entropy measures the probability distribution across the tokens. The more probability is distributed across the tokens, the higher the entropy is.
On the other hand, the cross-entropy measures how surprise a model is on predicting the next token against the given data and its training data.

Perplexity is the exponent of entropy and cross entropy. Perplexity meausere how uncertain a model about its next token prediction.

BPC, and BPB are units of tokens representation in simple word.

### Core concepts

- Entropy
- Cross-entropy
- Perplexity
- BPC
- BPB

### 6. Limitations
Entropy -> Lower entropy does not mean a model is right, it only tells how confident the model is on a certain token.
Cross-entropy -> it tells how good the model is on predicting the next token, not how good the answer is
Perplexity -> it meausers the uncertainity of a model, not how good the data is

### 7. References
Book: AI engineering building applications with foundation models by Chip Huyen.