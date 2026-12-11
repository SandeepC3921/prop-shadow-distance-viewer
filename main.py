
import tkinter as tk
from tkinter import ttk
import math

# ==========================================
# PROP SHADOW DISTANCE VIEWER
# ==========================================

BG = "#07152f"
PANEL = "#102b55"
CARD = "#123b78"
CYAN = "#32d8ef"
WHITE = "#f4f8ff"
MUTED = "#a8c4e8"
YELLOW = "#ffd166"
ORANGE = "#ff9944"

class PropShadowViewer:

    def __init__(self, root):
        self.root = root
        self.root.title("Prop Shadow Distance Viewer")
        self.root.geometry("1200x800")
        self.root.minsize(950, 650)
        self.root.configure(bg=BG)

        self.object_x = 0.50
        self.object_y = 0.65
        self.dragging = False

        self.create_header()
        self.create_dashboard()
        self.create_main_content()
        self.update_scene()

    # ======================================
    # HEADER
    # ======================================

    def create_header(self):
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=25, pady=18)

        tk.Label(
            header,
            text="PROP SHADOW DISTANCE VIEWER",
            font=("Segoe UI", 23, "bold"),
            fg=CYAN,
            bg=BG
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Explore how lamp and prop distances affect stage shadows",
            font=("Segoe UI", 11),
            fg=MUTED,
            bg=BG
        ).pack(anchor="w", pady=5)

    # ======================================
    # DASHBOARD
    # ======================================

    def create_dashboard(self):
        dashboard = tk.Frame(self.root, bg=BG)
        dashboard.pack(fill="x", padx=25, pady=10)

        self.distance_label = self.create_stat(
            dashboard, "LAMP DISTANCE", "50%"
        )
        self.object_label = self.create_stat(
            dashboard, "PROP POSITION", "50%"
        )
        self.shadow_label = self.create_stat(
            dashboard, "SHADOW SIZE", "100%"
        )

    def create_stat(self, parent, title, value):
        card = tk.Frame(
            parent,
            bg=CARD,
            highlightbackground="#167cc5",
            highlightthickness=1
        )
        card.pack(side="left", fill="both", expand=True, padx=6)

        tk.Label(
            card,
            text=title,
            bg=CARD,
            fg=MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack(pady=(12, 3))

        label = tk.Label(
            card,
            text=value,
            bg=CARD,
            fg=YELLOW,
            font=("Segoe UI", 19, "bold")
        )
        label.pack(pady=(2, 12))

        return label

    # ======================================
    # MAIN CONTENT
    # ======================================

    def create_main_content(self):
        main = tk.Frame(self.root, bg=BG)
        main.pack(fill="both", expand=True, padx=25, pady=10)

        # LEFT CONTROL PANEL

        controls = tk.Frame(
            main, bg=PANEL, width=300
        )
        controls.pack(side="left", fill="y", padx=(0, 12))
        controls.pack_propagate(False)

        tk.Label(
            controls,
            text="LIGHT & PROP CONTROLS",
            font=("Segoe UI", 15, "bold"),
            bg=PANEL,
            fg=CYAN
        ).pack(anchor="w", padx=18, pady=20)

        tk.Label(
            controls,
            text="Lamp Distance",
            bg=PANEL,
            fg=WHITE,
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", padx=18, pady=8)

        self.lamp_slider = tk.Scale(
            controls,
            from_=20,
            to=100,
            orient="horizontal",
            bg=PANEL,
            fg=WHITE,
            troughcolor=CARD,
            highlightthickness=0,
            activebackground=CYAN,
            command=self.update_scene
        )
        self.lamp_slider.set(50)
        self.lamp_slider.pack(fill="x", padx=18)

        tk.Label(
            controls,
            text="Prop Height",
            bg=PANEL,
            fg=WHITE,
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", padx=18, pady=(25, 8))

        self.height_slider = tk.Scale(
            controls,
            from_=30,
            to=100,
            orient="horizontal",
            bg=PANEL,
            fg=WHITE,
            troughcolor=CARD,
            highlightthickness=0,
            activebackground=YELLOW,
            command=self.update_scene
        )
        self.height_slider.set(65)
        self.height_slider.pack(fill="x", padx=18)

        tk.Label(
            controls,
            text="Shadow Preview",
            bg=PANEL,
            fg=CYAN,
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", padx=18, pady=(30, 10))

        self.info_label = tk.Label(
            controls,
            text="Move the lamp slider or drag the prop.",
            bg=CARD,
            fg=WHITE,
            font=("Segoe UI", 10),
            wraplength=240,
            justify="left",
            padx=12,
            pady=15
        )
        self.info_label.pack(fill="x", padx=15)

        tk.Button(
            controls,
            text="RESET SCENE",
            bg=CYAN,
            fg=BG,
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.reset_scene
        ).pack(fill="x", padx=18, pady=30)

        # RIGHT STAGE PANEL

        stage_panel = tk.Frame(main, bg=PANEL)
        stage_panel.pack(side="left", fill="both", expand=True)

        tk.Label(
            stage_panel,
            text="STAGE SHADOW PREVIEW",
            font=("Segoe UI", 16, "bold"),
            bg=PANEL,
            fg=CYAN
        ).pack(pady=15)

        self.canvas = tk.Canvas(
            stage_panel,
            bg="#102b55",
            highlightthickness=0
        )
        self.canvas.pack(
            fill="both", expand=True, padx=15, pady=15
        )

        self.canvas.bind("<Configure>", self.update_scene)
        self.canvas.bind("<Button-1>", self.start_drag)
        self.canvas.bind("<B1-Motion>", self.drag_prop)
        self.canvas.bind("<ButtonRelease-1>", self.stop_drag)

        tk.Label(
            stage_panel,
            text="Drag the circular prop to change its position",
            font=("Segoe UI", 10),
            bg=PANEL,
            fg=MUTED
        ).pack(pady=(0, 12))

    # ======================================
    # DRAW STAGE
    # ======================================

    def update_scene(self, event=None):
        if not hasattr(self, "canvas"):
            return

        canvas = self.canvas
        canvas.delete("all")

        w = canvas.winfo_width()
        h = canvas.winfo_height()

        if w < 100 or h < 100:
            return

        # Stage background

        canvas.create_rectangle(
            20, 20, w - 20, h - 25,
            fill="#173f72",
            outline=CYAN,
            width=2
        )

        # Grid

        for x in range(40, w - 20, 40):
            canvas.create_line(
                x, 25, x, h - 25,
                fill="#24548b"
            )

        for y in range(40, h - 25, 40):
            canvas.create_line(
                25, y, w - 25, y,
                fill="#24548b"
            )

        # Stage floor

        floor_y = int(h * 0.78)

        canvas.create_line(
            30, floor_y, w - 30, floor_y,
            fill=WHITE,
            width=3
        )

        canvas.create_text(
            w // 2, floor_y + 25,
            text="STAGE FLOOR",
            fill=WHITE,
            font=("Segoe UI", 11, "bold")
        )

        # Lamp position

        lamp_distance = self.lamp_slider.get()

        lamp_x = int(w * 0.15)
        lamp_y = int(h * 0.25)

        canvas.create_oval(
            lamp_x - 18, lamp_y - 18,
            lamp_x + 18, lamp_y + 18,
            fill=YELLOW,
            outline=WHITE,
            width=2
        )

        canvas.create_text(
            lamp_x, lamp_y - 35,
            text="LAMP",
            fill=YELLOW,
            font=("Segoe UI", 11, "bold")
        )

        # Prop position

        prop_x = int(w * self.object_x)
        prop_height = self.height_slider.get()

        prop_y = int(floor_y - prop_height * 1.5)

        # Shadow calculation

        distance_factor = max(0.3, lamp_distance / 50)

        shadow_width = max(
            25,
            int(35 * (100 / lamp_distance) *
                (prop_height / 65))
        )

        shadow_width = min(shadow_width, w * 0.55)

        shadow_x = prop_x + int((prop_x - lamp_x) * 0.15)

        canvas.create_oval(
            shadow_x - shadow_width,
            floor_y - 12,
            shadow_x + shadow_width,
            floor_y + 5,
            fill="#050b19",
            outline="#526b8a"
        )

        # Light rays

        canvas.create_line(
            lamp_x, lamp_y,
            prop_x, prop_y,
            fill=YELLOW,
            dash=(5, 4),
            width=2
        )

        canvas.create_line(
            lamp_x, lamp_y,
            shadow_x, floor_y,
            fill=YELLOW,
            dash=(5, 4),
            width=1
        )

        # Prop object

        canvas.create_rectangle(
            prop_x - 22,
            prop_y - 30,
            prop_x + 22,
            prop_y + 30,
            fill=ORANGE,
            outline=WHITE,
            width=2,
            tags="prop"
        )

        canvas.create_text(
            prop_x, prop_y - 48,
            text="STAGE PROP",
            fill=WHITE,
            font=("Segoe UI", 10, "bold")
        )

        # Dashboard updates

        self.distance_label.config(
            text=f"{lamp_distance}%"
        )

        self.object_label.config(
            text=f"{int(self.object_x * 100)}%"
        )

        self.shadow_label.config(
            text=f"{int(shadow_width * 2)} px"
        )

        self.info_label.config(
            text=(
                f"Lamp distance: {lamp_distance}%\n\n"
                f"Prop height: {prop_height}%\n\n"
                f"Shadow width: {shadow_width * 2} px\n\n"
                "Drag the orange prop to explore "
                "different shadow positions."
            )
        )

    # ======================================
    # DRAG PROP
    # ======================================

    def start_drag(self, event):
        x = self.canvas.winfo_width() * self.object_x
        y = (
            self.canvas.winfo_height() * 0.78
            - self.height_slider.get() * 1.5
        )

        if abs(event.x - x) < 35 and abs(event.y - y) < 45:
            self.dragging = True

    def drag_prop(self, event):
        if self.dragging:
            w = self.canvas.winfo_width()
            self.object_x = max(
                0.25, min(0.90, event.x / w)
            )
            self.update_scene()

    def stop_drag(self, event):
        self.dragging = False

    # ======================================
    # RESET
    # ======================================

    def reset_scene(self):
        self.object_x = 0.50
        self.lamp_slider.set(50)
        self.height_slider.set(65)
        self.update_scene()


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    root = tk.Tk()
    app = PropShadowViewer(root)
    root.mainloop()
