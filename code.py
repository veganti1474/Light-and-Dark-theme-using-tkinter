from tkinter import *

# Create the main window
root = Tk()
root.title("Theme Toggle")
root.geometry("400x300")
root.config(bg='white')

# Track the current theme
is_light = True

# Toggle function
def toggle():
    global is_light
    if is_light:
        button.config(image=dark_mode_img, bg='#1c1c1c', activebackground='#1c1c1c')
        root.config(bg='#1c1c1c')
        is_light = False
    else:
        button.config(image=light_mode_img, bg='white', activebackground='white')
        root.config(bg='white')
        is_light = True

# Load your images
light_mode_img = PhotoImage(file="LIGHT MODE.png")
dark_mode_img = PhotoImage(file="dark.png")

# Create the button
button = Button(root, image=light_mode_img, command=toggle, bd=0, bg='white', activebackground='white')
button.pack(pady=80)

# Run the GUI
root.mainloop()
 # type: ignore