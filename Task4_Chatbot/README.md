# Rule-Based Interactive Terminal Assistant (Chatbot)

A customer support chatbot for a sample store (TechMart) built in Python. It reads FAQs from a JSON file and answers user questions using keyword and regex matching.

## Features
- Loads intents and responses from faqs.json
- Normalizes input (lowercase, removes punctuation and extra spaces)
- Keyword matching using regular expressions (re module)
- Multi-intent matching: one message can get multiple answers
- Handles business hours, products, prices, delivery, returns, warranty, payment and contact queries
- Fallback message for unrecognized queries
- Simple conversation states: LISTENING, RESOLVING, EXIT
- Clean exit commands: bye, exit, quit
- Error handling for missing or invalid JSON file

## Files
- chatbot.py : main program
- faqs.json : FAQ dataset (intents, keywords, responses)

## How to Run
1. Install Python 3
2. Run: python chatbot.py
3. Type your question. Type bye, exit or quit to end.

## Sample Conversation
You: hi, what are the prices and delivery time?
Bot: Hello! Welcome to TechMart support. How can I help you today?
Bot: Laptops start from Rs. 30,000, phones from Rs. 8,000 and headphones from Rs. 500.
Bot: We deliver across India in 3 to 5 working days. Delivery is free above Rs. 999.
You: bye
Bot: Thank you for contacting TechMart. Goodbye!

## Author
Sana Shaikh, BCA Student