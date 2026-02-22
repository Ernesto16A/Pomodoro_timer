from tkinter import *
import math


# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
FONT=("Courier", 24, "bold")
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
REPS = 0
MYTIMER = None

x = 1000

# ---------------------------- TIMER RESET ------------------------------- #
def resettimer():
    global REPS
    window.after_cancel(MYTIMER)
    titlelabel.config(text="Timer", bg=YELLOW, fg=GREEN, font=FONT)
    canvas.itemconfig(timertext, text = "00:00", font=FONT, fill="white")
    checkmark.config(text="")
    REPS = 0

# ---------------------------- TIMER MECHANISM ------------------------------- #
def starttimer():
    global REPS
    REPS += 1

    work_sec = WORK_MIN
    short_break_sec = int(SHORT_BREAK_MIN )
    long_break_sec = LONG_BREAK_MIN

    if REPS % 2 != 0:
        countdown(work_sec)
        titlelabel.config(text = "Work", bg=YELLOW, fg=GREEN, font=FONT)
        print(REPS)
        mark = ""
        work_sessions = math.floor(REPS / 2)
        for _ in range(work_sessions):
            mark += "✔"
        checkmark.config(text=mark)
    elif REPS % 8 == 0:
        countdown(long_break_sec)
        titlelabel.config(text="Long Break", bg=YELLOW, fg=PINK, font=FONT)
    elif REPS % 2 ==0:
        countdown(short_break_sec)
        titlelabel.config(text="short Break", bg=YELLOW, fg=RED, font=FONT)



# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def countdown(count):
    global REPS
    global MYTIMER
    countmin = math.floor(count/60)
    countsec = count % 60
    if countsec < 10:
        countsec = f"0{countsec}"
    if countmin < 10:
        countmin = f"0{countmin}"

    canvas.itemconfig(timertext, text=f"{countmin}:{countsec}")
    if count>0:
        MYTIMER = window.after(1000, countdown, count -1)
    else:
        starttimer()



# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)




canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100,112, image=tomato_img)

timertext = canvas.create_text(100,112, text="00:00", font=FONT, fill="white")
canvas.grid(column=2, row=2)

titlelabel = Label(text = "Timer", bg=YELLOW, fg=GREEN, font=FONT)
titlelabel.grid(column=2, row =1)

startbutton = Button(text="starty", highlightthickness=0, bg=RED, command=starttimer)
startbutton.grid(column=1, row=3)

resetbutton = Button(text="resety", highlightthickness=0, bg=PINK, command=resettimer)
resetbutton.grid(column=3, row=3)

checkmark = Label(text="", bg=YELLOW, fg=GREEN, font=FONT)
checkmark.grid(column=2, row=4)










window.mainloop()