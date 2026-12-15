"""Captions written inside controls, so that every row of a panel is one width.

A slider draws its own name down the left of its bar (see
:mod:`refview.ui.elements.slider`), which lets it take the whole row instead of
sharing it with a caption column.  Every other control in a form used to keep
that column, so a panel had two left edges -- the sliders and buttons running
the full width, the lists of choices and the number boxes starting wherever
their group's longest caption happened to end, which was somewhere different
in every group.  This module gives the other controls the slider's shape: the
caption written faintly at the left inside the control, the value at the
right, and the control the full width of the row.

How the caption gets inside depends on what the control draws for itself:

* a list of choices is drawn here entirely -- its frame and arrow by the
  style, the caption and the current choice on top -- because the style would
  otherwise write the choice where the caption goes;
* a box that is typed into -- a line edit, a number box, an editable list --
  keeps a margin at the left of its text, and the caption is written into it
  once the box has drawn itself;
* a control drawn by the application itself (a swatch) is asked to carry the
  caption with ``set_caption``, as a slider is;
* anything else that lays out its contents -- a point's three boxes, a row of
  buttons, a read-out -- gets a left contents margin, and the caption is
  written into that.

What none of those fits (a plain ``QSlider`` draws its groove across the whole
widget, margins or not) keeps its caption beside it.
"""

from __future__ import annotations

from PySide6.QtCore import QEvent, QObject, QRect, Qt
from PySide6.QtGui import QIcon, QPainter
from PySide6.QtWidgets import (
    QAbstractSlider,
    QAbstractSpinBox,
    QComboBox,
    QLabel,
    QLineEdit,
    QStyle,
    QStyleOptionComboBox,
    QStylePainter,
    QWidget,
)

from . import palette
from .naming import CAPTION_PROPERTY

#: Where a caption starts, in from the left edge of its row.  The slider's own
#: inset, so that every caption in a panel starts at one x.
INSET = 6

#: The space kept between a caption and the value beside it.
GAP = 8

#: Narrower than this a caption is not worth drawing; the tooltip still has it.
_LEAST = 12

#: The dynamic property a caption written inside a control is kept on.
_INSIDE = "refview_inside_caption"

#: How the caption gets into a control; see the module docstring.
_COMBO, _TYPED, _MARGIN = "combo", "typed", "margin"
_KIND = "refview_inside_kind"


def inside_caption(widget: QWidget) -> str:
    """The caption written inside ``widget``, or ``""`` if it has none."""
    asked = getattr(widget, "caption", None)
    if callable(asked) and hasattr(widget, "set_caption"):
        return str(asked() or "")
    found = widget.property(_INSIDE)
    return found if isinstance(found, str) else ""


def can_carry(widget: QWidget) -> bool:
    """Whether :func:`caption_inside` can write a caption inside ``widget``."""
    if hasattr(widget, "set_caption"):
        return True
    if isinstance(widget, QAbstractSlider):
        return False
    return isinstance(widget, (QComboBox, QAbstractSpinBox, QLineEdit, QLabel)) or (
        widget.layout() is not None
    )


def caption_inside(widget: QWidget, text: str) -> bool:
    """Write ``text`` inside ``widget``'s left; whether it could be.

    Safe to call again with the same widget, as a control moved from one
    custom panel to another is.
    """
    text = text.strip()
    if not text or not can_carry(widget):
        return False
    widget.setProperty(CAPTION_PROPERTY, text)
    if not widget.toolTip():
        widget.setToolTip(text)
    if hasattr(widget, "set_caption"):
        widget.set_caption(text)
        return True
    widget.setProperty(_INSIDE, text)
    if isinstance(widget, QComboBox) and not widget.isEditable():
        _watch(widget, _COMBO)
        widget.update()
        return True
    editor = _editor_of(widget)
    if editor is not None:
        _watch(editor, _TYPED)
        editor.setProperty(_INSIDE, text)
        if isinstance(widget, QAbstractSpinBox):
            widget.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        else:
            editor.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        _fit(editor)
        return True
    if isinstance(widget, QLabel):
        # A read-out's value goes to the right, as every other value does.
        widget.setAlignment(
            Qt.AlignmentFlag.AlignRight | (widget.alignment() & Qt.AlignmentFlag.AlignVertical_Mask)
        )
    _watch(widget, _MARGIN)
    for neighbour in _margin_neighbours(widget):
        _fit(neighbour)
    return True


def _margin_neighbours(widget: QWidget) -> list[QWidget]:
    """The captioned-by-margin controls sharing ``widget``'s group, itself included.

    These are the controls with something of their own at their left edge --
    a point's first box, the first of a row of buttons -- so their captions are
    given one width across the group, and what follows each caption starts at
    one x, as it did when the captions were a column.
    """
    parent = widget.parentWidget()
    if parent is None:
        return [widget]
    return [
        child
        for child in parent.findChildren(QWidget, options=Qt.FindChildOption.FindDirectChildrenOnly)
        if child.property(_KIND) == _MARGIN
    ] or [widget]


def _editor_of(widget: QWidget) -> QLineEdit | None:
    """The line edit a typed-into control keeps its text in."""
    if isinstance(widget, QLineEdit):
        return widget
    if isinstance(widget, QAbstractSpinBox):
        return widget.findChild(QLineEdit)
    if isinstance(widget, QComboBox):
        return widget.lineEdit()
    return None


def _caption_width(widget: QWidget) -> int:
    text = widget.property(_INSIDE) or ""
    return widget.fontMetrics().horizontalAdvance(text) if text else 0


