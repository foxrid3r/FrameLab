"""Visual styling for the Qt workspace."""

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPainter, QPalette
from PySide6.QtWidgets import QLabel, QSizePolicy


class SourceLabel(QLabel):
    """Keep the source path on one line as the workspace resizes."""

    def __init__(self, text):
        super().__init__(text)
        self.setObjectName('sourcePath')
        self.setTextFormat(Qt.TextFormat.PlainText)
        self.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setPen(self.palette().color(QPalette.ColorRole.WindowText))
        bounds = self.contentsRect()
        text = self.fontMetrics().elidedText(self.text(), Qt.TextElideMode.ElideMiddle, bounds.width())
        painter.drawText(bounds, Qt.AlignmentFlag.AlignVCenter, text)


def configure_theme(application):
    application.setStyle('Fusion')
    palette = application.palette()
    colors = {
        QPalette.ColorRole.Window: '#191919',
        QPalette.ColorRole.WindowText: '#eeeeee',
        QPalette.ColorRole.Base: '#1d1d1d',
        QPalette.ColorRole.AlternateBase: '#232323',
        QPalette.ColorRole.Text: '#eeeeee',
        QPalette.ColorRole.Button: '#353535',
        QPalette.ColorRole.ButtonText: '#eeeeee',
        QPalette.ColorRole.PlaceholderText: '#aeaeae',
        QPalette.ColorRole.Highlight: '#355f95',
        QPalette.ColorRole.HighlightedText: '#ffffff',
        QPalette.ColorRole.ToolTipBase: '#272727',
        QPalette.ColorRole.ToolTipText: '#eeeeee',
    }
    for role, color in colors.items():
        palette.setColor(role, QColor(color))
    for role in (QPalette.ColorRole.WindowText, QPalette.ColorRole.Text, QPalette.ColorRole.ButtonText):
        palette.setColor(QPalette.ColorGroup.Disabled, role, QColor('#929292'))
    application.setPalette(palette)
    application.setStyleSheet(WORKSPACE_STYLE)


WORKSPACE_STYLE = """
QWidget#workspace { background: #191919; }
QWidget { font-size: 13px; }
QLabel, QCheckBox { background: transparent; }
QLabel:disabled, QCheckBox:disabled { color: #929292; }
QCheckBox { spacing: 6px; }
QCheckBox::indicator {
    width: 12px;
    height: 12px;
    background: #1d1d1d;
    border: 1px solid #808080;
    border-radius: 3px;
}
QCheckBox::indicator:checked { image: url("__CHECKMARK__"); }
QCheckBox::indicator:hover, QCheckBox:focus::indicator { border-color: #eeeeee; }
QCheckBox::indicator:disabled { background: #2b2b2b; border-color: #555555; }

QWidget#toolbar, QWidget#timeline {
    background: #272727;
    border: 1px solid #414141;
    border-radius: 6px;
}
QLabel#brand { color: #f5f5f5; font-size: 20px; font-weight: 700; }
QLabel#sourcePath { color: #bdbdbd; }
QWidget#inspector, QScrollArea#inspectorScroll { background: #191919; border: none; }
QGroupBox {
    background: #272727;
    border: 1px solid #414141;
    border-radius: 6px;
    margin-top: 10px;
    padding-top: 7px;
    font-weight: 600;
}
QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 8px;
    padding: 0 4px;
    color: #d8d8d8;
}
QGroupBox QLabel, QGroupBox QCheckBox, QGroupBox QPushButton { font-weight: 400; }
QSplitter::handle:hover { background: #777777; }

QPushButton {
    background: #353535;
    border: 1px solid #525252;
    border-radius: 4px;
    padding: 5px 12px;
}
QPushButton:hover { background: #454545; }
QPushButton:pressed { background: #292929; }
QPushButton:focus, QLineEdit:focus, QComboBox:focus { border-color: #9dc7ff; }
QPushButton:disabled { color: #929292; background: #2d2d2d; border-color: #414141; }
QPushButton[primary="true"], QPushButton:checked {
    background: #86b7f6;
    border-color: #86b7f6;
    color: #242424;
    font-weight: 600;
}
QPushButton[primary="true"]:hover, QPushButton:checked:hover { background: #a6ccff; }
QPushButton[primary="true"]:focus, QPushButton:checked:focus { border-color: #edf5ff; }
QPushButton[primary="true"]:disabled, QPushButton:checked:disabled {
    color: #929292;
    background: #2d2d2d;
    border-color: #414141;
}

QLineEdit, QComboBox {
    background: #1d1d1d;
    border: 1px solid #525252;
    border-radius: 4px;
    padding: 4px 6px;
    selection-background-color: #355f95;
}
QLineEdit:disabled, QComboBox:disabled { color: #929292; }
QComboBox QAbstractItemView {
    background: #272727;
    selection-background-color: #355f95;
}
QTreeWidget {
    background: #1d1d1d;
    alternate-background-color: #232323;
    border: 1px solid #414141;
    border-radius: 4px;
    selection-background-color: #355f95;
}
QHeaderView::section {
    background: #333333;
    border: none;
    border-right: 1px solid #414141;
    padding: 4px 6px;
    color: #dddddd;
}
QProgressBar {
    background: #1d1d1d;
    border: 1px solid #525252;
    border-radius: 4px;
    text-align: center;
}
QProgressBar::chunk { background: #355f95; border-radius: 3px; }

QSlider::groove:horizontal { background: #555555; height: 4px; border-radius: 2px; }
QSlider::sub-page:horizontal { background: #86b7f6; border-radius: 2px; }
QSlider::handle:horizontal {
    background: #b7d7ff;
    width: 12px;
    margin: -4px 0;
    border-radius: 6px;
}
QSlider::handle:horizontal:disabled { background: #777777; }
QSlider::handle:horizontal:focus { background: #ffffff; }

QTabWidget::pane { background: #272727; border: 1px solid #414141; border-radius: 5px; }
QTabBar::tab {
    background: #212121;
    color: #bdbdbd;
    border-top: 2px solid transparent;
    padding: 6px 15px;
}
QTabBar::tab:hover { background: #393939; color: #ffffff; }
QTabBar::tab:selected {
    background: #272727;
    border-top-color: #86b7f6;
    color: #f4f4f4;
}
QTabBar::tab:focus { text-decoration: underline; }
""".replace('__CHECKMARK__', (Path(__file__).resolve().parent / 'assets' / 'checkmark.svg').as_posix())
