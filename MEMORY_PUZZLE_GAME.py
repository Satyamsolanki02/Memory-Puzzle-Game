import tkinter as tk
from tkinter import messagebox
import random
import time

class MemoryPuzzleGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Memory Puzzle Game")
        self.root.geometry("850x650")
        self.root.configure(bg='#2c3e50')
        
        # Game settings
        self.grid_rows = 4
        self.grid_cols = 4
        self.time_limit = 60
        self.card_back = "?"
        
        # Create 8 pairs of symbols (16 cards total)
        self.symbols = ['★', '♠', '♣', '♥', '♦', '♫', '☺', '☀'] * 2
        random.shuffle(self.symbols)
        
        self.buttons = []
        self.matched = []
        self.first_index = None
        self.second_index = None
        self.waiting = False
        self.matches_found = 0
        self.start_time = None
        self.game_active = True
        self.score = 0
        
        self.setup_ui()
        self.start_game()
    
    def setup_ui(self):
        # Title Frame
        title_frame = tk.Frame(self.root, bg='#2c3e50')
        title_frame.pack(pady=10)
        
        title_label = tk.Label(title_frame, text="🧠 MEMORY PUZZLE GAME 🧠", 
                               font=('Arial', 28, 'bold'), 
                               fg='#f1c40f', bg='#2c3e50')
        title_label.pack()
        
        # Info Frame
        info_frame = tk.Frame(self.root, bg='#2c3e50', relief=tk.RAISED, bd=2)
        info_frame.pack(pady=10, padx=20, fill=tk.X)
        
        # Timer with icon
        timer_container = tk.Frame(info_frame, bg='#34495e', relief=tk.SUNKEN, bd=1)
        timer_container.pack(side=tk.LEFT, padx=20, pady=5, expand=True, fill=tk.X)
        
        tk.Label(timer_container, text="⏱️", font=('Arial', 16), 
                bg='#34495e', fg='white').pack(side=tk.LEFT, padx=5)
        
        self.timer_label = tk.Label(timer_container, text="Time: 60", 
                                    font=('Arial', 18, 'bold'), 
                                    fg='#2ecc71', bg='#34495e')
        self.timer_label.pack(side=tk.LEFT, padx=10)
        
        # Score with icon
        score_container = tk.Frame(info_frame, bg='#34495e', relief=tk.SUNKEN, bd=1)
        score_container.pack(side=tk.LEFT, padx=20, pady=5, expand=True, fill=tk.X)
        
        tk.Label(score_container, text="🏆", font=('Arial', 16), 
                bg='#34495e', fg='gold').pack(side=tk.LEFT, padx=5)
        
        self.score_label = tk.Label(score_container, text="Score: 0", 
                                    font=('Arial', 18, 'bold'), 
                                    fg='#2ecc71', bg='#34495e')
        self.score_label.pack(side=tk.LEFT, padx=10)
        
        # Matches with icon
        matches_container = tk.Frame(info_frame, bg='#34495e', relief=tk.SUNKEN, bd=1)
        matches_container.pack(side=tk.LEFT, padx=20, pady=5, expand=True, fill=tk.X)
        
        tk.Label(matches_container, text="✓", font=('Arial', 18, 'bold'), 
                bg='#34495e', fg='#3498db').pack(side=tk.LEFT, padx=5)
        
        self.matches_label = tk.Label(matches_container, 
                                      text=f"Matches: 0/{len(self.symbols)//2}", 
                                      font=('Arial', 18, 'bold'), 
                                      fg='#2ecc71', bg='#34495e')
        self.matches_label.pack(side=tk.LEFT, padx=10)
        
        # Game Frame (for cards)
        self.game_frame = tk.Frame(self.root, bg='#2c3e50')
        self.game_frame.pack(pady=20)
        
        # Create card buttons
        colors = ['#e74c3c', '#e67e22', '#f39c12', '#9b59b6', 
                  '#1abc9c', '#3498db', '#2ecc71', '#e74c3c']
        
        for i in range(self.grid_rows * self.grid_cols):
            row = i // self.grid_cols
            col = i % self.grid_cols
            
            btn = tk.Button(self.game_frame, text=self.card_back, 
                           font=('Arial', 28, 'bold'),
                           width=6, height=3,
                           bg='#95a5a6', 
                           activebackground='#bdc3c7',
                           fg='white',
                           relief=tk.RAISED,
                           bd=3,
                           command=lambda idx=i: self.card_click(idx))
            btn.grid(row=row, column=col, padx=8, pady=8)
            self.buttons.append(btn)
            self.matched.append(False)
        
        # Instructions Frame
        inst_frame = tk.Frame(self.root, bg='#2c3e50')
        inst_frame.pack(pady=10)
        
        instructions = [
            "📖 HOW TO PLAY:",
            "• Click on cards to reveal symbols",
            "• Match pairs of identical symbols",
            "• Complete all 8 pairs before time runs out!",
            "• Faster matches = Higher score!"
        ]
        
        for inst in instructions:
            inst_label = tk.Label(inst_frame, text=inst, 
                                 font=('Arial', 10), 
                                 fg='#ecf0f1', bg='#2c3e50')
            inst_label.pack()
        
        # Control Buttons
        control_frame = tk.Frame(self.root, bg='#2c3e50')
        control_frame.pack(pady=10)
        
        restart_btn = tk.Button(control_frame, text="🔄 New Game", 
                               font=('Arial', 12, 'bold'), 
                               bg='#3498db', fg='white',
                               padx=20, pady=5,
                               command=self.restart_game)
        restart_btn.pack(side=tk.LEFT, padx=10)
        
        quit_btn = tk.Button(control_frame, text="❌ Quit", 
                            font=('Arial', 12, 'bold'), 
                            bg='#e74c3c', fg='white',
                            padx=20, pady=5,
                            command=self.root.quit)
        quit_btn.pack(side=tk.LEFT, padx=10)
    
    def start_game(self):
        self.start_time = time.time()
        self.update_timer()
    
    def update_timer(self):
        if not self.game_active:
            return
            
        elapsed = int(time.time() - self.start_time)
        time_left = max(0, self.time_limit - elapsed)
        self.timer_label.config(text=f"Time: {time_left}")
        
        # Change color based on time left
        if time_left <= 10:
            self.timer_label.config(fg='#e74c3c')
            if time_left <= 5:
                self.timer_label.config(font=('Arial', 20, 'bold'))
        else:
            self.timer_label.config(fg='#2ecc71')
        
        if time_left <= 0:
            self.game_over(False)
            return
        
        # Update every second
        self.root.after(1000, self.update_timer)
        self.update_score()
    
    def update_score(self):
        if not self.game_active:
            return
        elapsed = int(time.time() - self.start_time)
        time_left = max(0, self.time_limit - elapsed)
        self.score = self.matches_found * 100 + time_left * 10
        self.score_label.config(text=f"Score: {self.score}")
    
    def card_click(self, index):
        if not self.game_active or self.waiting:
            return
        
        if self.matched[index]:
            return
        
        # Don't allow clicking the same card twice
        if self.first_index == index:
            return
        
        # Flip the card
        self.buttons[index].config(text=self.symbols[index], 
                                   bg='#ecf0f1', 
                                   fg='#2c3e50')
        
        if self.first_index is None:
            # First card selected
            self.first_index = index
        elif self.second_index is None:
            # Second card selected
            self.second_index = index
            self.waiting = True
            
            # Check match after delay
            self.root.after(1000, self.check_match)
    
    def check_match(self):
        if self.symbols[self.first_index] == self.symbols[self.second_index]:
            # Match found!
            self.matched[self.first_index] = True
            self.matched[self.second_index] = True
            
            # Mark as matched (green)
            self.buttons[self.first_index].config(bg='#27ae60', 
                                                  state='disabled',
                                                  fg='white')
            self.buttons[self.second_index].config(bg='#27ae60', 
                                                   state='disabled',
                                                   fg='white')
            
            self.matches_found += 1
            self.matches_label.config(text=f"Matches: {self.matches_found}/{len(self.symbols)//2}")
            self.update_score()
            
            # Play match effect (change color briefly)
            self.buttons[self.first_index].config(bg='#f1c40f')
            self.buttons[self.second_index].config(bg='#f1c40f')
            self.root.after(200, lambda: self.buttons[self.first_index].config(bg='#27ae60'))
            self.root.after(200, lambda: self.buttons[self.second_index].config(bg='#27ae60'))
            
            # Check victory
            if self.matches_found == len(self.symbols) // 2:
                self.game_over(True)
                return
        else:
            # No match - flip back
            self.buttons[self.first_index].config(text=self.card_back, 
                                                  bg='#95a5a6', 
                                                  fg='white')
            self.buttons[self.second_index].config(text=self.card_back, 
                                                   bg='#95a5a6', 
                                                   fg='white')
        
        # Reset selections
        self.first_index = None
        self.second_index = None
        self.waiting = False
    
    def game_over(self, victory):
        self.game_active = False
        self.update_score()
        
        if victory:
            messagebox.showinfo("🎉 VICTORY! 🎉", 
                               f"Congratulations!\n\n"
                               f"Final Score: {self.score}\n"
                               f"Matches: {self.matches_found}/{len(self.symbols)//2}\n\n"
                               f"Click OK to play again!")
        else:
            messagebox.showwarning("⏰ GAME OVER! ⏰", 
                                  f"Time's up!\n\n"
                                  f"Final Score: {self.score}\n"
                                  f"Matches: {self.matches_found}/{len(self.symbols)//2}\n\n"
                                  f"Click OK to try again!")
        
        self.restart_game()
    
    def restart_game(self):
        # Reset game state
        random.shuffle(self.symbols)
        self.matched = [False] * len(self.buttons)
        self.first_index = None
        self.second_index = None
        self.waiting = False
        self.matches_found = 0
        self.game_active = True
        self.score = 0
        
        # Reset all buttons
        for btn in self.buttons:
            btn.config(text=self.card_back, 
                      bg='#95a5a6', 
                      state='normal',
                      fg='white')
        
        # Reset labels
        self.matches_label.config(text=f"Matches: 0/{len(self.symbols)//2}")
        self.score_label.config(text="Score: 0")
        self.timer_label.config(text="Time: 60", fg='#2ecc71')
        self.timer_label.config(font=('Arial', 18, 'bold'))
        
        # Restart timer
        self.start_time = time.time()
        self.update_timer()

if __name__ == "__main__":
    root = tk.Tk()
    game = MemoryPuzzleGame(root)
    root.mainloop()
    