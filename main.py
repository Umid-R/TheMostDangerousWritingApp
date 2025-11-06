from tkinter import *
import tkmacosx as mc
from tkinter import Tk, Text


window = Tk()
window.title('The Most Dangerous Writing App')
window.config(bg='#476EAE')
window.attributes('-fullscreen', True)

# Timer settings
total_seconds = 6
timer_started = False
fade_after_id=None
fade_started=False
seconds=5

# Column 0: Exit button
button_exit = mc.Button(window, text='X', borderless=1, bg="#476EAE", width=50, height=30, command=window.destroy)
button_exit.grid(row=0, column=0, sticky="nw", padx=(30,100), pady=20)

# Column 1: Text area (fixed width, height)
text_area = Text(window, width=30, height=24, bg="#476EAE", fg="#FFFFFF", bd=0, highlightthickness=0,font=("Arial", 20),wrap='word',insertbackground="#FFFFFF")
text_area.grid(row=0, column=1, sticky="n", padx=300, pady=60)

# Column 2: Timer label
label1 = Label(window, text=seconds, font=("Arial", 18), bg="#476EAE", fg="white")
label1.grid(row=0, column=2, sticky="ne", padx=(100,30), pady=20)

# Column 1, Row 1: Word Counter
word_label=Label(window,text='0 words', font=("Arial", 18), bg="#476EAE", fg="white")
word_label.grid(column=1,row=1)


#####Functions

# Removes the placeholder 
def remove_placeholder(event):
    if text_area.get("1.0", "end-1c") == "Start typing...":
        text_area.delete("1.0", "end")
        text_area.config(fg="#FFFFFF")  
        

# Inserts the placeholder
def monitor():
    if len(text_area.get("1.0", "end-1c"))==0:
        # insert placeholder initially
        text_area.insert("1.0", "Start typing...")
        text_area.mark_set("insert", "1.0")
        text_area.config(fg="#CACACA")
    window.after(100,monitor)



# Smooth background fade over 3 seconds
def fade_bg(start_color="#476EAE", end_color="#FF0000", duration=3000):
    global fade_after_id
    steps = 30  # number of steps for smooth fade
    delay = duration // steps

    def hex_to_rgb(hex_color):
        hex_color = hex_color.lstrip("#")
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    def rgb_to_hex(rgb):
        return "#{:02x}{:02x}{:02x}".format(*rgb)

    start_rgb = hex_to_rgb(start_color)
    end_rgb = hex_to_rgb(end_color)
    delta = [(e - s) / steps for s, e in zip(start_rgb, end_rgb)]

    def step(i=0):
        global fade_after_id
        if i > steps:
            fade_after_id = None
            return
        new_rgb = [int(start_rgb[j] + delta[j]*i) for j in range(3)]
        color = rgb_to_hex(new_rgb)
        window.config(bg=color)
        text_area.config(bg=color)
        label1.config(bg=color)
        word_label.config(bg=color)
        fade_after_id = window.after(delay, lambda: step(i+1))

    step()

# Restart
def restart():
    global timer_started, total_seconds,fade_after_id,fade_started,seconds
    if fade_after_id :
            window.after_cancel(fade_after_id)
            fade_after_id=None
    text_area.delete("1.0", "end")
    text_area.bind("<Key>",start_timer,add="+")
    window.after(100,monitor)
    text_area.bind("<Key>", remove_placeholder,add="+")
    window.after(100, lambda: text_area.focus_set())
    total_seconds = 6
    timer_started = False
    fade_after_id=None
    fade_started=False
    seconds=5
    window.config(bg='#476EAE')
    text_area.config(bg='#476EAE')
    label1.config(bg='#476EAE')
    word_label.config(bg='#476EAE')
    label1.config(text=seconds)
    
    


#Timer   
timer_started=False
def countdown():
    global seconds, fade_started,fade_after_id
   
    if seconds==0:
        print("time_out")
        restart()
        return

    if  not fade_started and seconds<4:
        fade_bg()
        fade_started=True
        
    seconds-=1
    label1.config(text=seconds)
    print(seconds)
    window.after(1000,countdown)

def start_timer(event):
    
    global timer_started, seconds, fade_started, fade_after_id
    
    content = text_area.get("1.0", "end-1c")
    count=len(content.split())
    word_label.config(text=f'{count} words')
    
    if event.char!=' ' and event.keysym!='BackSpace':
        seconds=6
        if fade_after_id :
            window.after_cancel(fade_after_id)
            fade_after_id=None
        window.config(bg='#476EAE')
        text_area.config(bg='#476EAE')
        label1.config(bg='#476EAE')
        word_label.config(bg='#476EAE')
        fade_started=False
    
    if not timer_started:
        timer_started=True
        countdown()
        
        
    



# Start the timer
text_area.bind("<Key>",start_timer,add="+")
window.after(100,monitor)
text_area.bind("<Key>", remove_placeholder,add="+")

# auto-focus on this widget AFTER window has rendered
window.after(100, lambda: text_area.focus_set())


window.mainloop()
