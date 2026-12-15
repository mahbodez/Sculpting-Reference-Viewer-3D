"""The text box a slider puts up to have a number typed in.

Double-clicking a slider swaps the bar for a text box.  What matters is that
the box always goes away again and the bar comes back: on Return, on Escape,
when focus moves elsewhere, and when the mouse is pressed somewhere else --
whether or not anything was typed.  A box left behind is a slider that can no
longer be dragged.
"""

from __future__ import annotations

import os

import pytest

QtWidgets = pytest.importorskip("PySide6.QtWidgets")

from PySide6.QtCore import QPoint, Qt  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QLineEdit, QVBoxLayout, QWidget  # noqa: E402

from refview.ui.elements.slider import ValueSlider  # noqa: E402


@pytest.fixture(scope="session")
def app():
    """One offscreen Qt application for the run; see test_film_recorder."""
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    existing = QtWidgets.QApplication.instance()
    yield existing or QtWidgets.QApplication([])


@pytest.fixture
def form(app):
    """A slider, a box that takes focus, and a patch that takes none."""
    window = QWidget()
    layout = QVBoxLayout(window)
    slider = ValueSlider(0.0, 10.0, 5.0)
    other = QLineEdit()
    blank = QWidget()
    blank.setFixedHeight(30)
    for widget in (slider, other, blank):
        layout.addWidget(widget)
    window.show()
    window.activateWindow()
    QTest.qWaitForWindowExposed(window)
    yield window, slider, other, blank
    window.close()
    window.deleteLater()
    app.processEvents()


def _open(app, slider: ValueSlider) -> QLineEdit:
    QTest.mouseDClick(slider, Qt.MouseButton.LeftButton)
    app.processEvents()
    assert slider.is_editing()
    return slider.findChild(QLineEdit)


def test_double_click_opens_the_box(app, form):
    _, slider, _, _ = form
    editor = _open(app, slider)
    assert editor.text() == "5.00"


def test_return_takes_the_number_and_does_not_reopen(app, form):
    _, slider, _, _ = form
    committed = []
    slider.valueCommitted.connect(committed.append)
    editor = _open(app, slider)
    editor.selectAll()
    QTest.keyClicks(editor, "7")
    QTest.keyClick(editor, Qt.Key.Key_Return)
    app.processEvents()
    assert not slider.is_editing()
    assert slider.value() == 7.0
    assert committed[-1] == 7.0
    # The keys go back to the bar.
    assert slider.hasFocus()


def test_return_with_nothing_typed_still_closes(app, form):
    _, slider, _, _ = form
    editor = _open(app, slider)
    QTest.keyClick(editor, Qt.Key.Key_Enter)
    app.processEvents()
    assert not slider.is_editing()
    assert slider.value() == 5.0


def test_escape_closes_and_keeps_the_old_value(app, form):
    _, slider, _, _ = form
    editor = _open(app, slider)
    editor.selectAll()
    QTest.keyClicks(editor, "9")
    QTest.keyClick(editor, Qt.Key.Key_Escape)
    app.processEvents()
    assert not slider.is_editing()
    assert slider.value() == 5.0


def test_focus_leaving_an_untouched_box_closes_it(app, form):
    _, slider, other, _ = form
    _open(app, slider)
    other.setFocus(Qt.FocusReason.MouseFocusReason)
    app.processEvents()
    assert not slider.is_editing()


def test_focus_leaving_takes_what_was_typed(app, form):
    _, slider, other, _ = form
    editor = _open(app, slider)
    editor.selectAll()
    QTest.keyClicks(editor, "3")
    other.setFocus(Qt.FocusReason.MouseFocusReason)
    app.processEvents()
    assert not slider.is_editing()
    assert slider.value() == 3.0


def test_a_click_on_something_that_takes_no_focus_closes_it(app, form):
    _, slider, _, blank = form
    _open(app, slider)
    QTest.mouseClick(blank, Qt.MouseButton.LeftButton)
    app.processEvents()
    assert not slider.is_editing()


def test_the_bar_drags_again_once_the_box_is_gone(app, form):
    _, slider, _, _ = form
    editor = _open(app, slider)
    QTest.keyClick(editor, Qt.Key.Key_Return)
    app.processEvents()
    # One click only: two in quick succession would be a double-click.
    QTest.mouseClick(slider, Qt.MouseButton.LeftButton, pos=QPoint(1, slider.height() // 2))
    app.processEvents()
    assert not slider.is_editing()
    assert slider.value() == pytest.approx(0.0, abs=0.01)
