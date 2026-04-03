# p227_starter_one_button_shell.py
# Note this will not run in the code editor and must be downloaded

import subprocess
import tkinter as tk
import tkinter.scrolledtext as tksc
from tkinter import filedialog
from tkinter.filedialog import asksaveasfilename


def do_command():
    subprocess.call("ping localhost")


root = tk.Tk()
frame = tk.Frame(root)
frame.pack()


# set up button to run the do_command function
def do_command(command):
    global command_textbox, url_entry

    # If url_entry is blank, use localhost IP address
    url_val = url_entry.get()
    if len(url_val) == 0:
        # url_val = "127.0.0.1"
        url_val = "::1"

    command_textbox.delete(1.0, tk.END)
    command_textbox.insert(tk.END, command + " working....\n")
    command_textbox.update()

    with subprocess.Popen(
        command + " " + url_val,
        stdout=subprocess.PIPE,
        bufsize=1,
        universal_newlines=True,
    ) as p:
        for line in p.stdout:
            command_textbox.insert(tk.END, line)
            command_textbox.update()


def mSave():
    filename = asksaveasfilename(
        defaultextension=".txt",
        filetypes=(
            ("Text files", "*.txt"),
            ("Python files", "*.py *.pyw"),
            ("All files", "*.*"),
        ),
    )
    if filename is None:
        return
    file = open(filename, mode="w")
    text_to_save = command_textbox.get("1.0", tk.END)

    file.write(text_to_save)
    file.close()


ping_btn = tk.Button(
    frame,
    text="Check to see if a URL is up and active",
    command=lambda: do_command("ping"),
    compound="center",
    font=("comic sans", 12),
    bd=0,
    relief="raised",
    cursor="heart",
    bg="olivedrab",
    activebackground="gray",
)
ping_btn.pack()
tracert_btn = tk.Button(
    frame,
    text="tracert",
    command=lambda: do_command("ping"),
    font=("times new roman", 15),
    bd=0,
    relief="sunken",
    cursor="man",
    bg="bisque",
)
tracert_btn.pack()
nslookup_btn = tk.Button(
    frame,
    text="nslookup",
    command=lambda: do_command("ping"),
    font=("courier new", 14),
    bd=0,
    relief="groove",
    cursor="pirate",
    bg="thistle",
)
nslookup_btn.pack()
save_btn = tk.Button(
    frame,
    text="save",
    command=lambda: do_command("mSave"),
    font=("comic sans", 12),
    bd=0,
    relief="ridge",
    cursor="star",
    bg="cadetblue",
)
save_btn.pack()

# creates the frame with label for the text box
frame_URL = tk.Frame(root, pady=10, bg="midnightblue")  # change frame color
frame_URL.pack()
# Adds an output box to GUI.
command_textbox = tksc.ScrolledText(frame, height=10, width=100)
command_textbox.pack()

# decorative label
url_label = tk.Label(
    frame_URL,
    text="Enter a URL of interest: ",
    compound="center",
    font=("comic sans", 14),
    bd=0,
    relief=tk.FLAT,
    cursor="heart",
    fg="lime",
    bg="midnightblue",
)
url_label.pack(side=tk.LEFT)
url_entry = tk.Entry(frame_URL, font=("comic sans", 14))  # change font
url_entry.pack(side=tk.LEFT)

frame = tk.Frame(root, bg="black")  # change frame color
frame.pack()
ping_btn.pack()

root.mainloop()
