import random

# Define intents
intents = {
  "greeting": {
    "patterns": ["hi", "hello", "hey"],
    "responses": ["Hi there!", "Hello!", "Hey!"]
  },
  "goodbye": {
    "patterns": ["bye", "see you"],
    "responses": ["See you later!", "Bye!"]  
  },
    "lovemessage": {
    "patterns": ["i love u", "how are u", "u're the angle of my life", "till dead do us part"],
    "responses": ["i luv u too", "that's sound sweet ", "am fine dear love you!", "yes my dear have a kiss"]
  }
}

def chatbot():
  print("Chatbot ready! Type 'quit' to exit.")
  while True:
    user_input = input("You: ").lower()
    if user_input == 'quit':
      break
    for intent, data in intents.items():
      if user_input in data['patterns']:
        print("Bot:", random.choice(data['responses']))
        break
    else:
      print("Bot: Sorry, I didn't understand.")

chatbot()