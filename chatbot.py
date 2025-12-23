import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

class InfernoChatbot:
    def __init__(self):
        load_dotenv()
        self.hf_token = os.getenv("HF_TOKEN")
        if not self.hf_token or self.hf_token == "your_huggingface_token_here":
            raise ValueError("HF_TOKEN not found or not set correctly in .env file.")

        repo_id = "google/gemma-2-2b-it" 
        self.client = InferenceClient(model=repo_id, token=self.hf_token)
        
        self.system_prompt = self._load_file("system_prompt.txt")
        self.knowledge_base = self._load_kb()

    def _load_file(self, filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                return f.read().strip()
        except FileNotFoundError:
            return ""

    def _load_kb(self):
        if os.path.exists("knowledge_base.json"):
            import json
            try:
                with open("knowledge_base.json", "r", encoding="utf-8") as f:
                    kb_data = json.load(f)
                    return json.dumps(kb_data, indent=2)
            except Exception as e:
                print(f"Error loading knowledge_base.json: {e}")
                return ""
        else:
            return self._load_file("knowledge_base.txt")

    def get_system_message(self):
        return f"{self.system_prompt}\n\nKnowledge Base:\n{self.knowledge_base}"

    def chat_stream(self, messages):
        conversation_history = list(messages) 
    
        if not conversation_history or conversation_history[0]["role"] != "system":
            conversation_history.insert(0, {"role": "system", "content": self.get_system_message()})
    
        try:
            for message in self.client.chat_completion(
                messages=conversation_history, # Use the copy here
                max_tokens=500,
                stream=True
            ):
                if message.choices and message.choices[0].delta.content:
                    yield message.choices[0].delta.content
        except Exception as e:
            yield f"Error: {e}"

def main():
    print("Initializing Inferno Chatbot...")
    try:
        bot = InfernoChatbot()
    except ValueError as e:
        print(e)
        return

    print("Inferno Pizza Chatbot ready! Type 'quit' or 'exit' to stop.")
    print("-" * 50)

    messages = [{"role": "system", "content": bot.get_system_message()}]

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit"]:
            print("Stay spicy! Goodbye!")
            break
        
        messages.append({"role": "user", "content": user_input})
        
        print("Bot: ", end="", flush=True)
        response_text = ""
        for token in bot.chat_stream(messages):
             print(token, end="", flush=True)
             response_text += token
        print("\n")
        
        messages.append({"role": "assistant", "content": response_text})

if __name__ == "__main__":
    main()