def _fit(widget: QWidget) -> None:
    """Make room at the left for the caption, at the widget's current font."""
    caption = _caption_width(widget)
    if widget.property(_KIND) == _MARGIN and not isinstance(widget, QLabel):
        caption = max(
            _caption_width(other)
            for other in _margin_neighbours(widget)
            if not isinstance(other, QLabel)
        )
    room = _inset_for(widget) + caption + GAP
    if widget.property(_KIND) == _TYPED:
        margins = widget.textMargins()
        if margins.left() != room:
            widget.setTextMargins(room, margins.top(), margins.right(), margins.bottom())
    else:
        margins = widget.contentsMargins()
        if margins.left() != room:
            widget.setContentsMargins(room, margins.top(), margins.right(), margins.bottom())


def _inset_for(widget: QWidget) -> int:
    """How far in from the widget's own left the caption starts.

    The row starts at the widget's parent's left for most controls, but the
    line edit in a number box sits a frame's width inside the box: it is moved
    back by that much so that its caption starts at :data:`INSET` like the rest.
    """
    if widget.property(_KIND) != _TYPED:
        return INSET
    outer = widget.parentWidget()
    if outer is None or not isinstance(outer, (QAbstractSpinBox, QComboBox)):
        return INSET
    return max(INSET - widget.x(), 2)


def _watch(widget: QWidget, kind: str) -> None:
    widget.setProperty(_KIND, kind)
    widget.installEventFilter(_writer())


class _Writer(QObject):
    """Writes the captions in, as each captioned control paints."""

    def eventFilter(self, watched, event) -> bool:  # noqa: N802 - Qt contract
        kind = watched.property(_KIND)
        if kind is None:
            return False
        happened = event.type()
        if happened in (QEvent.Type.FontChange, QEvent.Type.StyleChange, QEvent.Type.Polish):
            if kind != _COMBO:
                _fit(watched)
            return False
        if happened == QEvent.Type.Move and kind == _TYPED:
            _fit(watched)
            return False
        if happened != QEvent.Type.Paint:
            return False
        if kind == _COMBO:
            _paint_combo(watched)
            return True
        if kind == _TYPED:
            # The box first, then the caption over the margin it left.
            type(watched).paintEvent(watched, event)
            _paint_caption(watched, _inset_for(watched))
            return True
        _paint_caption(watched, INSET)
        return False


_THE_WRITER: _Writer | None = None


def _writer() -> _Writer:
    global _THE_WRITER  # noqa: PLW0603 - one filter for the whole application
    if _THE_WRITER is None:
        _THE_WRITER = _Writer()
    return _THE_WRITER


def _ink(widget: QWidget, soft: bool):
    if not widget.isEnabled():
        return palette.INK_DIM
    return palette.INK_SOFT if soft else palette.INK


def _paint_caption(widget: QWidget, left: int) -> None:
    """The caption, in the room kept for it at the widget's left."""
    text = widget.property(_INSIDE) or ""
    room = _caption_width(widget)
    if not text or room < _LEAST:
        return
    painter = QPainter(widget)
    painter.setFont(widget.font())
    painter.setPen(_ink(widget, soft=True))
    metrics = painter.fontMetrics()
    # Centred on the first line, which for a one-line control is the middle
    # and for a read-out that wraps is beside the line it names.
    line = min(widget.height(), max(metrics.height() + 4, 20))
    painter.drawText(
        QRect(left, 0, room, line),
        int(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter),
        metrics.elidedText(text, Qt.TextElideMode.ElideRight, room),
    )
    painter.end()


def _paint_combo(combo: QComboBox) -> None:
    """A list of choices with its caption at the left and its choice at the right."""
    option = QStyleOptionComboBox()
    combo.initStyleOption(option)
    choice, icon = option.currentText, option.currentIcon
    option.currentText = ""
    option.currentIcon = QIcon()
    painter = QStylePainter(combo)
    painter.drawComplexControl(QStyle.ComplexControl.CC_ComboBox, option)
    field = combo.style().subControlRect(
        QStyle.ComplexControl.CC_ComboBox,
        option,
        QStyle.SubControl.SC_ComboBoxEditField,
        combo,
    )
    painter.setFont(combo.font())
    metrics = painter.fontMetrics()
    left = INSET
    right = field.right() - 2
    span = max(right - left, 0)
    caption = combo.property(_INSIDE) or ""
    want_caption = metrics.horizontalAdvance(caption)
    want_choice = metrics.horizontalAdvance(choice)
    icon_room = 0
    if not icon.isNull():
        icon_room = option.iconSize.width() + 4
    if want_caption + GAP + want_choice + icon_room <= span:
        caption_room = want_caption
    else:
        # Not room for both: the choice is what the control is for, but the
        # caption keeps up to two fifths so the row still says what it sets.
        caption_room = min(want_caption, int(span * 0.4))
        if caption_room < _LEAST:
            caption_room = 0
    choice_room = max(span - icon_room - (caption_room + GAP if caption_room else 0), 0)
    top, height = field.top(), field.height()

    shown = metrics.elidedText(choice, Qt.TextElideMode.ElideRight, choice_room)
    painter.setPen(_ink(combo, soft=False))
    painter.drawText(
        QRect(right - choice_room, top, choice_room, height),
        int(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter),
        shown,
    )
    if icon_room:
        used = metrics.horizontalAdvance(shown)
        size = option.iconSize
        mode = QIcon.Mode.Normal if combo.isEnabled() else QIcon.Mode.Disabled
        pixmap = icon.pixmap(size, combo.devicePixelRatioF(), mode)
        x = right - used - icon_room
        painter.drawPixmap(x, top + (height - size.height()) // 2, pixmap)
    if caption_room:
        painter.setPen(_ink(combo, soft=True))
        painter.drawText(
            QRect(left, top, caption_room, height),
            int(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter),
            metrics.elidedText(caption, Qt.TextElideMode.ElideRight, caption_room),
        )
    painter.end()
