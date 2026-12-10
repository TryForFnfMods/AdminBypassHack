import os
import tkinter as tk
import subprocess

def handle_paste(event):
    # Wait 10ms so the pasted text is actually inside the Text widget
    event.widget.after(10, check_for_file_path, event.widget)


def check_for_file_path(text_widget):
    # Read from the clipboard or the text widget directly
    try:
        pasted_text = text_widget.clipboard_get().strip()
    except tk.TclError:
        return

    # Windows "Copy as path" wraps paths in double quotes; strip them
    clean_path = pasted_text.strip('"').strip("'")

    # Check if the string is a valid file or directory on the system
    if os.path.exists(clean_path):


        env = os.environ.copy()
        env["__COMPAT_LAYER"] = "RunAsInvoker"

        installer_path = clean_path

        subprocess.run([installer_path], env=env)

        if os.path.isfile(clean_path):
            print("Type: File")
        elif os.path.isdir(clean_path):
            print("Type: Directory")
    else:
        print(f"Pasted regular text: {pasted_text}")


root = tk.Tk()
root.title("File Path Paste Detector")

text_box = tk.Text(root, height=10, width=50)
text_box.pack(padx=10, pady=10)

# Bind the virtual paste event (works for Ctrl+V, Cmd+V, and right-click Paste)
text_box.bind("<<Paste>>", handle_paste)

root.mainloop()
