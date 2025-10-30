"""
Main application window.
Contains the primary UI layout and event handlers.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from config.theme import Theme
from config.settings import Settings
from core.api_service import ExchangeRateAPI
from core.converter import CurrencyConverter
from ui.components import UIComponents, TitleSection, StatusBar


class MainWindow:
    """Main application window."""
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.theme = Theme()
        self.settings = Settings()
        
        # Initialize services
        self.api_service = ExchangeRateAPI()
        
        # Setup window
        self._setup_window()
        
        # Build UI
        self._build_ui()
        
        # Load exchange rates
        self._initial_load()
    
    def _setup_window(self):
        """Configure the main window."""
        self.root.title("Currency Exchange")
        self.root.geometry(f"{self.theme.WINDOW_WIDTH}x{self.theme.WINDOW_HEIGHT}")
        self.root.resizable(self.theme.WINDOW_RESIZABLE, self.theme.WINDOW_RESIZABLE)
        self.root.configure(bg=self.theme.BACKGROUND)
    
    def _build_ui(self):
        """Build the user interface."""
        # Title section
        TitleSection(self.root, self.theme)
        
        # Main frame
        main_frame = tk.Frame(
            self.root,
            bg=self.theme.SECONDARY_BACKGROUND,
            padx=self.theme.PADDING_LARGE,
            pady=self.theme.PADDING_LARGE
        )
        main_frame.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)
        
        # Build sections
        self._build_amount_section(main_frame)
        self._build_currency_section(main_frame)
        self._build_convert_button(main_frame)
        self._build_result_section(main_frame)
        
        # Status bar
        self.status_bar = StatusBar(self.root, self.theme)
        self.status_bar.add_refresh_button(self._refresh_rates)
    
    def _build_amount_section(self, parent: tk.Widget):
        """Build the amount input section."""
        label = UIComponents.create_label(
            parent,
            text="Amount",
            font=self.theme.FONT_LABEL,
            fg=self.theme.TEXT_PRIMARY,
            bg=self.theme.SECONDARY_BACKGROUND
        )
        label.pack(anchor="w", pady=(0, 5))
        
        self.amount_entry = UIComponents.create_entry(
            parent,
            font=self.theme.FONT_INPUT,
            bg=self.theme.ACCENT,
            fg=self.theme.TEXT_PRIMARY
        )
        self.amount_entry.pack(fill=tk.X, ipady=10, pady=(0, 20))
        self.amount_entry.insert(0, self.settings.DEFAULT_AMOUNT)
    
    def _build_currency_section(self, parent: tk.Widget):
        """Build the currency selection section."""
        # Labels row
        labels_frame = tk.Frame(parent, bg=self.theme.SECONDARY_BACKGROUND)
        labels_frame.pack(fill=tk.X, pady=(0, 5))
        
        from_label = UIComponents.create_label(
            labels_frame,
            text="From",
            font=self.theme.FONT_LABEL,
            fg=self.theme.TEXT_PRIMARY,
            bg=self.theme.SECONDARY_BACKGROUND
        )
        from_label.pack(side=tk.LEFT)
        
        to_label = UIComponents.create_label(
            labels_frame,
            text="To",
            font=self.theme.FONT_LABEL,
            fg=self.theme.TEXT_PRIMARY,
            bg=self.theme.SECONDARY_BACKGROUND
        )
        to_label.pack(side=tk.RIGHT)
        
        # Currency selectors and swap button row
        currency_frame = tk.Frame(parent, bg=self.theme.SECONDARY_BACKGROUND)
        currency_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Configure combobox style
        style = ttk.Style()
        UIComponents.configure_combobox_style(style, self.theme)
        
        # From currency
        from_container = tk.Frame(currency_frame, bg=self.theme.SECONDARY_BACKGROUND)
        from_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.from_currency = UIComponents.create_combobox(
            from_container,
            values=self.settings.CURRENCIES,
            font=self.theme.FONT_DROPDOWN
        )
        self.from_currency.set(self.settings.DEFAULT_FROM_CURRENCY)
        self.from_currency.pack(fill=tk.BOTH, ipady=8)
        
        # Swap button
        swap_container = tk.Frame(currency_frame, bg=self.theme.SECONDARY_BACKGROUND)
        swap_container.pack(side=tk.LEFT, padx=10)
        
        swap_button = UIComponents.create_button(
            swap_container,
            text="⇄",
            command=self._swap_currencies,
            font=self.theme.FONT_SWAP,
            bg=self.theme.ACCENT,
            fg=self.theme.HIGHLIGHT,
            active_bg=self.theme.HIGHLIGHT,
            active_fg=self.theme.ACCENT,
            width=3,
            height=1
        )
        swap_button.pack()
        
        # To currency
        to_container = tk.Frame(currency_frame, bg=self.theme.SECONDARY_BACKGROUND)
        to_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.to_currency = UIComponents.create_combobox(
            to_container,
            values=self.settings.CURRENCIES,
            font=self.theme.FONT_DROPDOWN
        )
        self.to_currency.set(self.settings.DEFAULT_TO_CURRENCY)
        self.to_currency.pack(fill=tk.BOTH, ipady=8)
    
    def _build_convert_button(self, parent: tk.Widget):
        """Build the convert button."""
        convert_button = UIComponents.create_button(
            parent,
            text="Convert",
            command=self._convert_currency,
            font=self.theme.FONT_BUTTON,
            bg=self.theme.HIGHLIGHT,
            fg=self.theme.BACKGROUND,
            active_bg="#00b8d4",
            active_fg=self.theme.BACKGROUND
        )
        convert_button.pack(fill=tk.X, ipady=12, pady=(10, 20))
    
    def _build_result_section(self, parent: tk.Widget):
        """Build the result display section."""
        # Container with border
        result_container = tk.Frame(
            parent,
            bg=self.theme.HIGHLIGHT,
            padx=2,
            pady=2
        )
        result_container.pack(fill=tk.X, pady=(15, 0))
        
        result_frame = tk.Frame(
            result_container,
            bg=self.theme.ACCENT,
            padx=25,
            pady=25
        )
        result_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        result_title = UIComponents.create_label(
            result_frame,
            text="▼ CONVERSION RESULT ▼",
            font=self.theme.FONT_RATE,
            fg=self.theme.HIGHLIGHT,
            bg=self.theme.ACCENT
        )
        result_title.pack(pady=(0, 10))
        
        # Result amount
        self.result_label = UIComponents.create_label(
            result_frame,
            text=self.settings.MSG_RESULT_PLACEHOLDER,
            font=self.theme.FONT_RESULT,
            fg=self.theme.HIGHLIGHT,
            bg=self.theme.ACCENT,
            wraplength=500
        )
        self.result_label.pack()
        
        # Exchange rate
        self.rate_label = UIComponents.create_label(
            result_frame,
            text=self.settings.MSG_RATE_PLACEHOLDER,
            font=self.theme.FONT_RATE,
            fg=self.theme.TEXT_SECONDARY,
            bg=self.theme.ACCENT
        )
        self.rate_label.pack(pady=(8, 0))
    
    def _initial_load(self):
        """Load exchange rates on startup."""
        self.status_bar.set_text(self.settings.MSG_LOADING)
        self.root.update()
        self._refresh_rates()
    
    def _refresh_rates(self):
        """Refresh exchange rates from API."""
        self.status_bar.set_text(self.settings.MSG_LOADING)
        self.root.update()
        
        success, message = self.api_service.fetch_rates()
        
        if success:
            self.status_bar.set_text(message)
        else:
            self.status_bar.set_text(self.settings.MSG_FAILED)
            messagebox.showerror("Connection Error", message)
    
    def _convert_currency(self):
        """Handle currency conversion."""
        print("\n=== CONVERT BUTTON CLICKED ===")
        
        # Get input values
        amount_str = self.amount_entry.get()
        from_curr = self.from_currency.get()
        to_curr = self.to_currency.get()
        
        print(f"Converting: {amount_str} {from_curr} to {to_curr}")
        
        # Check if rates are available
        if not self.api_service.has_rates():
            messagebox.showwarning("No Data", self.settings.MSG_NO_DATA)
            return
        
        # Create converter with current rates
        converter = CurrencyConverter(self.api_service.get_rates())
        
        # Validate amount
        is_valid, amount = converter.validate_amount(amount_str)
        if not is_valid:
            messagebox.showerror("Invalid Input", self.settings.MSG_INVALID_INPUT)
            return
        
        try:
            # Perform conversion
            result, rate = converter.convert(amount, from_curr, to_curr)
            
            # Format results
            result_text = converter.format_result(result, to_curr)
            rate_text = converter.format_rate(rate, from_curr, to_curr)
            
            print(f"Result: {result_text}")
            print(f"Rate: {rate_text}")
            
            # Update UI
            self.result_label.config(text=result_text)
            self.rate_label.config(text=rate_text)
            
            print("✓ Labels updated successfully!")
            
        except KeyError:
            messagebox.showerror("Currency Error", self.settings.MSG_CURRENCY_ERROR)
        except Exception as e:
            messagebox.showerror("Error", f"Conversion failed:\n{str(e)}")
    
    def _swap_currencies(self):
        """Swap from and to currencies."""
        from_curr = self.from_currency.get()
        to_curr = self.to_currency.get()
        
        self.from_currency.set(to_curr)
        self.to_currency.set(from_curr)
        
        # Auto-convert if amount is entered
        if self.amount_entry.get():
            self._convert_currency()

