"""Tkinter desktop interface."""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from core.strength import analyze_password
from core.entropy import theoretical_entropy
from core.crack_time import estimate_time
from core.password_generator import generate_password, generate_passphrase
from core.hash_engine import digest_text, SUPPORTED
from reports.report_generator import build_report
from reports.export_json import export_json
from reports.export_txt import export_txt
from reports.export_csv import export_csv
from security.leak_checker import check_pwned_password
from security.privacy import privacy_notice

class AnalyzerApp:
    def __init__(self, root):
        self.root = root
        root.title("PASSWORD SECURITY ANALYZER ULTIMATE PRO")
        root.geometry("1050x760")
        root.minsize(850, 620)
        self.latest_report = None
        self._build()

    def _build(self):
        style = ttk.Style()
        try: style.theme_use("clam")
        except tk.TclError: pass
        style.configure("Title.TLabel", font=("Segoe UI", 17, "bold"))
        style.configure("Metric.TLabel", font=("Segoe UI", 13, "bold"))
        header = ttk.Frame(self.root, padding=14)
        header.pack(fill="x")
        ttk.Label(header, text="PASSWORD SECURITY ANALYZER ULTIMATE PRO", style="Title.TLabel").pack(anchor="w")
        ttk.Label(header, text="Local-first password quality and cryptography toolkit").pack(anchor="w")
        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", expand=True, padx=12, pady=8)
        self._build_analyzer()
        self._build_generator()
        self._build_entropy()
        self._build_hash()
        self._build_leak()
        self._build_reports()
        self._build_about()

    def _password_entry(self, parent):
        frame = ttk.Frame(parent)
        frame.pack(fill="x", pady=8)
        ttk.Label(frame, text="Password:").pack(side="left")
        entry = ttk.Entry(frame, show="•", width=60)
        entry.pack(side="left", padx=8, fill="x", expand=True)
        return entry

    def _build_analyzer(self):
        tab = ttk.Frame(self.tabs, padding=16); self.tabs.add(tab, text="Password Analyzer")
        self.password = self._password_entry(tab)
        ttk.Button(tab, text="Analyze locally", command=self._analyze).pack(anchor="w", pady=6)
        self.analysis_output = tk.Text(tab, height=24, wrap="word", state="disabled")
        self.analysis_output.pack(fill="both", expand=True, pady=8)

    def _analyze(self):
        password = self.password.get()
        try:
            report = build_report(password); self.latest_report = report
            a = report["analysis"]
            lines = [f"SECURITY SCORE: {a['score']}/100", f"LEVEL: {a['level']}",
                     f"Length: {a['length']}", f"Theoretical entropy: {a['theoretical_entropy_bits']} bits",
                     "", "FINDINGS:"]
            lines += [f"[{x['level']}] {x['message']}" for x in a["findings"]]
            lines += ["", "WARNINGS:"] + [f"- {x}" for x in a["warnings"]]
            lines += ["", "RECOMMENDATIONS:"] + [f"- {x}" for x in a["recommendations"]]
            lines += ["", a["disclaimer"], privacy_notice()]
            self._set_text(self.analysis_output, "\\n".join(lines))
        except Exception as exc:
            messagebox.showerror("Analysis error", str(exc))
        finally:
            self.password.delete(0, "end")

    def _build_generator(self):
        tab = ttk.Frame(self.tabs, padding=16); self.tabs.add(tab, text="Password Generator")
        controls = ttk.Frame(tab); controls.pack(fill="x")
        ttk.Label(controls, text="Length (16–128):").grid(row=0, column=0, sticky="w")
        self.gen_length = tk.IntVar(value=24)
        ttk.Spinbox(controls, from_=16, to=128, textvariable=self.gen_length, width=8).grid(row=0, column=1, padx=6)
        self.gen_lower = tk.BooleanVar(value=True); self.gen_upper = tk.BooleanVar(value=True)
        self.gen_digits = tk.BooleanVar(value=True); self.gen_symbols = tk.BooleanVar(value=True)
        self.gen_ambiguous = tk.BooleanVar(value=True)
        for col, (label, var) in enumerate((("Lowercase", self.gen_lower), ("Uppercase", self.gen_upper),
            ("Digits", self.gen_digits), ("Symbols", self.gen_symbols), ("Exclude ambiguous", self.gen_ambiguous))):
            ttk.Checkbutton(controls, text=label, variable=var).grid(row=1, column=col, padx=4, sticky="w")
        ttk.Button(tab, text="Generate passwords", command=self._generate).pack(anchor="w", pady=12)
        ttk.Button(tab, text="Generate passphrase", command=self._passphrase).pack(anchor="w")
        self.generator_output = tk.Text(tab, height=18, wrap="word")
        self.generator_output.pack(fill="both", expand=True, pady=10)

    def _generate(self):
        try:
            values = generate_password(self.gen_length.get(), self.gen_lower.get(), self.gen_upper.get(),
                self.gen_digits.get(), self.gen_symbols.get(), self.gen_ambiguous.get(), 5)
            self._set_text(self.generator_output, "\\n".join(values))
        except Exception as exc: messagebox.showerror("Generation error", str(exc))

    def _passphrase(self):
        try: self._set_text(self.generator_output, generate_passphrase())
        except Exception as exc: messagebox.showerror("Generation error", str(exc))

    def _build_entropy(self):
        tab = ttk.Frame(self.tabs, padding=16); self.tabs.add(tab, text="Entropy & Search Space")
        self.entropy_entry = self._password_entry(tab)
        ttk.Button(tab, text="Calculate", command=self._entropy).pack(anchor="w")
        self.entropy_output = tk.Text(tab, height=20, wrap="word")
        self.entropy_output.pack(fill="both", expand=True, pady=8)

    def _entropy(self):
        value = self.entropy_entry.get()
        try:
            result = estimate_time(value)
            lines = [f"Theoretical entropy: {theoretical_entropy(value):.2f} bits",
                     f"Search-space estimate: {result['search_space_bits']:.2f} bits", "",
                     "ILLUSTRATIVE SCENARIOS:"]
            for name, item in result["scenarios"].items():
                lines.append(f"{name}: {item['log10_seconds_full_search']} log10 seconds for full search")
            lines.append(result["warning"])
            self._set_text(self.entropy_output, "\\n".join(lines))
        except Exception as exc: messagebox.showerror("Calculation error", str(exc))
        finally: self.entropy_entry.delete(0, "end")

    def _build_hash(self):
        tab = ttk.Frame(self.tabs, padding=16); self.tabs.add(tab, text="Hash Laboratory")
        ttk.Label(tab, text="Text to hash:").pack(anchor="w")
        self.hash_input = tk.Text(tab, height=5); self.hash_input.pack(fill="x", pady=6)
        self.hash_algorithm = tk.StringVar(value="sha256")
        ttk.Combobox(tab, textvariable=self.hash_algorithm, values=list(SUPPORTED), state="readonly").pack(anchor="w")
        ttk.Button(tab, text="Calculate digest", command=self._hash).pack(anchor="w", pady=8)
        self.hash_output = tk.Text(tab, height=14, wrap="word"); self.hash_output.pack(fill="both", expand=True)

    def _hash(self):
        try:
            value = self.hash_input.get("1.0", "end-1c")
            self._set_text(self.hash_output, digest_text(value, self.hash_algorithm.get()))
        except Exception as exc: messagebox.showerror("Hash error", str(exc))

    def _build_leak(self):
        tab = ttk.Frame(self.tabs, padding=16); self.tabs.add(tab, text="Leak Checker")
        ttk.Label(tab, text="Optional online check using k-anonymity. The first five SHA-1 hex characters are sent.").pack(anchor="w")
        ttk.Label(tab, text="The full password and full digest are not sent.").pack(anchor="w")
        self.leak_entry = self._password_entry(tab)
        ttk.Button(tab, text="Check with Have I Been Pwned", command=self._leak).pack(anchor="w", pady=6)
        self.leak_output = tk.Text(tab, height=12, wrap="word"); self.leak_output.pack(fill="both", expand=True)

    def _leak(self):
        if not messagebox.askyesno("External request", "Send the first five SHA-1 digest characters to the breach-check service?"):
            return
        value = self.leak_entry.get()
        try:
            result = check_pwned_password(value)
            self._set_text(self.leak_output, str(result))
        except Exception as exc: messagebox.showerror("Leak check error", str(exc))
        finally: self.leak_entry.delete(0, "end")

    def _build_reports(self):
        tab = ttk.Frame(self.tabs, padding=16); self.tabs.add(tab, text="Reports")
        ttk.Label(tab, text="Export the latest analysis. Source passwords are never included.").pack(anchor="w", pady=8)
        for label, kind in (("Export JSON", "json"), ("Export TXT", "txt"), ("Export CSV", "csv")):
            ttk.Button(tab, text=label, command=lambda k=kind: self._export(k)).pack(anchor="w", pady=5)

    def _export(self, kind):
        if not self.latest_report:
            messagebox.showinfo("No report", "Run a password analysis first."); return
        path = filedialog.asksaveasfilename(defaultextension="."+kind, filetypes=[(kind.upper(), "*."+kind)])
        if not path: return
        try:
            {"json": export_json, "txt": export_txt, "csv": export_csv}[kind](self.latest_report, path)
            messagebox.showinfo("Export complete", "Report saved without the source password.")
        except Exception as exc: messagebox.showerror("Export error", str(exc))

    def _build_about(self):
        tab = ttk.Frame(self.tabs, padding=16); self.tabs.add(tab, text="About & Privacy")
        text = ("PASSWORD SECURITY ANALYZER ULTIMATE PRO\\n\\n"
                "Version 1.0.0\\n"
                "Local-first password analysis, secure generation, digest education, and reports.\\n\\n"
                + privacy_notice() + "\\n\\n"
                "No password is stored in application history. Online leak checking is optional and requires confirmation. "
                "The local weak-password list is limited and is not a complete breach corpus.")
        ttk.Label(tab, text=text, wraplength=850, justify="left").pack(anchor="w")

    @staticmethod
    def _set_text(widget, value):
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", value)
        widget.configure(state="disabled" if widget is not None and widget.winfo_name() == "!text" else "normal")
