import tkinter as tk
from tkinter import messagebox
import webbrowser

# ---------- Eco Data (A-Z example) ----------
eco_data = {
    "aluminum can": ["Moderate", "Recyclable but energy-intensive to produce.", "Reuse or recycle properly."],
    "bamboo toothbrush": ["Eco-friendly", "Made from renewable bamboo.", "Keep replacing only bristles if possible."],
    "car": ["Harmful", "Emits CO₂ and contributes to air pollution.", "Use public transport or EVs."],
    "disposable spoon": ["Harmful", "Made from single-use plastic.", "Use steel or wooden spoons."],
    "eco bag": ["Eco-friendly", "Reusable and durable.", "Always carry to reduce plastic usage."],
    "futon": ["Moderate", "Can be eco-friendly if made from natural fibers.", "Choose sustainable materials."],
    "glass container": ["Eco-friendly", "Reusable and fully recyclable.", "Handle carefully to avoid breakage."],
    "honey jar": ["Moderate", "Reusable but glass production consumes energy.", "Reuse jars creatively."],
    "incandescent bulb": ["Harmful", "Consumes more electricity.", "Switch to LED or CFL bulbs."],
    "jute bag": ["Eco-friendly", "Biodegradable, reusable and strong.", "Reuse to reduce production waste."],
    "kitchen cloth": ["Eco-friendly", "Reusable and washable.", "Use instead of paper towels."],
    "led bulb": ["Eco-friendly", "Consumes less power and lasts longer.", "Use solar LEDs for extra energy saving."],
    "metal straw": ["Eco-friendly", "Reusable and durable.", "Clean regularly and reuse."],
    "newspaper": ["Moderate", "Recyclable but uses trees.", "Reuse or recycle."],
    "organic soap": ["Eco-friendly", "Natural ingredients, biodegradable.", "Avoid plastic packaging."],
    "paper cup": ["Moderate", "Biodegradable but single-use.", "Carry your own reusable mug."],
    "quinoa bag": ["Eco-friendly", "Reusable and sustainable.", "Store grains to reduce plastic use."],
    "reusable bottle": ["Eco-friendly", "Durable and reduces single-use plastics.", "Keep refilling and cleaning."],
    "solar panel": ["Eco-friendly", "Uses renewable solar energy.", "Install for long-term sustainability."],
    "tissue paper": ["Moderate", "Biodegradable but leads to tree cutting.", "Use reusable cotton napkins."],
    "uv lamp": ["Harmful", "Consumes electricity, can harm skin.", "Use energy-efficient sterilizers."],
    "vegetable peeler": ["Moderate", "Reusable but may be plastic.", "Choose stainless steel versions."],
    "washing machine": ["Moderate", "Consumes electricity and water.", "Use energy-efficient models and full loads."],
    "xylophone toy": ["Moderate", "Wooden but production may involve chemicals.", "Choose sustainably sourced wood."],
    "yogurt container": ["Harmful", "Plastic waste from single-use containers.", "Use glass or reusable alternatives."],
    "zinc supplement bottle": ["Moderate", "Plastic packaging waste.", "Choose recyclable packaging or bulk containers."],
    "plastic bottle": ["Harmful", "Single-use plastic, non-biodegradable.", "Use a reusable steel or glass bottle."],
    "steel bottle": ["Eco-friendly", "Durable, reusable and recyclable.", "Continue reusing for years!"],
    "cotton bag": ["Eco-friendly", "Reusable and biodegradable.", "Keep using instead of plastic bags."],
    "plastic straw": ["Harmful", "Non-recyclable plastic waste.", "Use metal or bamboo straws instead."],
    "wooden spoon": ["Moderate", "Reusable but may come from deforestation.", "Use steel spoons instead."],
    "plastic container": ["Harmful", "Non-biodegradable plastic waste.", "Use glass or steel containers instead."],
    "air conditioner": ["Harmful", "High electricity use and harmful gases.", "Use energy-saving inverter ACs or fans."],
    "bicycle": ["Eco-friendly", "Zero emissions, promotes fitness.", "Best for short distance travel!"],
    "bus": ["Moderate", "Emits CO₂ but carries many passengers.", "Use electric or CNG buses if available."],
    "wet wipes": ["Harmful", "Contains plastic fibers, non-biodegradable.", "Use washable cloth wipes."]
}

