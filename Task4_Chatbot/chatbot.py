# Task 4: Rule-Based Interactive Terminal Assistant (Chatbot)
# The bot reads questions and answers from faqs.json, finds keywords in the
# user's message using regular expressions, and replies. It can match more
# than one intent in a single message.

import json                    # to read the faqs.json file
import os                      # to find the folder of this file
import re                      # regular expressions for keyword matching

# ---------- File path ----------
folder = os.path.dirname(os.path.abspath(__file__))
faq_file = os.path.join(folder, "faqs.json")

# Words that end the chat
EXIT_WORDS = {"bye", "exit", "quit"}


# ---------- Function 1: load the FAQ data (with error handling) ----------
def load_data():
    try:
        with open(faq_file, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("Error: faqs.json file not found.")
    except json.JSONDecodeError:
        print("Error: faqs.json has an invalid format.")
    return None


# ---------- Function 2: normalize the user's input ----------
def normalize(text):
    text = text.lower().strip()                  # lowercase + remove extra spaces
    text = re.sub(r"[^a-z0-9\s]", " ", text)     # remove punctuation like ? ! ,
    text = re.sub(r"\s+", " ", text).strip()     # many spaces -> one space
    return text


# ---------- Function 3: find all matching intents ----------
def find_intents(text, intents):
    matched = []
    for intent in intents:
        for keyword in intent["keywords"]:
            # \b means "word boundary", so "hi" will not match inside "this"
            pattern = r"\b" + re.escape(keyword) + r"\b"
            if re.search(pattern, text):
                matched.append(intent)
                break                            # one keyword is enough
    return matched


# ---------- Main program ----------
def main():
    data = load_data()
    if data is None:                             # stop if the file has a problem
        return

    intents = data["intents"]
    fallback = data["fallback"]

    print(f"=== {data['business_name']} Support Bot ===")
    print("Bot: Hi! I am the TechMart assistant. Ask me about hours, products,")
    print("     prices, delivery, returns, warranty or payment.")
    print("     Type 'bye', 'exit' or 'quit' to end the chat.\n")

    # Conversation states: LISTENING -> RESOLVING -> LISTENING ... -> EXIT
    state = "LISTENING"
    fallback_count = 0                           # how many times bot did not understand

    while state != "EXIT":
        try:
            raw = input("You: ")
        except (EOFError, KeyboardInterrupt):    # Ctrl+C or Ctrl+Z
            print("\nBot: Goodbye!")
            break

        text = normalize(raw)

        # Empty message
        if text == "":
            print("Bot: Please type your question.")
            continue

        # Exit commands
        if set(text.split()) & EXIT_WORDS:
            print("Bot: Thank you for contacting TechMart. Goodbye!")
            state = "EXIT"
            continue

        # Find intents (multi-intent: one message can match many intents)
        matched = find_intents(text, intents)

        if matched:
            state = "RESOLVING"
            for intent in matched:
                print("Bot:", intent["response"])
            fallback_count = 0
            state = "LISTENING"                  # ready for the next question
        else:
            fallback_count += 1
            print("Bot:", fallback)
            if fallback_count >= 3:
                print("Bot: Still not clear? Please email support@techmart.com")
                fallback_count = 0


main()