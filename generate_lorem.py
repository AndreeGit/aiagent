import random

def generate_lorem_ipsum(min_chars=20000):
    words = [
        "lorem", "ipsum", "dolor", "sit", "amet", "consectetur", "adipiscing", "elit",
        "sed", "do", "eiusmod", "tempor", "incididunt", "ut", "labore", "et", "dolore",
        "magna", "aliqua", "ut", "enim", "ad", "minim", "veniam", "quis", "nostrud",
        "exercitation", "ullamco", "laboris", "nisi", "ut", "aliquip", "ex", "ea",
        "commodo", "consequat", "duis", "aute", "irure", "dolor", "in", "reprehenderit",
        "in", "voluptate", "velit", "esse", "cillum", "dolore", "eu", "fugiat",
        "nulla", "pariatur", "excepteur", "sint", "occaecat", "cupidatat", "non",
        "proident", "sunt", "in", "culpa", "qui", "officia", "deserunt", "mollit",
        "anim", "id", "est", "laborum"
    ]
    
    result = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. "
    while len(result) < min_chars:
        # Erstelle einen "Satz"
        sentence_length = random.randint(5, 15)
        sentence = " ".join(random.choice(words) for _ in range(sentence_length))
        result += sentence.capitalize() + ". "
        
        # Gelegentlich Absätze einfügen
        if random.random() < 0.1:
            result += "\n\n"
            
    return result

if __name__ == "__main__":
    text = generate_lorem_ipsum(20000)
    print(text)
    # Kleiner Check am Ende für stderr (unsichtbar für den User im Standard-Output)
    import sys
    print(f"\n--- Generierte Zeichen: {len(text)} ---", file=sys.stderr)
