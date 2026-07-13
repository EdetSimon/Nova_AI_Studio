from ollama import chat

from config import MODEL_NAME, MEMORY_FILE
from prompts import SYSTEM_PROMPT

import json
import os

class NovaChatbot:

    def __init__(self):

        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

        self.load_memory()



    def add_user_message(self, message):

        self.messages.append({"role": "user", "content": message})



    def add_assistant_message(self, message):

        self.messages.append({"role": "assistant", "content": message})


    def  clear_memory(self):
        """Clear conversation history but keep the system prompt"""
        self.messages = [self.messages[0]]



    def show_history(self):
        return self.messages


    def save_memory(self):
        """Save the conversation to a JSON file"""

        with open(MEMORY_FILE, "w", encoding="utf-8") as file:
            json.dump(self.messages, file, indent=4)



    def load_memory(self):
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as file:
                self.messages = json.load(file)
        except FileNotFoundError:
            self.save_memory()
        except json.JSONDecodeError:
            print("⚠️ Memory file is corrupted. Starting with a fresh conversation.")

    def help_menu(self):
        return """
    ========================================
            NOVA AI STUDIO COMMANDS
    ========================================

    /help      - Show this help menu
    /history   - Show current conversation
    /clear     - Clear conversation memory
    /save      - Save conversation to disk
    /load      - Load saved conversation
    exit       - Exit Nova AI Studio

    ========================================
    """



    def generate_analysis_report(self, prompt):

        response = chat(model=MODEL_NAME, messages=[{"role": "user","content": prompt}])

        return response["message"]["content"]