"""Centralized Light / Dark QSS theme tokens inspired by DaVinci Configurator Classic 5.30.35."""

from typing import Dict

# Scrollbar thickness in px, shared by the stylesheet and by layout code that
# must reserve room for a scrollbar (e.g. the left navigation rail's host).
SCROLLBAR_THICKNESS = 8

LIGHT_THEME: Dict[str, str] = {
    "name": "light",
    "chrome_bg": "#f0f2f5",
    "menubar_bg": "#f8fafc",
    "toolbar_bg": "#f1f3f6",
    "surface": "#ffffff",
    "cell_bg": "#ffffff",
    "header_bg": "#eef1f6",
    "text": "#262626",
    "text_muted": "#59606b",
    "border": "#c9d0dc",
    "tab_shadow": "#ced5e5",
    "tab_inactive": "#e4e8f0",
    "selection": "#d8e6f8",
    "accent": "#1d4ed8",
    "accent_soft": "#eff6ff",
    "status_bg": "#e6eaf0",
    "hover": "#f1f5f9",
    "alt_row": "#f8fafc",
}

DARK_THEME: Dict[str, str] = {
    "name": "dark",
    "chrome_bg": "#1e1e1e",
    "menubar_bg": "#252526",
    "toolbar_bg": "#2b2b2b",
    "surface": "#262626",
    "cell_bg": "#2f2f2f",
    "header_bg": "#383d3f",
    "text": "#cccccc",
    "text_muted": "#aaaaaa",
    "border": "#44474a",
    "tab_shadow": "#1b1d1f",
    "tab_inactive": "#313335",
    "selection": "#494949",
    "accent": "#60a5fa",
    "accent_soft": "#1e3a5f",
    "status_bg": "#1f2224",
    "hover": "#3a3d40",
    "alt_row": "#2a2d2f",
}


def normalize_theme_name(name: str) -> str:
    """Normalize arbitrary theme string to 'light' or 'dark'."""
    norm = (name or "light").strip().lower()
    return "dark" if norm == "dark" else "light"


def get_theme_tokens(theme_name: str = "light") -> Dict[str, str]:
    """Return a copy of the palette token dictionary for the given theme."""
    return dict(DARK_THEME if normalize_theme_name(theme_name) == "dark" else LIGHT_THEME)


