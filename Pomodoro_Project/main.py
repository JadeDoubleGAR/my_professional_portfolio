from tkinter import *
import time
import math

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 1
SHORT_BREAK_MIN = 1
LONG_BREAK_MIN = 1
reps = 0
cycle = None
timer_id = None

def start_timer():
    global reps, cycle, timer_id
    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60
    reps += 1

    #Crea il label per il ciclo se non esiste
    if cycle is None:
        cycle = Label(text="✓", bg=YELLOW, highlightthickness=0, fg=GREEN, font=(FONT_NAME, 20, "bold"))
        cycle.grid(row=3, column=1)

    #Reset dei check ogni volta che reps è un multiplo di 8 + 1 (9, 17, 25, ...)
    if reps % 8 == 1:
        cycle.config(text="")  #Resetta i check

    #Aggiornamento dei check (ogni 2 sessioni)
    elif reps > 8:
        cycle.config(text="✓" * ((reps - 8) // 2))
    else:
        cycle.config(text="✓" * (reps // 2))

    #Gestione dei timer e delle pause
    if reps % 8 == 0:
        #Ogni 8° sessione è una pausa lunga
        count_down(long_break_sec)
        label.config(text="Break", bg=YELLOW, highlightthickness=0, fg=RED, font=(FONT_NAME, 50, "bold"))
    elif reps % 2 == 0:
        #Ogni sessione pari è una pausa breve
        count_down(short_break_sec)
        label.config(text="Break", bg=YELLOW, highlightthickness=0, fg=PINK, font=(FONT_NAME, 50, "bold"))
    else:
        #Ogni sessione dispari è una sessione di lavoro
        count_down(work_sec)
        label.config(text="Timer", bg=YELLOW, highlightthickness=0, fg=GREEN, font=(FONT_NAME, 50, "bold"))

def count_down(count):
    global timer_id
    count_min = math.floor(count / 60)
    count_sec = count % 60
    canvas.itemconfig(timer_text, text=f"{count_min:02d}:{count_sec:02d}")
    if count > 0:
        timer_id = window.after(1000, count_down, count - 1)
    else:
        start_timer()

def reset_action():
    global reps, timer_id, cycle
    reps = 0
    if timer_id is not None:
        window.after_cancel(timer_id)
    canvas.itemconfig(timer_text, text="00:00")
    label.config(text="Timer", bg=YELLOW, highlightthickness=0, fg=GREEN, font=(FONT_NAME, 50, "bold"))
    cycle.config(text="")

#Creazione della finestra
window = Tk()
window.title("Pomodoro Project")
window.config(padx=100, pady=50, bg=YELLOW)

#Immagine del pomodoro
tomato_img = PhotoImage(file="tomato.png")
canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)  # width and height as the image
canvas.create_image(100, 112, image=tomato_img)
timer_text = canvas.create_text(100, 130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(row=1, column=1)

#Bottoni di Start e Reset
start_button = Button(text="Start", command=start_timer, highlightthickness=0)
start_button.config(width=5, height=1)
start_button.grid(row=2, column=0)

reset_button = Button(text="Reset", command=reset_action, highlightthickness=0)
reset_button.config(width=5, height=1)
reset_button.grid(row=2, column=2)

#Label per il timer
label = Label(text="Timer", bg=YELLOW, highlightthickness=0, fg=GREEN, font=(FONT_NAME, 50, "bold"))
label.grid(row=0, column=1)

window.mainloop()
