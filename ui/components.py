"""
Reusable UI components.
Contains custom widgets and component builders.
"""

import tkinter as tk
from tkinter import ttk
from config.theme import Theme
from typing import Callable, List


class UIComponents:
    """Factory for creating styled UI components."""
    
    @staticmethod
    def create_label(
        parent: tk.Widget,
        text: str,
        font: tuple,
        fg: str,
        bg: str,
        **kwargs
    ) -> tk.Label:
        """Create a styled label."""
        return tk.Label(
            parent,
            text=text,
            font=font,
            fg=fg,
            bg=bg,
            **kwargs
        )
    
    @staticmethod
    def create_entry(
        parent: tk.Widget,
        font: tuple,
        bg: str,
        fg: str,
        **kwargs
    ) -> tk.Entry:
        """Create a styled entry field."""
        return tk.Entry(
            parent,
            font=font,
            bg=bg,
            fg=fg,
            insertbackground=fg,
            relief=tk.FLAT,
            bd=0,
            **kwargs
        )
    
    @staticmethod
    def create_button(
        parent: tk.Widget,
        text: str,
        command: Callable,
        font: tuple,
        bg: str,
        fg: str,
        active_bg: str,
        active_fg: str,
        **kwargs
    ) -> tk.Button:
        """Create a styled button."""
        return tk.Button(
            parent,
            text=text,
            font=font,
            bg=bg,
            fg=fg,
            activebackground=active_bg,
            activeforeground=active_fg,
            relief=tk.FLAT,
            bd=0,
            command=command,
            **kwargs
        )
    
    @staticmethod
    def create_combobox(
        parent: tk.Widget,
        values: List[str],
        font: tuple,
        style_name: str = "TCombobox",
        **kwargs
    ) -> ttk.Combobox:
        """Create a styled combobox."""
        return ttk.Combobox(
            parent,
            values=values,
            font=font,
            state="readonly",
            style=style_name,
            **kwargs
        )
    
    @staticmethod
    def configure_combobox_style(style: ttk.Style, theme: Theme):
        """Configure the combobox style."""
        style.theme_use('clam')
        style.configure(
            "TCombobox",
            fieldbackground=theme.ACCENT,
            background=theme.ACCENT,
            foreground=theme.HIGHLIGHT,
            borderwidth=0,
            relief=tk.FLAT
        )
        style.map("TCombobox",
            fieldbackground=[('readonly', theme.ACCENT)],
            selectbackground=[('readonly', theme.ACCENT)],
            selectforeground=[('readonly', theme.HIGHLIGHT)],
            foreground=[('readonly', theme.HIGHLIGHT)]
        )


class TitleSection:
    """Title section component."""
    
    def __init__(self, parent: tk.Widget, theme: Theme):
        self.frame = tk.Frame(parent, bg=theme.BACKGROUND)
        self.frame.pack(pady=20)
        
        title = UIComponents.create_label(
            self.frame,
            text="💱 Currency Exchange",
            font=theme.FONT_TITLE,
            fg=theme.HIGHLIGHT,
            bg=theme.BACKGROUND
        )
        title.pack()
        
        subtitle = UIComponents.create_label(
            self.frame,
            text="Real-time currency conversion",
            font=theme.FONT_SUBTITLE,
            fg=theme.TEXT_SECONDARY,
            bg=theme.BACKGROUND
        )
        subtitle.pack()


class StatusBar:
    """Status bar component."""
    
    def __init__(self, parent: tk.Widget, theme: Theme):
        self.theme = theme
        self.frame = tk.Frame(parent, bg=theme.BACKGROUND)
        self.frame.pack(fill=tk.X, padx=30, pady=(0, 20))
        
        self.status_label = UIComponents.create_label(
            self.frame,
            text="",
            font=theme.FONT_STATUS,
            fg=theme.TEXT_SECONDARY,
            bg=theme.BACKGROUND
        )
        self.status_label.pack(anchor="w")
    
    def set_text(self, text: str):
        """Update the status text."""
        self.status_label.config(text=text)
    
    def add_refresh_button(self, command: Callable):
        """Add a refresh button to the status bar."""
        refresh_button = UIComponents.create_button(
            self.frame,
            text="🔄 Refresh Rates",
            command=command,
            font=self.theme.FONT_STATUS,
            bg=self.theme.BACKGROUND,
            fg=self.theme.HIGHLIGHT,
            active_bg=self.theme.BACKGROUND,
            active_fg=self.theme.HIGHLIGHT
        )
        refresh_button.pack(anchor="e", pady=(5, 0))