def build_stylesheet(theme_name: str = "light") -> str:
    """Build a cohesive DaVinci Configurator QSS stylesheet for Light or Dark mode."""
    t = get_theme_tokens(theme_name)
    return f"""
QMainWindow, QDialog {{
    background-color: {t['chrome_bg']};
    color: {t['text']};
}}
QWidget {{
    color: {t['text']};
}}
QMenuBar {{
    background-color: {t['menubar_bg']};
    color: {t['text']};
    border-bottom: 1px solid {t['border']};
    padding: 2px 4px;
}}
QMenuBar::item {{
    background: transparent;
    padding: 4px 8px;
    border-radius: 4px;
}}
QMenuBar::item:selected {{
    background-color: {t['hover']};
}}
QMenu {{
    background-color: {t['surface']};
    color: {t['text']};
    border: 1px solid {t['border']};
    padding: 4px 0px;
}}
QMenu::item {{
    padding: 5px 24px 5px 14px;
}}
QMenu::item:selected {{
    background-color: {t['selection']};
    color: {t['text']};
}}
QToolBar {{
    background-color: {t['toolbar_bg']};
    border-bottom: 1px solid {t['border']};
    spacing: 4px;
    padding: 3px 6px;
}}
QTabWidget::pane {{
    background-color: {t['surface']};
    border: 1px solid {t['border']};
}}
QTabBar {{
    background-color: {t['tab_inactive']};
}}
QTabBar::tab {{
    background-color: {t['tab_inactive']};
    color: {t['text_muted']};
    border: 1px solid {t['border']};
    border-bottom: none;
    padding: 5px 12px;
    margin-right: 1px;
}}
QTabBar::tab:hover {{
    background-color: {t['hover']};
    color: {t['text']};
}}
QTabBar::tab:selected {{
    background-color: {t['surface']};
    color: {t['text']};
    font-weight: 600;
    border-top: 2px solid {t['accent']};
}}
QDockWidget {{
    color: {t['text']};
    titlebar-close-icon: none;
}}
QDockWidget::title {{
    background-color: {t['header_bg']};
    color: {t['text']};
    padding: 5px 8px;
    border-bottom: 1px solid {t['border']};
    font-weight: 600;
}}
QMainWindow::separator {{
    background-color: {t['border']};
    width: 6px;
    height: 8px;
}}
QMainWindow::separator:hover {{
    background-color: {t['accent']};
}}
QTreeWidget, QListWidget, QTableWidget {{
    background-color: {t['cell_bg']};
    alternate-background-color: {t['alt_row']};
    color: {t['text']};
    border: 1px solid {t['border']};
    gridline-color: {t['border']};
    selection-background-color: {t['selection']};
    selection-color: {t['text']};
}}
QTreeWidget::item:hover, QListWidget::item:hover {{
    background-color: {t['hover']};
}}
QTreeWidget::item:selected, QListWidget::item:selected {{
    background-color: {t['selection']};
    color: {t['text']};
}}
QHeaderView::section {{
    background-color: {t['header_bg']};
    color: {t['text']};
    padding: 4px 8px;
    border: 1px solid {t['border']};
    font-weight: 600;
}}
QGroupBox {{
    background-color: {t['surface']};
    border: 1px solid {t['border']};
    border-radius: 6px;
    margin-top: 10px;
    padding-top: 8px;
    font-weight: 600;
}}
QGroupBox::title {{
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 4px;
    color: {t['text']};
}}
QLineEdit, QPlainTextEdit, QTextEdit, QComboBox, QSpinBox, QDoubleSpinBox {{
    background-color: {t['cell_bg']};
    color: {t['text']};
    border: 1px solid {t['border']};
    border-radius: 4px;
    padding: 3px 6px;
    selection-background-color: {t['selection']};
}}
QLineEdit:focus, QPlainTextEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus {{
    border: 1px solid {t['accent']};
}}
QPushButton, QToolButton {{
    background-color: {t['surface']};
    color: {t['text']};
    border: 1px solid {t['border']};
    border-radius: 4px;
    padding: 4px 10px;
}}
QPushButton:hover, QToolButton:hover {{
    background-color: {t['hover']};
}}
QPushButton:pressed, QToolButton:checked {{
    background-color: {t['selection']};
    border-color: {t['accent']};
}}
QPushButton:disabled, QToolButton:disabled {{
    color: {t['text_muted']};
}}
QFrame#EditorMetaStrip {{
    background-color: {t['header_bg']};
    border-bottom: 1px solid {t['border']};
}}
QFrame#ProblemsToolbar,
QFrame#DifferenceToolbar,
QFrame#VarianceToolbar,
QFrame#FindUsageToolbar,
QFrame#ConsoleLogToolbar,
QFrame#UnresolvedRefsToolbar,
QFrame#InputFilesToolbar,
QFrame#GenResultCard {{
    background-color: {t['header_bg']};
    border: 1px solid {t['border']};
    border-radius: 4px;
}}
QStatusBar {{
    background-color: {t['status_bg']};
    color: {t['text']};
    border-top: 1px solid {t['border']};
}}
QStatusBar QLabel {{
    color: {t['text']};
    background: transparent;
}}
QPushButton#PhaseBadgeButton {{
    background-color: {t['accent_soft']};
    color: {t['accent']};
    border: 1px solid {t['accent']};
    border-radius: 4px;
    padding: 2px 10px;
    font-weight: 600;
}}
QPushButton#PhaseBadgeButton:hover {{
    background-color: {t['selection']};
}}
QScrollBar:vertical {{
    background: transparent;
    width: {SCROLLBAR_THICKNESS}px;
    margin: 0px;
}}
QScrollBar::handle:vertical {{
    background: {t['border']};
    border-radius: 4px;
    min-height: 24px;
}}
QScrollBar:horizontal {{
    background: transparent;
    height: {SCROLLBAR_THICKNESS}px;
    margin: 0px;
}}
QScrollBar::handle:horizontal {{
    background: {t['border']};
    border-radius: 4px;
    min-width: 24px;
}}
"""


def apply_theme(target, theme_name: str = "light") -> str:
    """Apply the normalized theme stylesheet to a QWidget / QApplication."""
    normalized = normalize_theme_name(theme_name)
    if target is not None and hasattr(target, "setStyleSheet"):
        target.setStyleSheet(build_stylesheet(normalized))
    return normalized
