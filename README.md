# Typing Test

A Python desktop typing test built with Tkinter that tracks speed and accuracy in real time.

---

## 📌 Overview

This project is a timed typing test application where the user types for a set amount of time.
Instead of a single sentence, the program keeps generating sentences as you type so the test does not end early.

The application also provides real time feedback by highlighting the text based on your typing accuracy.

---

## ✨ Features

* ⏱️ 60-second timed typing test
* 🔁 Continuous text generation (infinite typing flow)
* ⚡ Real time WPM (words per minute) calculation
* 🎯 Real time accuracy tracking
* 🟢 Correct text shown in green
* 🔴 Mistakes shown in red
* 🟡 Current typing position highlighted
* 📊 Progress updates while typing
* 💾 Best WPM and accuracy saved locally (JSON)

---

## 🎨 Visual Feedback

The typing prompt updates live as you type:

* **Green text** → correctly typed characters
* **Red text** → where your input no longer matches
* **Yellow highlight** → your current typing position

This makes it easier to track mistakes and stay focused while typing.

---

## 🖥️ Interface

The app is built using Tkinter and includes:

* a scrollable text area for the typing prompt
* a typing input box
* live stats (WPM, accuracy, timer)
* best score display
* restart button

---

## ⚙️ How It Works

* A random set of sentences is generated at the start
* When you begin typing, the timer starts automatically
* As you type, the app:

  * compares your input to the prompt
  * updates WPM and accuracy
  * highlights correct and incorrect characters
* When you get near the end of the text, more sentences are added
* The test ends when the timer reaches 0

---

## ▶️ How to Run

Make sure Python is installed, then run:

```bash
python main.py
```

or

```bash
python3 main.py
```

---

## 📁 Project Structure

```text
typing-speed-test/
    main.py                   # main app
    typing_score.json         # stores best scores
    README.md                 # project documentation
```

---

## 🧠 What I Learned

This project helped me practice:

* Python GUI development using Tkinter
* handling real time user input
* updating UI dynamically
* working with JSON for saving data
* calculating typing speed and accuracy
* structuring a small application cleanly

---
