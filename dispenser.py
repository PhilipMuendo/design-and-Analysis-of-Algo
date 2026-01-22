import tkinter as tk
import random

class CandyDispenser:
    def __init__(self, root):
        self.stack = []

        # Color name → hex mapping
        self.colors = {
            "Red": "#F44336",
            "Pink": "#E91E63",
            "Purple": "#9C27B0",
            "Indigo": "#3F51B5",
            "Blue": "#2196F3",
            "Cyan": "#00BCD4",
            "Green": "#4CAF50",
            "Yellow": "#FFEB3B",
            "Orange": "#FF9800"
        }

        self.canvas = tk.Canvas(root, width=400, height=600, bg="white")
        self.canvas.pack(pady=20)

        frame = tk.Frame(root)
        frame.pack()

        tk.Button(frame, text="PUSH", command=self.push, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="POP", command=self.pop, bg="#f44336", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="PEEK", command=self.peek, bg="#2196F3", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="CHECK SIZE", command=self.check_size, bg="#9C27B0", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="IS EMPTY?", command=self.is_empty, bg="#FF9800", fg="white").pack(side=tk.LEFT, padx=5)

        self.status = tk.Label(root, text="Empty")
        self.status.pack(pady=10)

        self.draw()

    def push(self):
        if len(self.stack) < 10:
            name = random.choice(list(self.colors.keys()))
            self.stack.append((name, self.colors[name]))
            self.status.config(text=f"Pushed: {name} | Size: {len(self.stack)}")
            self.draw()
        else:
            self.status.config(text="FULL!")

    def pop(self):
        if self.stack:
            name, _ = self.stack.pop()
            self.status.config(text=f"Popped: {name} | Size: {len(self.stack)}" if self.stack else "Empty")
            self.draw()
        else:
            self.status.config(text="EMPTY!")

    def peek(self):
        if self.stack:
            name, _ = self.stack[-1]
            self.status.config(text=f"Top candy: {name}")
        else:
            self.status.config(text="Stack is EMPTY")

    def check_size(self):
        self.status.config(text=f"Stack size: {len(self.stack)}")

    def is_empty(self):
        self.status.config(
            text="Stack is EMPTY" if not self.stack else "Stack is NOT empty"
        )

    def draw(self):
        self.canvas.delete("all")

        self.canvas.create_line(150, 50, 150, 500, width=4)
        self.canvas.create_line(250, 50, 250, 500, width=4)
        self.canvas.create_line(150, 500, 250, 500, width=4)

        h = 150 - len(self.stack) * 10

        pts = [(200, 500)]
        for i in range(10):
            pts.append((200 + (40 if i % 2 == 0 else -40), 500 - h * (i + 1) / 10))
        pts.append((200, 500 - h))

        self.canvas.create_line([c for p in pts for c in p], width=3, smooth=True)
        self.canvas.create_rectangle(155, 500 - h, 245, 496 - h, fill="grey")

        y = 500 - h
        for name, color in self.stack:
            self.canvas.create_oval(
                160, y - 30, 240, y,
                fill=color, outline="black", width=2
            )
            y -= 30


root = tk.Tk()
root.title("Candy Stack")
CandyDispenser(root)
root.mainloop()
