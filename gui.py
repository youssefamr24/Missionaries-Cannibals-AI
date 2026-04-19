import tkinter as tk
from tkinter import messagebox
import time
from search import breadth_first_search

class MissionariesGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("FCAI-CU: Missionaries & Cannibals Solver")
        self.root.geometry("800x400")
        
        # Colors for UI/UX
        self.bank_color = "#7ed6df"
        self.river_color = "#70a1ff"
        self.m_color = "#eb4d4b" # Missionary red
        self.c_color = "#6ab04c" # Cannibal green
        
        self.setup_ui()

    def setup_ui(self):
        # Canvas for drawing the river and banks
        self.canvas = tk.Canvas(self.root, width=800, height=300, bg=self.river_color)
        self.canvas.pack(pady=20)
        
        # Draw Banks
        self.canvas.create_rectangle(0, 0, 200, 300, fill=self.bank_color, outline="")
        self.canvas.create_rectangle(600, 0, 800, 300, fill=self.bank_color, outline="")
        
        # Control Button
        self.solve_btn = tk.Button(self.root, text="Run BFS Animation", 
                                   command=self.animate_solve, font=('Arial', 12, 'bold'))
        self.solve_btn.pack()
        
        # Initial display
        self.draw_state(3, 3, 1)

    def draw_state(self, m_l, c_l, boat):
        self.canvas.delete("char") # Clear current characters
        
        # Draw Missionaries and Cannibals on Left Bank
        for i in range(m_l):
            self.canvas.create_oval(20, 40 + (i*40), 50, 70 + (i*40), fill=self.m_color, tags="char")
        for i in range(c_l):
            self.canvas.create_rectangle(70, 40 + (i*40), 100, 70 + (i*40), fill=self.c_color, tags="char")
            
        # Draw Missionaries and Cannibals on Right Bank
        for i in range(3 - m_l):
            self.canvas.create_oval(750, 40 + (i*40), 780, 70 + (i*40), fill=self.m_color, tags="char")
        for i in range(3 - c_l):
            self.canvas.create_rectangle(700, 40 + (i*40), 730, 70 + (i*40), fill=self.c_color, tags="char")
            
        # Draw Boat
        boat_x = 210 if boat == 1 else 500
        self.canvas.create_polygon(boat_x, 200, boat_x + 90, 200, boat_x + 70, 230, boat_x + 20, 230, 
                                   fill="#535c68", tags="char")
        
        self.root.update()

    def animate_solve(self):
        self.solve_btn.config(state="disabled")
        
        # Call BFS from your search.py
        solution_node = breadth_first_search()
        
        if not solution_node:
            messagebox.showerror("Error", "No solution found!")
            return

        # Reconstruct path
        path = []
        curr = solution_node
        while curr:
            path.append(curr)
            curr = curr.parent
        path.reverse()

        # Animation Loop
        for step in path:
            self.draw_state(step.m_left, step.c_left, step.boat)
            time.sleep(1.0) # Delay to observe the crossing
            
        messagebox.showinfo("Success", "Everyone crossed safely!")
        self.solve_btn.config(state="normal")

if __name__ == "__main__":
    root = tk.Tk()
    app = MissionariesGUI(root)
    root.mainloop()