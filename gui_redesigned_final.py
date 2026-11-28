import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# =====================================
# COLORS AND APPLICATION SETTINGS
# =====================================

BG = "#111827"
PANEL = "#1f2937"
PANEL_LIGHT = "#273449"
TEXT = "#f9fafb"
MUTED = "#9ca3af"
BLUE = "#2563eb"
CYAN = "#38bdf8"
GREEN = "#10b981"
ORANGE = "#f59e0b"
RED = "#ef4444"
PURPLE = "#8b5cf6"

# Generate 50 random temperature measurements
temperatures = np.round(np.random.uniform(-10, 50, 50), 2)

average_temperature = np.mean(temperatures)
minimum_temperature = np.min(temperatures)
maximum_temperature = np.max(temperatures)

graph_canvas = [None]


# =====================================
# MAIN WINDOW
# =====================================

root = tk.Tk()
root.title("Temperature Monitoring System")
root.geometry("1180x820")
root.minsize(1000, 720)
root.configure(bg=BG)


# =====================================
# HELPER FUNCTIONS
# =====================================

def make_button(parent, text, color, command, width=None):
    """Create a consistently styled application button."""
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
        bd=0,
        padx=12,
        pady=11,
        cursor="hand2",
        width=width
    )
    return button


def update_statistics():
    average_value_label.config(text=f"{average_temperature:.2f} °C")
    minimum_value_label.config(text=f"{minimum_temperature:.2f} °C")
    maximum_value_label.config(text=f"{maximum_temperature:.2f} °C")
    measurement_count_label.config(text=f"{len(temperatures)} measurements")


# =====================================
# TEMPERATURE CONVERSION
# =====================================

def calculate_temperature():
    try:
        celsius = float(temperature_input.get())

        if celsius < -273.15:
            messagebox.showerror(
                "Invalid Temperature",
                "Temperature cannot be below -273.15 °C!"
            )
            return False

        fahrenheit = celsius * 9 / 5 + 32
        kelvin = celsius + 273.15

        result_label.config(
            text=(
                f"{celsius:.2f} °C\n"
                f"{fahrenheit:.2f} °F\n"
                f"{kelvin:.2f} K"
            )
        )
        return True

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter a valid number."
        )
        return False


# =====================================
# STATISTICS
# =====================================

def show_statistics():
    update_statistics()


# =====================================
# GRAPH
# =====================================

def show_graph():
    if graph_canvas[0] is not None:
        graph_canvas[0].get_tk_widget().destroy()

    # Remove the initial placeholder message, if it is still present.
    for widget in graph_frame.winfo_children():
        if isinstance(widget, tk.Label):
            widget.destroy()

    measurement_numbers = range(1, len(temperatures) + 1)
    temperatures_f = temperatures * 9 / 5 + 32

    figure = Figure(figsize=(7.4, 4.0), dpi=100, facecolor=PANEL)
    graph = figure.add_subplot(111)
    graph.set_facecolor(PANEL)

    graph.plot(
        measurement_numbers,
        temperatures,
        color=CYAN,
        marker="o",
        markersize=3.5,
        linewidth=1.8,
        label="Celsius (°C)"
    )

    graph.set_xlabel("Measurement number", color=TEXT, fontsize=9)
    graph.set_ylabel("Temperature (°C)", color=CYAN, fontsize=9)
    graph.set_title("Temperature Measurements", color=TEXT, fontsize=12, pad=12)
    graph.tick_params(axis="x", colors=MUTED, labelsize=8)
    graph.tick_params(axis="y", colors=CYAN, labelsize=8)
    graph.spines["bottom"].set_color("#475569")
    graph.spines["left"].set_color("#475569")
    graph.spines["top"].set_visible(False)
    graph.grid(True, color="#475569", alpha=0.35, linestyle="--")

    graph_f = graph.twinx()
    graph_f.plot(
        measurement_numbers,
        temperatures_f,
        color=ORANGE,
        marker="x",
        markersize=3.5,
        linewidth=1.5,
        label="Fahrenheit (°F)"
    )
    graph_f.set_ylabel("Temperature (°F)", color=ORANGE, fontsize=9)
    graph_f.tick_params(axis="y", colors=ORANGE, labelsize=8)
    graph_f.spines["right"].set_color("#475569")
    graph_f.spines["top"].set_visible(False)

    lines1, labels1 = graph.get_legend_handles_labels()
    lines2, labels2 = graph_f.get_legend_handles_labels()
    legend = graph.legend(
        lines1 + lines2,
        labels1 + labels2,
        loc="upper left",
        facecolor=PANEL_LIGHT,
        edgecolor="#475569",
        fontsize=8
    )
    for legend_text in legend.get_texts():
        legend_text.set_color(TEXT)

    figure.tight_layout()

    graph_canvas[0] = FigureCanvasTkAgg(figure, master=graph_frame)
    graph_canvas[0].draw()
    graph_canvas[0].get_tk_widget().pack(fill="both", expand=True)


