# Project 1: Rule-Based AI Chatbot

print("🤖 Welcome to NovaBot! Type 'exit' to end the chat.")

print("NovaBot:What's your name?")
user_name = input("You: ")
print(f"\nNovaBot:Nice to meet you,{user_name}!")
print("How can I help you today?\n")

# KNOWLEDGE BASE: Dictionary with 5+ intents 
responses = {
    'hi': ' Hey!👋',
    'hello': 'Hi there!😊',
    'bye': 'Goodbye!',
    'thank you':'You are welcome!',
    'how are you':'I am doing great.Thanks for asking😊',
    'good afternoon':'Good afternoon!',
    'good evening':'Good evening',
    'what is your name':'Hello! My name is NovaBot',
    'good night':'Good night! Sweet dreams🌙',
    'what can you do':'I can answer simple questions using predefined responses',
    'what is ai': 'AI means Artificial Intelligence. It enables machines to think.',
    'who are you': 'I am NovaBot, your AI Student Assistant.',
    'study tips': 'Study for 45 minutes, take a 10-minute break.',
    'good morning':'Very good morning☀️. Have a nice day!',
    'what is python': 'Python is a powerful programming language used in AI.'
}

# INPUT LOOP: Continuous 'while' cycle 
while True:
    
    # 1. Get Input
    raw_input = input('You: ')
    
    # 2. SANITIZATION: Handle case & whitespace 
    clean_input = raw_input.lower().strip()
    
    # 3. EXIT STRATEGY: Clean break command 
    if clean_input == 'exit':
        print(f"NovaBot: Thanks for chatting. Goodbye,{user_name}!👋")
        break
        
    # 4. PROCESS & FALLBACK: Using the .get() method
    # This handles lookup and fallback in a single atomic operation
    reply = responses.get(clean_input, 'Sorry 😅 I do not understand that yet.')
    
    # 5. OUTPUT
    print(f"NovaBot: {reply}")