# ---------- Functions ----------
def check_product():
    product = entry_product.get().strip().lower()
    if not product:
        messagebox.showwarning("Input Required", "Please enter a product name to check.")
        return

    if product in eco_data:
        rating, reason, suggestion = eco_data[product]
        color_map = {"Eco-friendly": "#2E7D32", "Moderate": "#FBC02D", "Harmful": "#C62828"}
        emoji_map = {"Eco-friendly": "✅", "Moderate": "♻️", "Harmful": "⚠️"}
        color = color_map[rating]
        emoji = emoji_map[rating]

        # Update emoji indicator
        indicator_label.config(text=emoji, fg=color)

        # Update text output with color according to rating
        text_area.config(state="normal")
        text_area.delete("1.0", tk.END)
        text_area.insert(tk.END,
            f"{emoji} Product: {product.title()}\n\n"
            f"🌿 Impact Level: {rating}\n\n"
            f"📘 Reason: {reason}\n\n"
            f"💡 Better Alternative: {suggestion}"
        )
        text_area.tag_add("impact", "1.0", tk.END)
        text_area.tag_config("impact", foreground=color)
        text_area.config(state="disabled")

        # Update impact bar
        impact_canvas.delete("all")
        impact_canvas.create_rectangle(0, 0, 300, 30, fill=color, outline="white")
        impact_canvas.create_text(150, 15, text=rating, fill="white", font=("Segoe UI",14,"bold"))

    else:
        indicator_label.config(text="❓", fg="gray")
        text_area.config(state="normal")
        text_area.delete("1.0", tk.END)
        text_area.config(state="disabled")
        impact_canvas.delete("all")
        messagebox.showinfo("Not Found", f"'{product.title()}' not found in database.")

def update_indicator(event=None):
    typed = entry_product.get().strip().lower()
    for key in eco_data:
        if typed == key:
            rating = eco_data[key][0]
            emoji_map = {"Eco-friendly": "✅", "Moderate": "♻️", "Harmful": "⚠️"}
            color_map = {"Eco-friendly": "#2E7D32", "Moderate": "#FBC02D", "Harmful": "#C62828"}
            indicator_label.config(text=emoji_map[rating], fg=color_map[rating])
            return
    indicator_label.config(text="❓", fg="gray")

def copy_report():
    output = text_area.get("1.0", tk.END).strip()
    if output:
        root.clipboard_clear()
        root.clipboard_append(output)
        messagebox.showinfo("Copied!", "Eco report copied to clipboard!")
    else:
        messagebox.showwarning("Warning", "Nothing to copy! Please check a product first.")

def reset_all():
    entry_product.delete(0, tk.END)
    text_area.config(state="normal")
    text_area.delete("1.0", tk.END)
    text_area.config(state="disabled")
    impact_canvas.delete("all")
    update_indicator()
    suggestion_box.place_forget()

# ---------- GUI Setup ----------
root = tk.Tk()
root.title("EcoAdvisor 🌱")
root.state("zoomed")
root.configure(bg="black")

# Main Frame
main_frame = tk.Frame(root, bg="black")
main_frame.pack(expand=True, fill="both", padx=50, pady=30)

# Title
tk.Label(main_frame, text="EcoAdvisor", font=("Segoe UI",32,"bold"), bg="black", fg="#1B5E20").pack(pady=(10,5))
tk.Label(main_frame, text="🌱 Your Eco-Friendly Shopping Assistant", font=("Segoe UI",18), bg="black", fg="#388E3C").pack(pady=(0,20))

# Search Frame
search_bg = tk.Frame(main_frame, bg="#222222", bd=3, relief="ridge")
search_bg.pack(pady=10, ipady=5)

entry_product = tk.Entry(search_bg, width=30, font=("Segoe UI",18), justify="center", relief="flat", bd=0, bg="#333", fg="white", insertbackground="white")
entry_product.pack(side="left", ipady=10, padx=10)

indicator_label = tk.Label(search_bg, text="❓", font=("Segoe UI",18,"bold"), bg="#222222", fg="gray")
indicator_label.pack(side="left", padx=10)

check_btn = tk.Button(search_bg, text="🌿 Check", font=("Segoe UI",14,"bold"),
                      bg="#43A047", fg="white", relief="ridge", bd=5, padx=20, pady=8,
                      cursor="hand2", activebackground="#66BB6A", command=check_product)
