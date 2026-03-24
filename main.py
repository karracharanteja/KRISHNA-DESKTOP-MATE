import tkinter as tk
from PIL import Image, ImageTk

root = tk.Tk()

# Remove window border
root.overrideredirect(True)

# Always stay on top
root.attributes("-topmost", True)

# Transparent background
root.attributes("-transparentcolor", "white")

# Load image
img = Image.open("assets/krishna.png")
img = img.resize((150, 150))
photo = ImageTk.PhotoImage(img)

# Create label
label = tk.Label(root, image=photo, bg="white")
label.pack()

# Set position
root.geometry("200x200+500+300")

# Drag functionality
def start_drag(event):
    root.x = event.x
    root.y = event.y

def drag(event):
    x = root.winfo_pointerx() - root.x
    y = root.winfo_pointery() - root.y
    root.geometry(f"+{x}+{y}")

label.bind("<Button-1>", start_drag)
label.bind("<B1-Motion>", drag)

root.mainloop()