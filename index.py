import tkinter as tk
from tkinter import messagebox
import random

class QuizGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 Quiz Game")
        self.root.geometry("800x600")
        self.root.configure(bg="#1a1a2e")
        
        self.score = 0
        self.current_question = 0
        self.selected_answer = tk.StringVar()
        
        self.questions = [
            {
                "question": "What is the capital of France?",
                "options": ["London", "Berlin", "Paris", "Madrid"],
                "answer": 2
            },
            {
                "question": "Which planet is known as the Red Planet?",
                "options": ["Venus", "Mars", "Jupiter", "Saturn"],
                "answer": 1
            },
            {
                "question": "What is the largest ocean on Earth?",
                "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
                "answer": 3
            },
            {
                "question": "Who painted the Mona Lisa?",
                "options": ["Van Gogh", "Picasso", "Da Vinci", "Rembrandt"],
                "answer": 2
            },
            {
                "question": "What is the smallest prime number?",
                "options": ["0", "1", "2", "3"],
                "answer": 2
            },
            {
                "question": "Which programming language is known as the 'language of the web'?",
                "options": ["Python", "JavaScript", "Java", "C++"],
                "answer": 1
            },
            {
                "question": "What is the chemical symbol for gold?",
                "options": ["Go", "Gd", "Au", "Ag"],
                "answer": 2
            },
            {
                "question": "How many continents are there?",
                "options": ["5", "6", "7", "8"],
                "answer": 2
            }
        ]
        
        random.shuffle(self.questions)
        self.create_welcome_screen()
    
    def create_welcome_screen(self):
        self.clear_screen()
        
        # Title
        title_frame = tk.Frame(self.root, bg="#1a1a2e")
        title_frame.pack(pady=50)
        
        title = tk.Label(title_frame, text="🎮 QUIZ GAME 🎮", 
                        font=("Arial", 48, "bold"),
                        fg="#00d9ff", bg="#1a1a2e")
        title.pack()
        
        subtitle = tk.Label(title_frame, text="Test Your Knowledge!", 
                           font=("Arial", 20),
                           fg="#ff6b6b", bg="#1a1a2e")
        subtitle.pack(pady=10)
        
        # Info
        info_frame = tk.Frame(self.root, bg="#16213e", relief=tk.RAISED, bd=3)
        info_frame.pack(pady=30, padx=100, fill=tk.BOTH)
        
        info_text = [
            "📚 Answer multiple choice questions",
            "⭐ Earn points for correct answers",
            "🏆 See your final score at the end",
            "💡 Have fun learning!"
        ]
        
        for text in info_text:
            label = tk.Label(info_frame, text=text, 
                           font=("Arial", 16),
                           fg="#ffffff", bg="#16213e",
                           pady=8)
            label.pack()
        
        # Start button
        start_btn = tk.Button(self.root, text="START QUIZ", 
                            command=self.start_quiz,
                            font=("Arial", 20, "bold"),
                            bg="#4ecca3", fg="#1a1a2e",
                            activebackground="#45b393",
                            cursor="hand2",
                            padx=40, pady=15,
                            relief=tk.RAISED, bd=5)
        start_btn.pack(pady=40)
    
    def start_quiz(self):
        self.score = 0
        self.current_question = 0
        self.show_question()
    
    def show_question(self):
        self.clear_screen()
        
        if self.current_question >= len(self.questions):
            self.show_results()
            return
        
        q_data = self.questions[self.current_question]
        
        # Header with score
        header_frame = tk.Frame(self.root, bg="#16213e", height=80)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        header_frame.pack_propagate(False)
        
        q_num_label = tk.Label(header_frame, 
                              text=f"Question {self.current_question + 1}/{len(self.questions)}",
                              font=("Arial", 18, "bold"),
                              fg="#00d9ff", bg="#16213e")
        q_num_label.pack(side=tk.LEFT, padx=30, pady=20)
        
        score_label = tk.Label(header_frame, 
                              text=f"Score: {self.score}",
                              font=("Arial", 18, "bold"),
                              fg="#4ecca3", bg="#16213e")
        score_label.pack(side=tk.RIGHT, padx=30, pady=20)
        
        # Question
        question_frame = tk.Frame(self.root, bg="#0f3460", relief=tk.RAISED, bd=3)
        question_frame.pack(pady=20, padx=50, fill=tk.BOTH)
        
        question_label = tk.Label(question_frame, 
                                 text=q_data["question"],
                                 font=("Arial", 22, "bold"),
                                 fg="#ffffff", bg="#0f3460",
                                 wraplength=650,
                                 pady=30)
        question_label.pack()
        
        # Options
        self.selected_answer.set(None)
        options_frame = tk.Frame(self.root, bg="#1a1a2e")
        options_frame.pack(pady=30, padx=80, fill=tk.BOTH, expand=True)
        
        colors = ["#ff6b6b", "#4ecdc4", "#45b7d1", "#f9ca24"]
        
        for i, option in enumerate(q_data["options"]):
            btn = tk.Radiobutton(options_frame, 
                                text=option,
                                variable=self.selected_answer,
                                value=str(i),
                                font=("Arial", 18),
                                fg="#ffffff",
                                bg=colors[i],
                                activebackground=colors[i],
                                selectcolor="#1a1a2e",
                                indicatoron=False,
                                width=30,
                                height=2,
                                cursor="hand2",
                                relief=tk.RAISED,
                                bd=4)
            btn.pack(pady=8)
        
        # Submit button
        submit_btn = tk.Button(self.root, text="SUBMIT ANSWER", 
                             command=self.check_answer,
                             font=("Arial", 16, "bold"),
                             bg="#4ecca3", fg="#1a1a2e",
                             activebackground="#45b393",
                             cursor="hand2",
                             padx=30, pady=10,
                             relief=tk.RAISED, bd=4)
        submit_btn.pack(pady=20)
    
    def check_answer(self):
        if self.selected_answer.get() == "":
            messagebox.showwarning("No Selection", "Please select an answer!")
            return
        
        q_data = self.questions[self.current_question]
        user_answer = int(self.selected_answer.get())
        
        if user_answer == q_data["answer"]:
            self.score += 1
            messagebox.showinfo("Correct! ✓", "Well done! That's the right answer! 🎉")
        else:
            correct_ans = q_data["options"][q_data["answer"]]
            messagebox.showerror("Wrong ✗", f"Sorry! The correct answer was:\n{correct_ans}")
        
        self.current_question += 1
        self.show_question()
    
    def show_results(self):
        self.clear_screen()
        
        # Title
        title = tk.Label(self.root, text="🏆 QUIZ COMPLETED! 🏆", 
                        font=("Arial", 40, "bold"),
                        fg="#ffd700", bg="#1a1a2e")
        title.pack(pady=50)
        
        # Score display
        score_frame = tk.Frame(self.root, bg="#16213e", relief=tk.RAISED, bd=5)
        score_frame.pack(pady=20, padx=100)
        
        score_label = tk.Label(score_frame, 
                              text=f"{self.score}/{len(self.questions)}",
                              font=("Arial", 72, "bold"),
                              fg="#4ecca3", bg="#16213e",
                              padx=80, pady=40)
        score_label.pack()
        
        percentage = (self.score / len(self.questions)) * 100
        percent_label = tk.Label(score_frame, 
                                text=f"{percentage:.0f}%",
                                font=("Arial", 36),
                                fg="#00d9ff", bg="#16213e")
        percent_label.pack()
        
        # Message
        if percentage == 100:
            message = "🌟 Perfect! You're a genius!"
            color = "#ffd700"
        elif percentage >= 80:
            message = "🎉 Excellent! Great job!"
            color = "#4ecca3"
        elif percentage >= 60:
            message = "👍 Good work! Keep learning!"
            color = "#45b7d1"
        elif percentage >= 40:
            message = "📚 Not bad! Study more!"
            color = "#f9ca24"
        else:
            message = "💪 Keep practicing!"
            color = "#ff6b6b"
        
        msg_label = tk.Label(self.root, text=message,
                           font=("Arial", 24, "bold"),
                           fg=color, bg="#1a1a2e")
        msg_label.pack(pady=30)
        
        # Buttons
        btn_frame = tk.Frame(self.root, bg="#1a1a2e")
        btn_frame.pack(pady=20)
        
        play_again_btn = tk.Button(btn_frame, text="PLAY AGAIN", 
                                  command=self.reset_game,
                                  font=("Arial", 16, "bold"),
                                  bg="#4ecca3", fg="#1a1a2e",
                                  activebackground="#45b393",
                                  cursor="hand2",
                                  padx=25, pady=12,
                                  relief=tk.RAISED, bd=4)
        play_again_btn.pack(side=tk.LEFT, padx=10)
        
        quit_btn = tk.Button(btn_frame, text="QUIT", 
                           command=self.root.quit,
                           font=("Arial", 16, "bold"),
                           bg="#ff6b6b", fg="#ffffff",
                           activebackground="#ee5a52",
                           cursor="hand2",
                           padx=25, pady=12,
                           relief=tk.RAISED, bd=4)
        quit_btn.pack(side=tk.LEFT, padx=10)
    
    def reset_game(self):
        random.shuffle(self.questions)
        self.create_welcome_screen()
    
    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    game = QuizGame(root)
    root.mainloop()