import tkinter as tk
from tkinter import scrolledtext, messagebox
import threading

from scanner import scan_target
from ai_analyzer import analyze_results

# ---------- Theme Colors ----------
BG_DARK      = "#0d1117"
BG_PANEL     = "#161b22"
ACCENT_GREEN = "#39d353"
ACCENT_BLUE  = "#58a6ff"
TEXT_LIGHT   = "#c9d1d9"
TEXT_MUTED   = "#8b949e"
TERMINAL_BG  = "#010409"
TERMINAL_FG  = "#39d353"
BORDER       = "#30363d"

# ---------- Core logic ----------

def set_status(text, color=ACCENT_GREEN):
    status_label.config(text=text, fg=color)


def run_scan():
    target = entry_target.get().strip()
    if not target or target == placeholder_text:
        messagebox.showwarning("Input needed", "Please enter an IP address or domain.")
        return

    scan_button.config(state="disabled", text="SCANNING...")
    set_status("● Scanning target...", "#f0883e")
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, f">> Initiating scan on {target}\n>> This may take 10-40 seconds...\n")
    output_box.config(state="disabled")

    thread = threading.Thread(target=perform_scan, args=(target,))
    thread.start()


def perform_scan(target):
    scan_data = scan_target(target)

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)

    if "error" in scan_data:
        output_box.insert(tk.END, f">> ERROR: {scan_data['error']}\n")
        output_box.config(state="disabled")
        scan_button.config(state="normal", text="SCAN")
        set_status("● Scan failed", "#f85149")
        return

    output_box.insert(tk.END, "===== RAW SCAN DATA =====\n")
    output_box.insert(tk.END, f"{scan_data}\n\n")
    output_box.insert(tk.END, "===== AI ANALYSIS =====\n>> Contacting AI model...\n")
    output_box.config(state="disabled")

    set_status("● Analyzing with AI...", ACCENT_BLUE)
    explanation = analyze_results(scan_data, target)

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, "===== RAW SCAN DATA =====\n")
    output_box.insert(tk.END, f"{scan_data}\n\n")
    output_box.insert(tk.END, "===== AI ANALYSIS =====\n")
    output_box.insert(tk.END, explanation)
    output_box.config(state="disabled")

    scan_button.config(state="normal", text="SCAN")
    set_status("● Scan complete", ACCENT_GREEN)


def ask_followup():
    question = entry_question.get().strip()
    if not question or question == followup_placeholder:
        return

    output_box.config(state="normal")
    current_results = output_box.get("1.0", tk.END)

    followup_prompt = f"""Based on this previous scan and explanation:

{current_results}

Now answer this follow-up question from the user:
{question}
"""
    from groq import Groq
    import os
    client = Groq(api_key=os.environ["GROQ_API_KEY"])

    set_status("● Thinking...", ACCENT_BLUE)
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": followup_prompt}],
        max_tokens=500
    )

    answer = response.choices[0].message.content
    output_box.insert(tk.END, f"\n\n>> Q: {question}\n{answer}")
    output_box.see(tk.END)
    output_box.config(state="disabled")
    entry_question.delete(0, tk.END)
    set_status("● Scan complete", ACCENT_GREEN)


# ---------- Placeholder helpers ----------

placeholder_text = "Enter IP or domain (e.g. scanme.nmap.org)"
followup_placeholder = "Ask a follow-up question about the results..."

def add_placeholder(entry, text):
    entry.insert(0, text)
    entry.config(fg=TEXT_MUTED)
    def on_focus_in(e):
        if entry.get() == text:
            entry.delete(0, tk.END)
            entry.config(fg=TEXT_LIGHT)
    def on_focus_out(e):
        if not entry.get():
            entry.insert(0, text)
            entry.config(fg=TEXT_MUTED)
    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)


# ---------- GUI Layout ----------

root = tk.Tk()
root.title("AI-Powered Network Reconnaissance Tool")
root.geometry("900x750")
root.minsize(750, 600)
root.configure(bg=BG_DARK)
root.state("zoomed")  # opens maximized on Windows

# ---- Footer (pack FIRST with side=bottom so it never gets pushed off-screen) ----
footer = tk.Frame(root, bg=BG_PANEL, height=36)
footer.pack(fill="x", side="bottom")
tk.Label(footer, text="Developed by Muhammad Hissan Khan  |  B.Sc. Cybersecurity, PAF-IAST",
         font=("Arial", 9, "bold"), fg=TEXT_LIGHT, bg=BG_PANEL).pack(pady=8)

