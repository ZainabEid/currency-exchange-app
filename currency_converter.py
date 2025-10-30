import tkinter as tk
from tkinter import ttk, messagebox
import requests
from datetime import datetime
import json

class CurrencyConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Currency Exchange")
        self.root.geometry("600x750")
        self.root.resizable(True, True)
        
        # Color scheme
        self.bg_color = "#1a1a2e"
        self.secondary_bg = "#16213e"
        self.accent_color = "#0f3460"
        self.highlight_color = "#00d4ff"
        self.text_color = "#ffffff"
        self.secondary_text = "#a0a0a0"
        
        self.root.configure(bg=self.bg_color)
        
        # Exchange rates cache
        self.exchange_rates = {}
        self.base_currency = "USD"
        self.last_update = None
        
        # Popular currencies
        self.currencies = [
            "USD", "EUR", "GBP", "JPY", "AUD", "CAD", "CHF", "CNY",
            "INR", "MXN", "BRL", "ZAR", "NZD", "SGD", "HKD", "SEK",
            "NOK", "KRW", "TRY", "RUB", "PLN", "THB", "IDR", "MYR"
        ]
        
        self.setup_ui()
        self.fetch_exchange_rates()
    
    def setup_ui(self):
        # Title
        title_frame = tk.Frame(self.root, bg=self.bg_color)
        title_frame.pack(pady=20)
        
        title_label = tk.Label(
            title_frame,
            text="💱 Currency Exchange",
            font=("Segoe UI", 28, "bold"),
            bg=self.bg_color,
            fg=self.highlight_color
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="Real-time currency conversion",
            font=("Segoe UI", 12),
            bg=self.bg_color,
            fg=self.secondary_text
        )
        subtitle_label.pack()
        
        # Main conversion frame
        main_frame = tk.Frame(self.root, bg=self.secondary_bg, padx=30, pady=30)
        main_frame.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)
        
        # Amount input
        amount_label = tk.Label(
            main_frame,
            text="Amount",
            font=("Segoe UI", 12, "bold"),
            bg=self.secondary_bg,
            fg=self.text_color
        )
        amount_label.pack(anchor="w", pady=(0, 5))
        
        self.amount_entry = tk.Entry(
            main_frame,
            font=("Segoe UI", 16),
            bg=self.accent_color,
            fg=self.text_color,
            insertbackground=self.text_color,
            relief=tk.FLAT,
            bd=0
        )
        self.amount_entry.pack(fill=tk.X, ipady=10, pady=(0, 20))
        self.amount_entry.insert(0, "1.00")
        
        # Currency selection row - Labels
        currency_labels_frame = tk.Frame(main_frame, bg=self.secondary_bg)
        currency_labels_frame.pack(fill=tk.X, pady=(0, 5))
        
        from_label = tk.Label(
            currency_labels_frame,
            text="From",
            font=("Segoe UI", 12, "bold"),
            bg=self.secondary_bg,
            fg=self.text_color
        )
        from_label.pack(side=tk.LEFT)
        
        to_label = tk.Label(
            currency_labels_frame,
            text="To",
            font=("Segoe UI", 12, "bold"),
            bg=self.secondary_bg,
            fg=self.text_color
        )
        to_label.pack(side=tk.RIGHT)
        
        # Currency selection row - Dropdowns and Swap button
        currency_frame = tk.Frame(main_frame, bg=self.secondary_bg)
        currency_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Configure style for combobox
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "TCombobox",
            fieldbackground=self.accent_color,
            background=self.accent_color,
            foreground=self.highlight_color,  # Bright cyan for currency text
            borderwidth=0,
            relief=tk.FLAT
        )
        style.map("TCombobox",
            fieldbackground=[('readonly', self.accent_color)],
            selectbackground=[('readonly', self.accent_color)],
            selectforeground=[('readonly', self.highlight_color)],
            foreground=[('readonly', self.highlight_color)]
        )
        
        # From currency (left side)
        from_container = tk.Frame(currency_frame, bg=self.secondary_bg)
        from_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.from_currency = ttk.Combobox(
            from_container,
            values=self.currencies,
            font=("Segoe UI", 14),
            state="readonly",
            style="TCombobox"
        )
        self.from_currency.set("USD")
        self.from_currency.pack(fill=tk.BOTH, ipady=8)
        
        # Swap button (center)
        swap_container = tk.Frame(currency_frame, bg=self.secondary_bg)
        swap_container.pack(side=tk.LEFT, padx=10)
        
        swap_button = tk.Button(
            swap_container,
            text="⇄",
            font=("Segoe UI", 18, "bold"),
            bg=self.accent_color,
            fg=self.highlight_color,
            activebackground=self.highlight_color,
            activeforeground=self.accent_color,
            relief=tk.FLAT,
            bd=0,
            width=3,
            height=1,
            command=self.swap_currencies
        )
        swap_button.pack()
        
        # To currency (right side)
        to_container = tk.Frame(currency_frame, bg=self.secondary_bg)
        to_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.to_currency = ttk.Combobox(
            to_container,
            values=self.currencies,
            font=("Segoe UI", 14),
            state="readonly",
            style="TCombobox"
        )
        self.to_currency.set("EUR")
        self.to_currency.pack(fill=tk.BOTH, ipady=8)
        
        # Convert button
        convert_button = tk.Button(
            main_frame,
            text="Convert",
            font=("Segoe UI", 14, "bold"),
            bg=self.highlight_color,
            fg=self.bg_color,
            activebackground="#00b8d4",
            activeforeground=self.bg_color,
            relief=tk.FLAT,
            bd=0,
            command=self.convert_currency
        )
        convert_button.pack(fill=tk.X, ipady=12, pady=(10, 20))
        
        # Result frame - HIGHLY VISIBLE with border
        result_container = tk.Frame(main_frame, bg=self.highlight_color, padx=2, pady=2)
        result_container.pack(fill=tk.X, pady=(15, 0))
        
        result_frame = tk.Frame(result_container, bg=self.accent_color, padx=25, pady=25)
        result_frame.pack(fill=tk.BOTH, expand=True)
        
        # Add a clear "RESULT" label
        result_title = tk.Label(
            result_frame,
            text="▼ CONVERSION RESULT ▼",
            font=("Segoe UI", 11, "bold"),
            bg=self.accent_color,
            fg=self.highlight_color
        )
        result_title.pack(pady=(0, 10))
        
        self.result_label = tk.Label(
            result_frame,
            text="Click Convert to see result",
            font=("Segoe UI", 22, "bold"),
            bg=self.accent_color,
            fg=self.highlight_color,
            wraplength=500
        )
        self.result_label.pack()
        
        self.rate_label = tk.Label(
            result_frame,
            text="Exchange rate will appear here",
            font=("Segoe UI", 11),
            bg=self.accent_color,
            fg=self.secondary_text
        )
        self.rate_label.pack(pady=(8, 0))
        
        # Status bar
        status_frame = tk.Frame(self.root, bg=self.bg_color)
        status_frame.pack(fill=tk.X, padx=30, pady=(0, 20))
        
        self.status_label = tk.Label(
            status_frame,
            text="Loading exchange rates...",
            font=("Segoe UI", 9),
            bg=self.bg_color,
            fg=self.secondary_text
        )
        self.status_label.pack(anchor="w")
        
        # Refresh button
        refresh_button = tk.Button(
            status_frame,
            text="🔄 Refresh Rates",
            font=("Segoe UI", 9),
            bg=self.bg_color,
            fg=self.highlight_color,
            activebackground=self.bg_color,
            activeforeground=self.highlight_color,
            relief=tk.FLAT,
            bd=0,
            command=self.fetch_exchange_rates
        )
        refresh_button.pack(anchor="e", pady=(5, 0))
    
    def fetch_exchange_rates(self):
        """Fetch exchange rates from API"""
        try:
            self.status_label.config(text="Fetching exchange rates...")
            self.root.update()
            
            # Using exchangerate-api.com (free tier)
            url = f"https://api.exchangerate-api.com/v4/latest/{self.base_currency}"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            self.exchange_rates = data["rates"]
            self.last_update = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            self.status_label.config(
                text=f"✓ Rates updated: {self.last_update}"
            )   
            
        except requests.exceptions.RequestException as e:
            messagebox.showerror(
                "Connection Error",
                f"Failed to fetch exchange rates:\n{str(e)}\n\nPlease check your internet connection."
            )
            self.status_label.config(text="❌ Failed to fetch rates")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
            self.status_label.config(text="❌ Error loading rates")
    
    def convert_currency(self):
        """Convert currency based on user input"""
        print("\n=== CONVERT BUTTON CLICKED ===")
        try:
            amount = float(self.amount_entry.get())
            from_curr = self.from_currency.get()
            to_curr = self.to_currency.get()
            print(f"Converting: {amount} {from_curr} to {to_curr}")
            
            if not self.exchange_rates:
                messagebox.showwarning(
                    "No Data",
                    "Exchange rates not available. Please refresh."
                )
                return
            
            # Convert from source to USD, then to target
            if from_curr == self.base_currency:
                rate = self.exchange_rates[to_curr]
                result = amount * rate
            elif to_curr == self.base_currency:
                rate = 1 / self.exchange_rates[from_curr]
                result = amount * rate
            else:
                # Convert through USD
                to_usd = amount / self.exchange_rates[from_curr]
                result = to_usd * self.exchange_rates[to_curr]
                rate = self.exchange_rates[to_curr] / self.exchange_rates[from_curr]
            
            # Display results
            result_text = f"{result:,.2f} {to_curr}"
            rate_text = f"1 {from_curr} = {rate:.4f} {to_curr}"
            
            print(f"Result: {result_text}")
            print(f"Rate: {rate_text}")
            
            self.result_label.config(text=result_text)
            self.rate_label.config(text=rate_text)
            
            print("✓ Labels updated successfully!")
            
        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid number for the amount."
            )
        except KeyError:
            messagebox.showerror(
                "Currency Error",
                "Selected currency not found in exchange rates."
            )
        except Exception as e:
            messagebox.showerror("Error", f"Conversion failed:\n{str(e)}")
    
    def swap_currencies(self):
        """Swap from and to currencies"""
        from_curr = self.from_currency.get()
        to_curr = self.to_currency.get()
        
        self.from_currency.set(to_curr)
        self.to_currency.set(from_curr)
        
        # Auto-convert if amount is entered
        if self.amount_entry.get():
            self.convert_currency()


def main():
    root = tk.Tk()
    app = CurrencyConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

