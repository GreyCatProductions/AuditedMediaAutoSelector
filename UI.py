import os
import time
import tkinter as tk
from tkinter import messagebox
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def makeWindow(driver):
    root = tk.Tk()
    root.title("Selenium Controller")
    status_var = tk.StringVar(value="Ready")
    
    def tickAll():
        try:
            status_var.set("Ticking all")
            driver.find_element(By.ID, "chkHistory").click()
            time.sleep(1)
            driver.execute_script("""
            document
            .querySelectorAll('#pnlHistoricalReportDates input[type="checkbox"]')
            .forEach(cb => {
                if (!cb.checked) cb.click();
            });
            """)

            status_var.set(f"Done.")
        except Exception as e:
            status_var.set("Error")
            messagebox.showerror("Error", f"Selenium error:\n{e}")

    def onClose():
        root.destroy()

    btn = tk.Button(root, text="Tick All", command=tickAll)
    btn.pack(padx=20, pady=20)
    
    input_frame = tk.Frame(root)
    input_frame.pack(padx=20, pady=10)

    tk.Label(input_frame, text="Download Target:").pack(side="left")

    input_var = tk.StringVar()
    tk.Entry(input_frame, textvariable=input_var, width=30).pack(side="left", padx=5)

    status_var = tk.StringVar(value="Ready")
    status_label = tk.Label(root, textvariable=status_var)
    status_label.pack(padx=20, pady=5)

    root.protocol("WM_DELETE_WINDOW", onClose)
    root.mainloop()