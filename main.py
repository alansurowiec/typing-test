import tkinter as tk
from tkinter import messagebox, scrolledtext
import random
import time
import json
import os

FILE_NAME = "typing_score.json"
TEST_TIME = 60

SENTENCES = [
    "The quick brown fox jumps over the lazy dog.",
    "Practice makes progress when you keep showing up.",
    "Learning to code takes patience and consistency.",
    "Small projects can teach big lessons over time.",
    "Typing faster comes from focus and repetition.",
    "Good habits are built one day at a time.",
    "Simple programs can still be useful and well designed.",
    "Focus on accuracy first and speed will improve later.",
    "Writing code becomes easier when you practice often.",
    "Real progress usually comes from steady effort."
]


def load_best_score():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                data = json.load(file)
                return data.get("best_wpm", 0), data.get("best_accuracy", 0)
        except:
            return 0, 0
    return 0, 0


def save_best_score(best_wpm, best_accuracy):
    data = {
        "best_wpm": best_wpm,
        "best_accuracy": best_accuracy
    }

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


class TypingSpeedTest:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Test")
        self.root.geometry("940x600")
        self.root.minsize(800, 520)

        self.full_text = ""
        self.start_time = None
        self.test_running = False
        self.after_id = None
        self.time_left = TEST_TIME
        self.finished = False

        self.best_wpm, self.best_accuracy = load_best_score()

        self.make_widgets()
        self.new_test()

    def make_widgets(self):
        main_frame = tk.Frame(self.root, padx=16, pady=16)
        main_frame.pack(fill="both", expand=True)

        title_label = tk.Label(main_frame, text="Typing Speed Test", font=("Arial", 20, "bold"))
        title_label.pack(anchor="w")

        info_label = tk.Label(
            main_frame,
            text="You have 60 seconds. Green means correct, red means wrong, and yellow shows where you are.",
            font=("Arial", 11)
        )
        info_label.pack(anchor="w", pady=(4, 12))

        score_frame = tk.Frame(main_frame)
        score_frame.pack(fill="x", pady=(0, 10))

        self.wpm_label = tk.Label(score_frame, text="WPM: 0", font=("Arial", 11, "bold"))
        self.wpm_label.pack(side="left", padx=(0, 18))

        self.accuracy_label = tk.Label(score_frame, text="Accuracy: 100%", font=("Arial", 11, "bold"))
        self.accuracy_label.pack(side="left", padx=(0, 18))

        self.time_label = tk.Label(score_frame, text=f"Time Left: {TEST_TIME}s", font=("Arial", 11, "bold"))
        self.time_label.pack(side="left", padx=(0, 18))

        self.best_label = tk.Label(
            score_frame,
            text=f"Best: {self.best_wpm} WPM | {self.best_accuracy}%",
            font=("Arial", 11, "bold")
        )
        self.best_label.pack(side="right")

        sentence_title = tk.Label(main_frame, text="Text to Type", font=("Arial", 12, "bold"))
        sentence_title.pack(anchor="w")

        self.sentence_box = scrolledtext.ScrolledText(
            main_frame,
            height=8,
            font=("Arial", 13),
            wrap="word",
            padx=12,
            pady=12
        )
        self.sentence_box.pack(fill="x", pady=(4, 12))
        self.sentence_box.config(state="disabled")

        self.sentence_box.tag_config("correct", foreground="#2e8b57")
        self.sentence_box.tag_config("wrong", foreground="#c62828")
        self.sentence_box.tag_config("current", background="#fff3a3")
        self.sentence_box.tag_config("upcoming", foreground="#333333")

        entry_title = tk.Label(main_frame, text="Your Input", font=("Arial", 12, "bold"))
        entry_title.pack(anchor="w")

        self.text_entry = tk.Text(main_frame, height=8, font=("Arial", 13), wrap="word")
        self.text_entry.pack(fill="both", expand=False, pady=(4, 12))
        self.text_entry.bind("<KeyPress>", self.start_test)
        self.text_entry.bind("<KeyRelease>", self.update_live_stats)

        bottom_frame = tk.Frame(main_frame)
        bottom_frame.pack(fill="x")

        self.status_label = tk.Label(bottom_frame, text="Start typing to begin.", font=("Arial", 10))
        self.status_label.pack(side="left")

        button_frame = tk.Frame(bottom_frame)
        button_frame.pack(side="right")

        new_button = tk.Button(button_frame, text="Restart Test", command=self.new_test)
        new_button.pack(side="left")

    def build_text(self):
        parts = []
        for i in range(12):
            parts.append(random.choice(SENTENCES))
        return " ".join(parts)

    def extend_text_if_needed(self, typed_text):
        remaining = len(self.full_text) - len(typed_text)
        if remaining < 120:
            self.full_text += " " + self.build_text()

    def display_text_colors(self, typed_text):
        self.sentence_box.config(state="normal")
        self.sentence_box.delete("1.0", tk.END)

        correct_length = 0
        smaller_length = min(len(typed_text), len(self.full_text))

        for i in range(smaller_length):
            if typed_text[i] == self.full_text[i]:
                correct_length += 1
            else:
                break

        correct_part = self.full_text[:correct_length]
        wrong_part = ""

        if len(typed_text) > correct_length:
            wrong_part = self.full_text[correct_length:len(typed_text)]

        current_char = ""
        if len(typed_text) < len(self.full_text):
            current_char = self.full_text[len(typed_text)]

        upcoming_part = ""
        if len(typed_text) + 1 <= len(self.full_text):
            upcoming_part = self.full_text[len(typed_text) + 1:]

        if correct_part != "":
            self.sentence_box.insert(tk.END, correct_part, "correct")

        if wrong_part != "":
            self.sentence_box.insert(tk.END, wrong_part, "wrong")

        if current_char != "":
            self.sentence_box.insert(tk.END, current_char, "current")

        if upcoming_part != "":
            self.sentence_box.insert(tk.END, upcoming_part, "upcoming")

        if len(typed_text) > 0:
            scroll_index = f"1.0 + {max(0, len(typed_text) - 20)} chars"
            self.sentence_box.see(scroll_index)
        else:
            self.sentence_box.see("1.0")

        self.sentence_box.config(state="disabled")

    def new_test(self):
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

        self.full_text = self.build_text()
        self.display_text_colors("")

        self.text_entry.config(state="normal")
        self.text_entry.delete("1.0", tk.END)
        self.wpm_label.config(text="WPM: 0")
        self.accuracy_label.config(text="Accuracy: 100%")
        self.time_label.config(text=f"Time Left: {TEST_TIME}s")
        self.status_label.config(text="Start typing to begin.")

        self.start_time = None
        self.test_running = False
        self.time_left = TEST_TIME
        self.finished = False
        self.text_entry.focus()

    def start_test(self, event=None):
        if self.finished:
            return "break"

        if not self.test_running:
            self.start_time = time.time()
            self.test_running = True
            self.update_timer()

    def update_timer(self):
        if self.test_running and self.start_time is not None:
            elapsed_time = time.time() - self.start_time
            self.time_left = max(0, TEST_TIME - elapsed_time)
            self.time_label.config(text=f"Time Left: {self.time_left:.1f}s")

            if self.time_left <= 0:
                self.finish_test()
            else:
                self.after_id = self.root.after(100, self.update_timer)

    def calculate_accuracy(self, typed_text):
        if len(typed_text) == 0:
            return 100

        correct_chars = 0
        smaller_length = min(len(typed_text), len(self.full_text))

        for i in range(smaller_length):
            if typed_text[i] == self.full_text[i]:
                correct_chars += 1

        accuracy = (correct_chars / len(typed_text)) * 100
        return round(accuracy, 1)

    def calculate_wpm(self, typed_text, elapsed_time):
        if elapsed_time <= 0:
            return 0

        words_typed = len(typed_text) / 5
        minutes = elapsed_time / 60
        wpm = words_typed / minutes
        return round(wpm, 1)

    def update_live_stats(self, event=None):
        if self.finished:
            return

        typed_text = self.text_entry.get("1.0", "end-1c")

        if self.start_time is None:
            self.display_text_colors(typed_text)
            return

        self.extend_text_if_needed(typed_text)
        self.display_text_colors(typed_text)

        elapsed_time = time.time() - self.start_time
        accuracy = self.calculate_accuracy(typed_text)
        wpm = self.calculate_wpm(typed_text, elapsed_time)

        self.wpm_label.config(text=f"WPM: {wpm}")
        self.accuracy_label.config(text=f"Accuracy: {accuracy}%")

        self.update_status(typed_text)

    def update_status(self, typed_text):
        if typed_text == "":
            self.status_label.config(text="Start typing to begin.")
            return

        smaller_length = min(len(typed_text), len(self.full_text))
        has_error = False

        for i in range(smaller_length):
            if typed_text[i] != self.full_text[i]:
                has_error = True
                break

        if has_error:
            self.status_label.config(text="Red text shows where your typing no longer matches.")
        else:
            self.status_label.config(text="Green text is correct. Yellow shows your current position.")

    def finish_test(self):
        if self.finished:
            return

        self.finished = True
        self.test_running = False

        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

        typed_text = self.text_entry.get("1.0", "end-1c")

        if self.start_time is None:
            return

        elapsed_time = TEST_TIME
        accuracy = self.calculate_accuracy(typed_text)
        wpm = self.calculate_wpm(typed_text, elapsed_time)

        self.wpm_label.config(text=f"WPM: {wpm}")
        self.accuracy_label.config(text=f"Accuracy: {accuracy}%")
        self.time_label.config(text="Time Left: 0.0s")
        self.text_entry.config(state="disabled")
        self.display_text_colors(typed_text)

        updated = False

        if wpm > self.best_wpm:
            self.best_wpm = wpm
            updated = True

        if accuracy > self.best_accuracy:
            self.best_accuracy = accuracy
            updated = True

        if updated:
            save_best_score(self.best_wpm, self.best_accuracy)
            self.best_label.config(text=f"Best: {self.best_wpm} WPM | {self.best_accuracy}%")

        self.status_label.config(text="Time is up. Press Restart Test to try again.")

        result_text = f"Time is up!\n\nWPM: {wpm}\nAccuracy: {accuracy}%\nTest Length: {TEST_TIME} seconds"
        messagebox.showinfo("Results", result_text)


root = tk.Tk()
app = TypingSpeedTest(root)
root.mainloop()
