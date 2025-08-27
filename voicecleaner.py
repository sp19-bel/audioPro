import tkinter as tk
from tkinter import filedialog, messagebox
from pydub import AudioSegment
from pydub.effects import normalize
import random
import math
# Function to process audio
def process_audio(input_path, output_path):
    audio = AudioSegment.from_file(input_path)
    normalized_audio = normalize(audio)
    filtered_audio = normalized_audio.low_pass_filter(3000)
    filtered_audio.export(output_path, format="ogg")
    print("Audio processing complete. Cleaned audio saved as 'output_audio.ogg'.")


# Function to open the input file
def open_file():
    file_path = filedialog.askopenfilename(
        filetypes=[
            ("Audio Files", "*.ogg *.mp3 *.wav *.flac *.aac *.m4a *.wma *.aiff *.aif *.opus")
        ]
    )
    if file_path:
        entry_input.delete(0, tk.END)
        entry_input.insert(0, file_path)


# Function to save the output file
def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".ogg",
        filetypes=[("OGG Files", "*.ogg"), ("All Files", "*.*")]
    )
    if file_path:
        entry_output.delete(0, tk.END)
        entry_output.insert(0, file_path)


# Function to handle the process button click
def process_button_clicked():
    input_path = entry_input.get()
    output_path = entry_output.get()
    if not input_path or not output_path:
        messagebox.showerror("Error", "Please select both input and output files.")
        return

    try:
        process_audio(input_path, output_path)
        messagebox.showinfo("Success", f"Audio processing complete. Cleaned audio saved as '{output_path}'.")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# Function to create the text rain effect
def text_rain(canvas, width, height):
    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ123456789001010100101010101011001010101010101010101010101"
    drops = [random.randint(0, height) for _ in range(width)]

    def create_rain():
        canvas.delete("all")
        for i in range(width):
            text = random.choice(letters)
            canvas.create_text(i * 20, drops[i] * 20, text=text, fill="green", font=("Courier", 20))
            if random.random() > 0.95:
                drops[i] = 0
            drops[i] = (drops[i] + 1) % height
        canvas.after(50, create_rain)

    create_rain()


# Function to create random lines and typing letters effect
def draw_random_lines_and_letters(canvas, width, height):
    center_x, center_y = width // 2, height // 2
    radius = min(center_x, center_y) - 10

    def create_effects():
        canvas.delete("all")
        for _ in range(100):
            angle = random.uniform(0, 2 * math.pi)
            x = center_x + radius * math.cos(angle)
            y = center_y + radius * math.sin(angle)
            canvas.create_line(center_x, center_y, x, y, fill="green")

        for _ in range(50):
            x = random.randint(0, width)
            y = random.randint(0, height)
            canvas.create_text(x, y, fill="green", font=("Courier", 20))

        canvas.after(500, create_effects)

    create_effects()


# Create the main window
root = tk.Tk()
root.title("Audio Processor")
root.geometry("800x800")  # Increased window size

# Create and place the widgets
frame_left = tk.Frame(root)
frame_left.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

label_input = tk.Label(frame_left, text="Input Audio File:")
label_input.grid(row=0, column=0, padx=10, pady=10)

entry_input = tk.Entry(frame_left, width=50)
entry_input.grid(row=0, column=1, padx=10, pady=10)
button_browse_input = tk.Button(frame_left, text="Browse...", command=open_file)
button_browse_input.grid(row=0, column=2, padx=10, pady=10)
label_output = tk.Label(frame_left, text="Output Audio File:")
label_output.grid(row=1, column=0, padx=10, pady=10)
entry_output = tk.Entry(frame_left, width=50)
entry_output.grid(row=1, column=1, padx=10, pady=10)
button_browse_output = tk.Button(frame_left, text="Save As...", command=save_file)
button_browse_output.grid(row=1, column=2, padx=10, pady=10)
button_process = tk.Button(frame_left, text="Process Audio", command=process_button_clicked)
button_process.grid(row=2, column=1, padx=10, pady=20)
frame_right = tk.Frame(root)
frame_right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
frame_top_right = tk.Frame(frame_right)
frame_top_right.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
canvas_rain = tk.Canvas(frame_top_right, bg="black")
canvas_rain.pack(fill=tk.BOTH, expand=True)
frame_bottom_right = tk.Frame(frame_right)
frame_bottom_right.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True)
canvas_lines_letters = tk.Canvas(frame_bottom_right, bg="black")
canvas_lines_letters.pack(fill=tk.BOTH, expand=True)
# Start the text rain effect
text_rain(canvas_rain, 100, 40)  # Adjust the numbers for the effect's appearance
# Start the random lines and typing letters effect
draw_random_lines_and_letters(canvas_lines_letters, 800, 400)

# Start the main event loop
root.mainloop()
