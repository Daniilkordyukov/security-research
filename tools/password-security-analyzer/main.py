"""Application entry point."""
import tkinter as tk
from interface.dashboard import AnalyzerApp

def main():
    root = tk.Tk()
    AnalyzerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