# =====================================
# REFRESH MEASUREMENTS
# =====================================

def refresh_measurements():
    global temperatures, average_temperature
    global minimum_temperature, maximum_temperature

    temperatures = np.round(np.random.uniform(-10, 50, 50), 2)
    average_temperature = np.mean(temperatures)
    minimum_temperature = np.min(temperatures)
    maximum_temperature = np.max(temperatures)

    show_statistics()
    show_graph()

    messagebox.showinfo(
        "Measurements Refreshed",
        "50 new temperature measurements have been generated."
    )


# =====================================
# EXPORT TO CSV
# =====================================

def export_to_csv():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv")],
        title="Save Temperature Measurements",
        initialfile="temperature_measurements.csv"
    )

    if not file_path:
        return

    try:
        with open(file_path, mode="w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Measurement Number",
                "Celsius (°C)",
                "Fahrenheit (°F)",
                "Kelvin (K)"
            ])

            for number, celsius in enumerate(temperatures, start=1):
                fahrenheit = celsius * 9 / 5 + 32
                kelvin = celsius + 273.15
                writer.writerow([
                    number,
                    f"{celsius:.2f}",
                    f"{fahrenheit:.2f}",
                    f"{kelvin:.2f}"
                ])

        messagebox.showinfo(
            "Export Successful",
            "Temperature measurements were exported successfully."
        )
    except OSError as error:
        messagebox.showerror("Export Error", f"Could not save the file:\n{error}")


# =====================================
# RESET INPUT
# =====================================

def reset_input():
    temperature_input.delete(0, tk.END)
    result_label.config(text="Enter a temperature and press Calculate.")
    temperature_input.focus_set()


# =====================================
# VIEW ALL MEASUREMENTS
# =====================================

def show_measurements():
    table_window = tk.Toplevel(root)
    table_window.title("All Temperature Measurements")
    table_window.geometry("720x560")
    table_window.configure(bg=BG)

    heading = tk.Label(
        table_window,
        text="ALL TEMPERATURE MEASUREMENTS",
        font=("Segoe UI", 16, "bold"),
        bg=BG,
        fg=TEXT
    )
    heading.pack(pady=(18, 5))

    subheading = tk.Label(
        table_window,
        text="50 generated temperature readings and their conversions",
        font=("Segoe UI", 9),
        bg=BG,
        fg=MUTED
    )
    subheading.pack(pady=(0, 15))

    table_container = tk.Frame(table_window, bg=PANEL)
    table_container.pack(fill="both", expand=True, padx=20, pady=(0, 20))

    columns = ("number", "celsius", "fahrenheit", "kelvin")
    table = ttk.Treeview(
        table_container,
        columns=columns,
        show="headings",
        height=18
    )

    table.heading("number", text="No.")
    table.heading("celsius", text="Celsius (°C)")
    table.heading("fahrenheit", text="Fahrenheit (°F)")
    table.heading("kelvin", text="Kelvin (K)")

    table.column("number", width=70, anchor="center")
    table.column("celsius", width=145, anchor="center")
    table.column("fahrenheit", width=145, anchor="center")
    table.column("kelvin", width=145, anchor="center")

    scrollbar = ttk.Scrollbar(
        table_container,
        orient="vertical",
        command=table.yview
    )
    table.configure(yscrollcommand=scrollbar.set)

    table.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)
    scrollbar.pack(side="right", fill="y", padx=10, pady=10)

    for number, celsius in enumerate(temperatures, start=1):
        fahrenheit = celsius * 9 / 5 + 32
        kelvin = celsius + 273.15
        table.insert(
            "",
            "end",
            values=(
                number,
                f"{celsius:.2f}",
                f"{fahrenheit:.2f}",
                f"{kelvin:.2f}"
            )
        )


