
# NEXT WORD PREDICTION USING NLP

# Step 1: Training Dataset

sentences = [
    "I am going to college",
    "I am going to school",
    "I am going to market",
    "Machine learning is interesting",
    "Machine learning is useful",
    "Python is easy to learn",
    "Python is useful",
    "Artificial intelligence is growing",
    "Natural language processing is interesting",
    "Students are learning NLP"
]

# Step 2: Display Dataset

print("NEXT WORD PREDICTION USING NLP")
print("--------------------------------")

print("\nTraining Sentences:")

for sentence in sentences:
    print(sentence)

print("\nTotal Sentences:", len(sentences))

# Step 3: Text Preprocessing and Tokenization

def preprocess(text):
    text = text.lower()
    words = text.split()
    return words

print("\nTokenization Results:")

for sentence in sentences:
    words = preprocess(sentence)
    print(sentence, " --> ", words)

# Step 4: Build Bigram Model

from collections import defaultdict, Counter

bigram_model = defaultdict(Counter)

for sentence in sentences:
    words = preprocess(sentence)

    for i in range(len(words) - 1):
        first_word = words[i]
        next_word = words[i + 1]

        bigram_model[first_word][next_word] += 1

# Display Bigram Model

print("\nBigram Model Results:")

for word, next_words in bigram_model.items():
    print(word, " --> ", dict(next_words))

# Step 5: Build Trigram Model

trigram_model = defaultdict(Counter)

for sentence in sentences:
    words = preprocess(sentence)

    for i in range(len(words) - 2):
        first_two_words = (words[i], words[i + 1])
        next_word = words[i + 2]

        trigram_model[first_two_words][next_word] += 1

# Display Trigram Model

print("\nTrigram Model Results:")

for words, next_words in trigram_model.items():
    print(words, "-->", dict(next_words))

# Step 6: Next Word Prediction

def predict_next_word(text):

    words = preprocess(text)

    if len(words) == 0:
        print("Please enter a valid sentence.")
        return

    predictions = None
    method = ""

    # First check Trigram Model
    if len(words) >= 2:
        context = tuple(words[-2:])
        predictions = trigram_model.get(context)

        if predictions:
            method = "Trigram Model"

    # If Trigram is unavailable, check Bigram
    if not predictions:
        predictions = bigram_model.get(words[-1])
        method = "Bigram Model"

    if not predictions:
        print("No prediction found for this input.")
        return

    total = sum(predictions.values())

    print("\nPrediction Method:", method)
    print("Next Word Predictions:")

    for word, count in predictions.most_common(3):
        probability = (count / total) * 100
        print(f"{word} : {probability:.2f}%")


# Step 7: User Interaction

print("\n================================")
print("       NEXT WORD PREDICTION")
print("================================")

while True:

    user_input = input("\nEnter a sentence (or exit): ")

    if user_input.lower().strip() == "exit":
        print("Thank you for using NextWord AI!")
        break

    predict_next_word(user_input)
