from analyzers.csv_analyzer import CSVAnalyzer
from analysis_prompts import build_executive_summary_prompt



class CommandHandler:

    def __init__(self, chatbot):

        self.chatbot = chatbot

        self.commands = {
            "/help": self.help,
            "/clear": self.clear,
            "/history": self.history,
            "/save": self.save,
            "/load": self.load,
            "/analyze": self.analyze,
        }

    def help(self):
        print(self.chatbot.help_menu())

    def clear(self):
        self.chatbot.clear_memory()
        print("🧹 Memory cleared.")

    def history(self):

        for message in self.chatbot.show_history():

            print(f"{message['role'].title()}: {message['content']}")

    def save(self):

        self.chatbot.save_memory()

        print("💾 Conversation saved.")


    def load(self):

       self.chatbot.load_memory()

       print("📂 Conversation loaded.")


    def execute(self, command):

        action = self.commands.get(command)

        if action:
            action()
            return True

        return False


    def analyze(self):

        print("\n📊 CSV Analysis Mode")

        file_path = input("CSV Path: ")

        try:

            analyzer = CSVAnalyzer(file_path)

            analyzer.load_data()

            print(f"\nDataset loaded successfully.")

            print("\n📊 Calculating statistics...")

            report = analyzer.generate_report()

            prompt = build_executive_summary_prompt(report)

            print("\n🤖 Generating executive report...\n")

            ai_report = self.chatbot.generate_analysis_report(prompt)

            print("\n" + "=" * 50)
            print("EXECUTIVE SALES REPORT")
            print("=" * 50)
            print(ai_report)

        except FileNotFoundError:

            print("\n❌ File not found.")

            return