# =====================================
# RUN ALL CALCULATIONS
# =====================================

def run_all_calculations():
    if calculate_temperature():
        show_statistics()
        show_graph()


# =====================================
# TTK STYLING
# =====================================

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Treeview",
    background=PANEL,
    foreground=TEXT,
    fieldbackground=PANEL,
    rowheight=27,
    font=("Segoe UI", 10)
)
style.configure(
    "Treeview.Heading",
    background=PANEL_LIGHT,
    foreground=TEXT,
    font=("Segoe UI", 10, "bold"),
    relief="flat"
)
style.map(
    "Treeview",
    background=[("selected", BLUE)],
    foreground=[("selected", "white")]
)


# =====================================
# HEADER
# =====================================

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=28, pady=(22, 16))

header_left = tk.Frame(header, bg=BG)
header_left.pack(side="left")

tk.Label(
    header_left,
    text="TEMPERATURE MONITORING SYSTEM",
    font=("Segoe UI", 21, "bold"),
    bg=BG,
    fg=TEXT
).pack(anchor="w")

tk.Label(
    header_left,
    text="Temperature conversion and measurement analysis",
    font=("Segoe UI", 10),
    bg=BG,
    fg=MUTED
).pack(anchor="w", pady=(4, 0))

tk.Label(
    header_left,
    text="Vypracoval: Matej Poráč",
    font=("Segoe UI", 9, "italic"),
    bg=BG,
    fg=CYAN
).pack(anchor="w", pady=(4, 0))

status = tk.Label(
    header,
    text="● SYSTEM READY",
    font=("Segoe UI", 9, "bold"),
    bg=BG,
    fg=GREEN
)
status.pack(side="right", anchor="ne", pady=8)


# =====================================
# MAIN CONTENT AREA
# =====================================

content = tk.Frame(root, bg=BG)
content.pack(fill="both", expand=True, padx=28, pady=(0, 22))
content.grid_columnconfigure(0, weight=0, minsize=315)
content.grid_columnconfigure(1, weight=1)
content.grid_rowconfigure(0, weight=1)


# =====================================
# LEFT PANEL - INPUT AND CONTROLS
# =====================================

left_panel = tk.Frame(content, bg=PANEL, padx=20, pady=20)
left_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 16))

tk.Label(
    left_panel,
    text="TEMPERATURE INPUT",
    font=("Segoe UI", 12, "bold"),
    bg=PANEL,
    fg=TEXT
).pack(anchor="w")

tk.Label(
    left_panel,
    text="Enter a value in degrees Celsius",
    font=("Segoe UI", 9),
    bg=PANEL,
    fg=MUTED
).pack(anchor="w", pady=(5, 14))

temperature_input = ttk.Entry(left_panel, font=("Segoe UI", 12))
temperature_input.pack(fill="x", ipady=7)

make_button(
    left_panel, "CALCULATE", BLUE, run_all_calculations
).pack(fill="x", pady=(12, 8))

tk.Label(
    left_panel,
    text="CONVERSION RESULTS",
    font=("Segoe UI", 10, "bold"),
    bg=PANEL,
    fg=TEXT
).pack(anchor="w", pady=(18, 8))

result_box = tk.Frame(left_panel, bg=PANEL_LIGHT, padx=13, pady=12)
result_box.pack(fill="x")

result_label = tk.Label(
    result_box,
    text="Enter a temperature and press Calculate.",
    font=("Segoe UI", 10),
    bg=PANEL_LIGHT,
    fg=CYAN,
    justify="left",
    anchor="w"
)
result_label.pack(fill="x")

make_button(
    left_panel, "RESET INPUT", "#64748b", reset_input
).pack(fill="x", pady=(9, 18))

tk.Frame(left_panel, bg="#374151", height=1).pack(fill="x", pady=(0, 16))

tk.Label(
    left_panel,
    text="MEASUREMENT CONTROLS",
    font=("Segoe UI", 10, "bold"),
    bg=PANEL,
    fg=TEXT
).pack(anchor="w", pady=(0, 10))

controls_grid = tk.Frame(left_panel, bg=PANEL)
controls_grid.pack(fill="x")
controls_grid.grid_columnconfigure(0, weight=1)
controls_grid.grid_columnconfigure(1, weight=1)

