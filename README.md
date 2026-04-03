# 2.2.7 Creating a Command Line GUI

## Requirements
In this project, you will create an easy-to-use GUI that meets the following specifications:
* Incorporates the command line tools you have learned in previous lessons.
* Allows the user to input a target domain (i.e., www.pltw.org) and use that domain with each of the commands.
* Outputs the results inside of the GUI.
* Allows the user to save the results to a file.

## Brainstorming/Planning Documentation

**What command-line tools will be used in the GUI?** Ping, tracert, and nslookup. There will also be a save function.

**What parameters do the commands take?** It takes in a URL that the user provides.

**How should the information be displayed?** It should be displayed on the application like a terminal.

## Design

**Run the code and observe what happens. Do you see any areas that could be improved on the GUI?** The formatting could be nicer, like the button could look nicer. There could be padding around the button so the window is larger.

**Observe the libraries imported into this code. There will be several of them. Record each of the imported libraries and describe the purpose of each.**
* **import subprocess** - execute external commands directly from Python script
* **import tkinter as tk** - create GUI
* **import tkinter.scrolledtext as tksc** - multiline Text widget with vertical scrollbar
* **from tkinter import filedialog** - create file and directory selection windows in GUI
* **from tkinter.filedialog import asksaveasfilename** - open “save as” dialog box, returned opened file object

## Evaluate the Solution

**Can you read and understand your classmate’s program?** Yes

**Is it well commented?** Yes

**Are variables well named?** Yes

**Is it well structured and logical?** Yes

**How are iteration and conditional execution used in each of your programs?** It checks if my URL value is 0 and if a file name is provided.

## Conclusion

**How does creating a GUI for a project benefit end-users?** It makes applications more user-friendly since not everyone can use a terminal.

**What did you find most difficult about designing the GUI and why?** Understanding the instructions on the project and understanding how the code worked.
