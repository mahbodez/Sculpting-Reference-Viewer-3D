"""The viewport's ordered selection of existing menu actions."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractItemView,
    QDialog,
    QDialogButtonBox,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMenu,
    QVBoxLayout,
)

DEFAULT_COMMANDS = (
    "view.frame", "view.projection", "view.section",
    "model.tool", "model.duplicate", "model.reset_transform",
    "measure.tool", "annotate.tool", "camera.save_view",
    "edit.undo", "edit.redo", "render.viewport", "render.image",
)


class MenuEditor(QDialog):
    def __init__(self, parent, labels, selected):
        super().__init__(parent)
        self.setWindowTitle("Customize Viewport Menu")
        self.resize(400, 520)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Check commands to include. Drag rows to reorder."))
        self.rows = QListWidget()
        self.rows.setDragDropMode(QAbstractItemView.DragDropMode.InternalMove)
        layout.addWidget(self.rows)
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
            | QDialogButtonBox.StandardButton.RestoreDefaults)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        buttons.button(QDialogButtonBox.StandardButton.RestoreDefaults).clicked.connect(
            lambda: self.populate(DEFAULT_COMMANDS))
        layout.addWidget(buttons)
        self.labels = labels
        self.populate(selected)

    def populate(self, selected):
        self.rows.clear()
        for key in dict.fromkeys([*selected, *sorted(self.labels, key=self.labels.get)]):
            if key in self.labels:
                row = QListWidgetItem(self.labels[key], self.rows)
                row.setData(Qt.ItemDataRole.UserRole, key)
                row.setCheckState(Qt.CheckState.Checked if key in selected
                                  else Qt.CheckState.Unchecked)

    def selection(self):
        return [row.data(Qt.ItemDataRole.UserRole) for row in
                (self.rows.item(i) for i in range(self.rows.count()))
                if row.checkState() == Qt.CheckState.Checked]


class ViewportMenu(QMenu):
    def __init__(self, parent, workspace, binder, commands):
        super().__init__(parent)
        self.workspace = workspace
        self.entries = binder.menu_actions()
        self.labels = {c.id: f"{c.group} / {c.label}" for c in commands if c.id in self.entries}
        self.aboutToShow.connect(self.rebuild)

    def rebuild(self):
        self.clear()
        for key in self.workspace.menu_commands:
            if key in self.entries:
                self.addAction(self.entries[key])
        if self.actions():
            self.addSeparator()
        self.addAction("Customize Menu…", self.customize)

    def customize(self):
        editor = MenuEditor(self.parentWidget(), self.labels, self.workspace.menu_commands)
        if editor.exec():
            self.workspace.menu_commands = editor.selection()
            self.workspace.changed.emit()
        editor.deleteLater()