make_button(
    controls_grid, "VIEW ALL", "#0f766e", show_measurements
).grid(row=0, column=0, sticky="ew", padx=(0, 5), pady=4)

make_button(
    controls_grid, "REFRESH", "#b45309", refresh_measurements
).grid(row=0, column=1, sticky="ew", padx=(5, 0), pady=4)

make_button(
    controls_grid, "EXPORT CSV", "#15803d", export_to_csv
).grid(row=1, column=0, sticky="ew", padx=(0, 5), pady=4)

make_button(
    controls_grid, "SHOW GRAPH", PURPLE, show_graph
).grid(row=1, column=1, sticky="ew", padx=(5, 0), pady=4)

tk.Label(
    left_panel,
    text="Press ENTER in the input field to calculate.",
    font=("Segoe UI", 8),
    bg=PANEL,
    fg=MUTED,
    wraplength=260,
    justify="left"
).pack(anchor="w", pady=(16, 0))

temperature_input.bind("<Return>", lambda event: run_all_calculations())


# =====================================
# RIGHT PANEL - STATISTICS AND GRAPH
# =====================================

right_panel = tk.Frame(content, bg=BG)
right_panel.grid(row=0, column=1, sticky="nsew")
right_panel.grid_columnconfigure(0, weight=1)
right_panel.grid_rowconfigure(2, weight=1)

stats_heading = tk.Frame(right_panel, bg=BG)
stats_heading.grid(row=0, column=0, sticky="ew", pady=(0, 10))

tk.Label(
    stats_heading,
    text="MEASUREMENT OVERVIEW",
    font=("Segoe UI", 12, "bold"),
    bg=BG,
    fg=TEXT
).pack(side="left")

measurement_count_label = tk.Label(
    stats_heading,
    text="50 measurements",
    font=("Segoe UI", 9),
    bg=BG,
    fg=MUTED
)
measurement_count_label.pack(side="right")


# Statistics cards
stats_cards = tk.Frame(right_panel, bg=BG)
stats_cards.grid(row=1, column=0, sticky="ew", pady=(0, 0))
for column in range(3):
    stats_cards.grid_columnconfigure(column, weight=1)

def create_stat_card(parent, column, heading, accent):
    card = tk.Frame(parent, bg=PANEL, padx=14, pady=14)
    card.grid(row=0, column=column, sticky="ew", padx=(0 if column == 0 else 6, 6 if column < 2 else 0))
    tk.Label(
        card,
        text=heading,
        font=("Segoe UI", 9, "bold"),
        bg=PANEL,
        fg=MUTED
    ).pack(anchor="w")
    value = tk.Label(
        card,
        text="-- °C",
        font=("Segoe UI", 17, "bold"),
        bg=PANEL,
        fg=accent
    )
    value.pack(anchor="w", pady=(7, 0))
    return value

average_value_label = create_stat_card(stats_cards, 0, "AVERAGE", CYAN)
minimum_value_label = create_stat_card(stats_cards, 1, "MINIMUM", GREEN)
maximum_value_label = create_stat_card(stats_cards, 2, "MAXIMUM", ORANGE)

# Graph panel
graph_panel = tk.Frame(right_panel, bg=PANEL, padx=12, pady=12)
graph_panel.grid(row=2, column=0, sticky="nsew", pady=(14, 0))
graph_panel.grid_rowconfigure(0, weight=1)
graph_panel.grid_columnconfigure(0, weight=1)

graph_frame = tk.Frame(graph_panel, bg=PANEL)
graph_frame.grid(row=0, column=0, sticky="nsew")

# Keep the dashboard empty until the user runs a calculation.
# The 50 measurements are generated in the background at startup,
# but statistics and the graph appear only after Calculate is pressed
# (or after the user presses Refresh / Show Graph).
measurement_count_label.config(text="Waiting for calculation")
average_value_label.config(text="-- °C")
minimum_value_label.config(text="-- °C")
maximum_value_label.config(text="-- °C")

tk.Label(
    graph_frame,
    text="Your temperature graph will appear here",
    font=("Segoe UI", 12),
    bg=PANEL,
    fg=MUTED
).pack(expand=True, pady=100)

# Focus input on startup
temperature_input.focus_set()

# =====================================
# WINDOW LOOP
# =====================================

root.mainloop()
