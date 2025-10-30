"""
Theme configuration for the Currency Exchange application.
Contains all color schemes, fonts, and styling constants.
"""

class Theme:
    """Application theme configuration."""
    
    # Color Palette
    BACKGROUND = "#1a1a2e"
    SECONDARY_BACKGROUND = "#16213e"
    ACCENT = "#0f3460"
    HIGHLIGHT = "#00d4ff"
    TEXT_PRIMARY = "#ffffff"
    TEXT_SECONDARY = "#a0a0a0"
    
    # Fonts
    FONT_FAMILY = "Segoe UI"
    FONT_TITLE = (FONT_FAMILY, 28, "bold")
    FONT_SUBTITLE = (FONT_FAMILY, 12)
    FONT_LABEL = (FONT_FAMILY, 12, "bold")
    FONT_INPUT = (FONT_FAMILY, 16)
    FONT_DROPDOWN = (FONT_FAMILY, 14)
    FONT_BUTTON = (FONT_FAMILY, 14, "bold")
    FONT_RESULT = (FONT_FAMILY, 22, "bold")
    FONT_RATE = (FONT_FAMILY, 11)
    FONT_STATUS = (FONT_FAMILY, 9)
    FONT_SWAP = (FONT_FAMILY, 18, "bold")
    
    # Spacing
    PADDING_LARGE = 30
    PADDING_MEDIUM = 20
    PADDING_SMALL = 10
    
    # Window Settings
    WINDOW_WIDTH = 600
    WINDOW_HEIGHT = 750
    WINDOW_RESIZABLE = True

