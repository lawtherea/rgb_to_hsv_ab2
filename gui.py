import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageOps

from main import (
    load_rgb_image,
    convert_rgb_to_hsv,
    apply_hsv_adjustments,
    convert_hsv_to_rgb,
    get_hue_range,
    save_rgb_image
)


class RGBHSVApp:
    def __init__(self, root):
        self.root = root
        self.root.title("RGB to HSV Converter")
        self.root.configure(bg="#111827")
        self.root.minsize(980, 650)

        self.center_window(1180, 820)

        self.rgb_image = None
        self.hsv_image = None
        self.result_rgb = None

        self.hue_var = tk.IntVar(value=0)
        self.sat_var = tk.IntVar(value=100)
        self.val_var = tk.IntVar(value=100)

        self.setup_scroll_area()
        self.setup_ui()

    def center_window(self, width, height):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        width = min(width, screen_width - 80)
        height = min(height, screen_height - 80)

        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)

        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def setup_scroll_area(self):
        self.canvas = tk.Canvas(
            self.root,
            bg="#111827",
            highlightthickness=0
        )
        self.canvas.pack(side="left", fill="both", expand=True)

        self.scrollbar = tk.Scrollbar(
            self.root,
            orient="vertical",
            command=self.canvas.yview
        )
        self.scrollbar.pack(side="right", fill="y")

        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.main_frame = tk.Frame(self.canvas, bg="#111827")
        self.main_window = self.canvas.create_window(
            (0, 0),
            window=self.main_frame,
            anchor="nw"
        )

        self.main_frame.bind(
            "<Configure>",
            lambda event: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.bind(
            "<Configure>",
            lambda event: self.canvas.itemconfig(self.main_window, width=event.width)
        )

        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)
        self.canvas.bind_all("<Button-4>", self.on_mousewheel_linux)
        self.canvas.bind_all("<Button-5>", self.on_mousewheel_linux)

    def on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def on_mousewheel_linux(self, event):
        if event.num == 4:
            self.canvas.yview_scroll(-1, "units")
        elif event.num == 5:
            self.canvas.yview_scroll(1, "units")

    def setup_ui(self):
        header = tk.Frame(self.main_frame, bg="#111827")
        header.pack(pady=(18, 8))

        title = tk.Label(
            header,
            text="RGB → HSV Converter",
            font=("Segoe UI", 26, "bold"),
            bg="#111827",
            fg="#F9FAFB"
        )
        title.pack()

        subtitle = tk.Label(
            header,
            text="Load an image, adjust Hue, Saturation, and Brightness, preview the result, and save it.",
            font=("Segoe UI", 11),
            bg="#111827",
            fg="#9CA3AF"
        )
        subtitle.pack(pady=5)

        button_frame = tk.Frame(self.main_frame, bg="#111827")
        button_frame.pack(pady=12)

        self.create_button(button_frame, "Load Image", self.open_image, "#2563EB", 0)
        self.create_button(button_frame, "Reset Adjustments", self.reset_adjustments, "#7C3AED", 1)
        self.create_button(button_frame, "Save Image", self.save_image, "#059669", 2)

        images_container = tk.Frame(self.main_frame, bg="#111827")
        images_container.pack(pady=(12, 18), fill="x", padx=20)

        self.original_canvas = self.create_image_card(
            images_container,
            "Original RGB Image",
            0
        )

        self.result_canvas = self.create_image_card(
            images_container,
            "Generated / Modified Image",
            1
        )

        controls_card = tk.Frame(
            self.main_frame,
            bg="#1F2937",
            padx=24,
            pady=18,
            highlightbackground="#374151",
            highlightthickness=1
        )
        controls_card.pack(pady=(0, 12), padx=45, fill="x")

        controls_title = tk.Label(
            controls_card,
            text="HSV Color Space Adjustments",
            font=("Segoe UI", 15, "bold"),
            bg="#1F2937",
            fg="#F9FAFB"
        )
        controls_title.grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 10))

        self.create_slider(controls_card, "Hue", self.hue_var, -90, 90, 1)
        self.create_slider(controls_card, "Saturation (%)", self.sat_var, 0, 200, 2)
        self.create_slider(controls_card, "Value / Brightness (%)", self.val_var, 0, 200, 3)

        controls_card.grid_columnconfigure(1, weight=1)

        self.status_label = tk.Label(
            self.main_frame,
            text="No image loaded.",
            font=("Segoe UI", 10),
            bg="#111827",
            fg="#9CA3AF"
        )
        self.status_label.pack(pady=(0, 20))

    def create_button(self, parent, text, command, color, column):
        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Segoe UI", 10, "bold"),
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            relief="flat",
            padx=26,
            pady=11,
            cursor="hand2",
            bd=0
        )
        button.grid(row=0, column=column, padx=9)

    def create_image_card(self, parent, title, column):
        card = tk.Frame(
            parent,
            bg="#1F2937",
            padx=14,
            pady=14,
            highlightbackground="#374151",
            highlightthickness=1
        )
        card.grid(row=0, column=column, padx=14, sticky="nsew")

        parent.grid_columnconfigure(column, weight=1)

        label = tk.Label(
            card,
            text=title,
            font=("Segoe UI", 13, "bold"),
            bg="#1F2937",
            fg="#F9FAFB"
        )
        label.pack(pady=(0, 10))

        image_area = tk.Label(
            card,
            text="Image will appear here",
            font=("Segoe UI", 11),
            bg="#111827",
            fg="#6B7280",
            width=58,
            height=16
        )
        image_area.pack(fill="both", expand=True)

        return image_area

    def create_slider(self, parent, label_text, variable, min_value, max_value, row):
        label = tk.Label(
            parent,
            text=label_text,
            font=("Segoe UI", 10, "bold"),
            bg="#1F2937",
            fg="#E5E7EB",
            width=20,
            anchor="w"
        )
        label.grid(row=row, column=0, sticky="w", pady=6)

        slider = tk.Scale(
            parent,
            from_=min_value,
            to=max_value,
            orient="horizontal",
            variable=variable,
            command=lambda value: self.update_result(),
            bg="#1F2937",
            fg="#F9FAFB",
            troughcolor="#374151",
            highlightthickness=0,
            activebackground="#60A5FA",
            length=760
        )
        slider.grid(row=row, column=1, sticky="ew", padx=12, pady=6)

        value_label = tk.Label(
            parent,
            textvariable=variable,
            font=("Segoe UI", 10, "bold"),
            bg="#1F2937",
            fg="#D1D5DB",
            width=5
        )
        value_label.grid(row=row, column=2, pady=6)

    def open_image(self):
        file_path = filedialog.askopenfilename(
            title="Select an image",
            filetypes=[
                ("Images", "*.png *.jpg *.jpeg *.bmp"),
                ("All files", "*.*")
            ]
        )

        if not file_path:
            return

        try:
            self.rgb_image = load_rgb_image(file_path)
            self.hsv_image = convert_rgb_to_hsv(self.rgb_image)

            self.show_image(self.rgb_image, self.original_canvas)
            self.reset_adjustments()

            h_min, h_max = get_hue_range(self.hsv_image)

            self.status_label.config(
                text=f"Image loaded successfully. Hue in OpenCV: min={h_min}, max={h_max}. "
                     "In OpenCV, H ranges from 0 to 179."
            )

        except Exception as error:
            messagebox.showerror("Error", f"Could not open the image.\n\n{error}")

    def update_result(self):
        if self.hsv_image is None:
            return

        adjusted_hsv = apply_hsv_adjustments(
            self.hsv_image,
            hue_shift=self.hue_var.get(),
            saturation_percent=self.sat_var.get(),
            value_percent=self.val_var.get()
        )

        self.result_rgb = convert_hsv_to_rgb(adjusted_hsv)
        self.show_image(self.result_rgb, self.result_canvas)

    def reset_adjustments(self):
        self.hue_var.set(0)
        self.sat_var.set(100)
        self.val_var.set(100)

        if self.hsv_image is not None:
            self.update_result()
            self.status_label.config(
                text="Adjustments reset: Hue = 0, Saturation = 100%, Brightness = 100%."
            )

    def show_image(self, image_array, target_label):
        image = Image.fromarray(image_array)
        image = ImageOps.contain(image, (520, 285))

        photo = ImageTk.PhotoImage(image)

        target_label.config(
            image=photo,
            text="",
            width=520,
            height=285
        )
        target_label.image = photo

    def save_image(self):
        if self.result_rgb is None:
            messagebox.showwarning("Warning", "No image has been generated yet.")
            return

        file_path = filedialog.asksaveasfilename(
            title="Save generated image",
            defaultextension=".png",
            filetypes=[
                ("PNG", "*.png"),
                ("JPEG", "*.jpg"),
                ("All files", "*.*")
            ]
        )

        if not file_path:
            return

        try:
            save_rgb_image(self.result_rgb, file_path)
            messagebox.showinfo("Success", "Image saved successfully!")

        except Exception as error:
            messagebox.showerror("Error", f"Could not save the image.\n\n{error}")


if __name__ == "__main__":
    root = tk.Tk()
    app = RGBHSVApp(root)
    root.mainloop()