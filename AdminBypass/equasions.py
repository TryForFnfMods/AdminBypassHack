import os
import tkinter as tk
import subprocess

def handle_paste(event):
    
    event.widget.after(10, check_for_file_path, event.widget)


def check_for_file_path(text_widget):
    
    try:
        pasted_text = text_widget.clipboard_get().strip()
    except tk.TclError:
        return

    
    clean_path = pasted_text.strip('"').strip("'")

 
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


text_box.bind("<<Paste>>", handle_paste)

root.mainloop()
