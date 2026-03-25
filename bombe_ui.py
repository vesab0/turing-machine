import tkinter as tk
from tkinter import ttk
import bombe


class BombeUI(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Bombe Machine")
        self.geometry("720x520")
        self.configure(bg="#1a1008")
        self.resizable(False, False)

        # Fonts (same vibe as your Enigma UI)
        self.font_title = ("Georgia", 20, "bold")
        self.font_label = ("Georgia", 9, "italic")
        self.font_text  = ("Courier New", 11)
        self.font_btn   = ("Courier New", 10, "bold")

        self._build_ui()

    def _build_ui(self):
        # ===== TITLE =====
        tk.Label(self, text="  BOMBE  ",
                 font=self.font_title,
                 fg="#d4a017", bg="#1a1008").pack(pady=(12, 2))

        tk.Frame(self, height=2, bg="#6b4f1a").pack(fill="x", padx=12, pady=6)

        # ===== INPUT PANEL =====
        panel = self._panel("INPUT")
        panel.pack(fill="x", padx=12, pady=6)

        tk.Label(panel, text="Ciphertext",
                 font=self.font_label,
                 fg="#c8a84b", bg="#2a1e0a").pack(anchor="w")

        self.cipher_entry = tk.Entry(panel,
                                     font=self.font_text,
                                     bg="#0f0c05", fg="#f5c518",
                                     insertbackground="#f5c518",
                                     relief="flat")
        self.cipher_entry.pack(fill="x", pady=4)

        tk.Label(panel, text="Crib",
                 font=self.font_label,
                 fg="#c8a84b", bg="#2a1e0a").pack(anchor="w")

        self.crib_entry = tk.Entry(panel,
                                   font=self.font_text,
                                   bg="#0f0c05", fg="#f5c518",
                                   insertbackground="#f5c518",
                                   relief="flat")
        self.crib_entry.pack(fill="x", pady=4)

        tk.Button(panel, text="RUN BOMBE",
                  command=self.run_bombe,
                  font=self.font_btn,
                  bg="#3d2a0a", fg="#f5c518",
                  activebackground="#5a3d10",
                  activeforeground="#1a1008",
                  relief="flat", bd=0,
                  cursor="hand2",
                  padx=10, pady=4).pack(pady=6)

        # ===== OUTPUT PANEL =====
        out_panel = self._panel("OUTPUT")
        out_panel.pack(fill="both", expand=True, padx=12, pady=6)

        self.output = tk.Text(out_panel,
                              font=self.font_text,
                              bg="#0f0c05", fg="#f5c518",
                              insertbackground="#f5c518",
                              relief="flat", bd=2,
                              wrap="word")
        self.output.pack(fill="both", expand=True)

    def _panel(self, title):
        outer = tk.Frame(self, bg="#6b4f1a")
        outer.pack(fill="x")

        inner = tk.Frame(outer, bg="#2a1e0a", padx=10, pady=8)
        inner.pack(fill="both", expand=True, padx=1, pady=1)

        tk.Label(inner, text=title,
                 font=("Georgia", 8, "bold italic"),
                 fg="#9a7a3a", bg="#2a1e0a").pack(anchor="w", pady=(0, 4))

        return inner

    def run_bombe(self):
        ciphertext = self.cipher_entry.get().strip().upper()
        crib = self.crib_entry.get().strip().upper()

        self.output.delete("1.0", "end")
        self.output.insert("end", "Running...\n")
        self.update()

        result = bombe.bombe(ciphertext, crib)
        stops, offsets = result if isinstance(result, tuple) else (result, [])

        self.output.delete("1.0", "end")

        if not offsets:
            self.output.insert("end", "crib impossible\n")
            return

        if not stops:
            self.output.insert("end", "no stops found\n")
            return

        for i, s in enumerate(stops, 1):
            r = s["rotors"]
            self.output.insert("end", f"\nstop #{i}\n")
            self.output.insert("end", f"  rotors    {r[0]}-{r[1]}-{r[2]}\n")
            self.output.insert("end", f"  reflector {s['reflector']}\n")
            self.output.insert("end", f"  start     {''.join(s['start'])}\n")
            self.output.insert("end", f"  plaintext {s['plaintext']}\n")


if __name__ == "__main__":
    app = BombeUI()
    app.mainloop()