# ---- Header bar ----
header = tk.Frame(root, bg=BG_PANEL, height=80)
header.pack(fill="x", side="top")

shield_label = tk.Label(header, text="🛡", font=("Segoe UI Emoji", 28), bg=BG_PANEL, fg=ACCENT_GREEN)
shield_label.pack(side="left", padx=(20, 10), pady=10)

title_box = tk.Frame(header, bg=BG_PANEL)
title_box.pack(side="left", pady=10)

tk.Label(title_box, text="NETRECON AI", font=("Consolas", 18, "bold"),
         fg=TEXT_LIGHT, bg=BG_PANEL).pack(anchor="w")
tk.Label(title_box, text="AI-Powered Network Reconnaissance Tool", font=("Arial", 9),
         fg=TEXT_MUTED, bg=BG_PANEL).pack(anchor="w")

status_label = tk.Label(header, text="● Ready", font=("Consolas", 10, "bold"),
                         fg=ACCENT_GREEN, bg=BG_PANEL)
status_label.pack(side="right", padx=20)

tk.Frame(root, bg=ACCENT_GREEN, height=2).pack(fill="x", side="top")

# ---- Input panel ----
input_panel = tk.Frame(root, bg=BG_PANEL, highlightbackground=BORDER, highlightthickness=1)
input_panel.pack(fill="x", padx=15, pady=15, side="top")

tk.Label(input_panel, text="TARGET", font=("Consolas", 9, "bold"),
         fg=TEXT_MUTED, bg=BG_PANEL).grid(row=0, column=0, sticky="w", padx=15, pady=(10, 0))

entry_target = tk.Entry(input_panel, width=55, font=("Consolas", 12),
                         bg=TERMINAL_BG, fg=TEXT_LIGHT, insertbackground=ACCENT_GREEN,
                         relief="flat", highlightbackground=BORDER, highlightthickness=1)
entry_target.grid(row=1, column=0, padx=15, pady=(2, 15), sticky="w")
add_placeholder(entry_target, placeholder_text)

scan_button = tk.Button(
    input_panel, text="SCAN", font=("Consolas", 11, "bold"),
    bg=ACCENT_GREEN, fg="#0d1117", activebackground="#2ea043",
    command=run_scan, padx=25, pady=6, relief="flat", cursor="hand2"
)
scan_button.grid(row=1, column=1, padx=(0, 15), pady=(2, 15))

# ---- Follow-up bar (pack before output so output is the one that expands/fills remaining space) ----
followup_panel = tk.Frame(root, bg=BG_PANEL, highlightbackground=BORDER, highlightthickness=1)
followup_panel.pack(fill="x", padx=15, pady=(0, 10), side="bottom")

entry_question = tk.Entry(followup_panel, width=60, font=("Consolas", 11),
                           bg=TERMINAL_BG, fg=TEXT_LIGHT, insertbackground=ACCENT_BLUE,
                           relief="flat", highlightbackground=BORDER, highlightthickness=1)
entry_question.grid(row=0, column=0, padx=15, pady=12)
add_placeholder(entry_question, followup_placeholder)

ask_button = tk.Button(
    followup_panel, text="ASK AI", font=("Consolas", 10, "bold"),
    bg=ACCENT_BLUE, fg="#0d1117", activebackground="#4493f8",
    command=ask_followup, padx=20, pady=4, relief="flat", cursor="hand2"
)
ask_button.grid(row=0, column=1, padx=(0, 15))

# ---- Terminal output (packed last, expand=True fills all remaining space) ----
output_label = tk.Label(root, text="OUTPUT", font=("Consolas", 9, "bold"),
                         fg=TEXT_MUTED, bg=BG_DARK)
output_label.pack(anchor="w", padx=18, side="top")

output_frame = tk.Frame(root, bg=TERMINAL_BG, highlightbackground=BORDER, highlightthickness=1)
output_frame.pack(padx=15, pady=(2, 10), fill="both", expand=True, side="top")

output_box = scrolledtext.ScrolledText(
    output_frame, font=("Consolas", 10), bg=TERMINAL_BG, fg=TERMINAL_FG,
    insertbackground=ACCENT_GREEN, relief="flat", padx=10, pady=10, state="disabled"
)
output_box.pack(fill="both", expand=True)

root.mainloop()