check_btn.pack(side="left", padx=(10,0))

entry_product.bind("<KeyRelease>", update_indicator)

# Impact Bar
impact_canvas = tk.Canvas(main_frame, width=300, height=30, bg="#111", bd=0, highlightthickness=0)
impact_canvas.pack(pady=(10,5), anchor="n")

# Output Text Area
text_area = tk.Text(main_frame, wrap="word", font=("Segoe UI",16), bg="black", fg="white", width=90, height=12, relief="ridge", bd=5)
text_area.pack(pady=(0,20), anchor="n")
text_area.config(state="disabled")

# Buttons Panel
panel_frame = tk.Frame(main_frame, bg="black")
panel_frame.pack(side="bottom", pady=10)

def make_cylindrical_button(parent, text, bg, fg, cmd):
    return tk.Button(parent, text=text, bg=bg, fg=fg, command=cmd,
                     font=("Segoe UI",14,"bold"), relief="ridge", bd=8, padx=20, pady=10,
                     activebackground=bg, activeforeground="white", cursor="hand2")

make_cylindrical_button(panel_frame, "📋 Copy Report", "#4DD0E1", "white", copy_report).pack(side="left", padx=5)
make_cylindrical_button(panel_frame, "🔄 Reset", "#FFD54F", "white", reset_all).pack(side="left", padx=5)
make_cylindrical_button(panel_frame, "🌐 Learn More", "#7986CB", "white",
                        lambda: webbrowser.open("https://www.un.org/sustainabledevelopment/production-consumption/")).pack(side="left", padx=5)
make_cylindrical_button(panel_frame, "❌ Exit", "#E57373", "white",
                        lambda: root.destroy() if messagebox.askyesno("Exit","Are you sure?") else None).pack(side="left", padx=5)

# ---------- Auto-suggestions ----------
suggestions_list = list(eco_data.keys())
suggestion_box = tk.Listbox(main_frame, width=30, font=("Segoe UI",14), height=5,
                            bd=3, highlightthickness=2, highlightcolor="#66BB6A", bg="#333", fg="white")

def update_suggestions(event):
    typed = entry_product.get().strip().lower()
    suggestion_box.delete(0, tk.END)
    if typed:
        matches = [p for p in suggestions_list if typed in p]
        for match in matches[:5]:
            suggestion_box.insert(tk.END, match)
        x = entry_product.winfo_rootx() - root.winfo_rootx()
        y = entry_product.winfo_rooty() - root.winfo_rooty() + entry_product.winfo_height() + 5
        suggestion_box.place(x=x, y=y)
    else:
        suggestion_box.place_forget()

def fill_from_suggestion(event=None):
    try:
        selection = suggestion_box.get(suggestion_box.curselection())
        entry_product.delete(0, tk.END)
        entry_product.insert(0, selection)
        suggestion_box.place_forget()
        update_indicator()
    except tk.TclError:
        pass

def navigate_suggestions(event):
    if suggestion_box.winfo_ismapped():
        if event.keysym == "Down":
            if suggestion_box.curselection():
                index = suggestion_box.curselection()[0]
                if index < suggestion_box.size() - 1:
                    suggestion_box.selection_clear(0, tk.END)
                    suggestion_box.selection_set(index + 1)
                    suggestion_box.activate(index + 1)
            else:
                suggestion_box.selection_set(0)
                suggestion_box.activate(0)
        elif event.keysym == "Up":
            if suggestion_box.curselection():
                index = suggestion_box.curselection()[0]
                if index > 0:
                    suggestion_box.selection_clear(0, tk.END)
                    suggestion_box.selection_set(index - 1)
                    suggestion_box.activate(index - 1)
        elif event.keysym == "Return":
            fill_from_suggestion()
        elif event.keysym == "Escape":
            suggestion_box.place_forget()

entry_product.bind("<KeyRelease>", update_suggestions)
entry_product.bind("<KeyPress-Up>", navigate_suggestions)
entry_product.bind("<KeyPress-Down>", navigate_suggestions)
entry_product.bind("<Return>", navigate_suggestions)
entry_product.bind("<Escape>", navigate_suggestions)
suggestion_box.bind("<<ListboxSelect>>", fill_from_suggestion)

root.mainloop()
