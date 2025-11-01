import tkinter as tk
from tkinter import filedialog  # lets us choose folders
from file_organizer import organize_folder
selected_folder=""
def select_folder():
    global selected_folder
    selected_folder = filedialog.askdirectory()  # opens folder picker
    if selected_folder:
        label.config(text=f"Selected Folder:\n{selected_folder}")  # updates label

def organize_files():
    global selected_folder
    if not selected_folder:
        label.config(text="Please select a folder first!")
        return

    organize_folder(selected_folder)
    label.config(text="✅ Files organized successfully!")



# Create window
root = tk.Tk()
root.title("File Organizer GUI")
root.geometry("500x500")

# Create a label
label = tk.Label(root, text="No folder selected yet.", font=("Arial", 12))
label.pack(pady=20)  

# Create a button
button = tk.Button(root, text="Select Folder", command=select_folder, font=("Arial", 12))
button.pack(pady=10)

#organize files button
button = tk.Button(root, text="organize Folder", command=organize_files, font=("Arial", 12))
button.pack(pady=10)

root.mainloop()
