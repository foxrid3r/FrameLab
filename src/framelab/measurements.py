"""Interactive distance measurements on decoded video frames."""
from math import dist, isfinite

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QComboBox, QGridLayout, QHBoxLayout, QLabel, QVBoxLayout, QWidget


class FrameMeasurements:
    """Keep the scale for the open video and the latest distance on each frame."""

    def _create_measurement_tab(self):
        self._measurement_mode = None
        self._measurement_start = None
        self._measurement_frame = None
        self._frame_measurements = {}
        self._measurement_scale = None
        self._scale_reference = None
        self._pending_reference = None

        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(12, 8, 12, 8)
        cards = QHBoxLayout()
        layout.addLayout(cards)

        self.known_length_entry = self._entry(width=110)
        self.known_length_entry.setPlaceholderText('e.g. 25.4')
        self.known_length_entry.returnPressed.connect(self._apply_scale)
        self.known_unit_combo = QComboBox()
        self.known_unit_combo.addItems(['µm', 'mm', 'cm', 'm', 'km', 'in', 'ft', 'yd', 'mi'])
        self.known_unit_combo.setCurrentText('mm')
        length_label = QLabel('&Known distance')
        length_label.setBuddy(self.known_length_entry)
        unit_label = QLabel('&Unit')
        unit_label.setBuddy(self.known_unit_combo)

        self.pick_reference_button = self._button(
            'Pick reference', lambda: self._start_measurement('reference'),
            'Pick two endpoints of the known distance in the preview.',
        )
        self.set_scale_button = self._button('Apply scale', self._apply_scale)
        self.reset_scale_button = self._button('Reset scale', self._reset_scale)
        self.measure_distance_button = self._button(
            'Measure distance', lambda: self._start_measurement('distance'),
            'Pick two endpoints to measure a straight-line distance on this frame.',
        )
        self.clear_distance_button = self._button('Clear distance', self._clear_distance)
        self.scale_label = self._label('')
        self.distance_label = self._label('')
        self.measurement_hint = self._label('')

        reference = QGridLayout()
        reference.addWidget(self.pick_reference_button, 0, 0)
        reference.addWidget(self.scale_label, 0, 1, 1, 3)
        reference.addWidget(self.reset_scale_button, 0, 4)
        reference.addWidget(length_label, 1, 0)
        reference.addWidget(self.known_length_entry, 1, 1)
        reference.addWidget(unit_label, 1, 2)
        reference.addWidget(self.known_unit_combo, 1, 3)
        reference.addWidget(self.set_scale_button, 1, 4)
        reference.setColumnStretch(5, 1)
        self._card('Scale reference', cards).addLayout(reference)

        distance = QGridLayout()
        distance.addWidget(self.measure_distance_button, 0, 0)
        distance.addWidget(self.clear_distance_button, 0, 1)
        distance.addWidget(self.distance_label, 1, 0, 1, 2)
        distance.setColumnStretch(2, 1)
        self._card('Frame distance', cards).addLayout(distance)
        layout.addWidget(self.measurement_hint)
        layout.addStretch(1)
        self.notebook.currentChanged.connect(self._measurement_tab_changed)
        self.measurement_tab = panel
        self._sync_measurement_controls()
        return panel

    def _measurement_tab_changed(self, index):
        if self.notebook.widget(index) is not self.measurement_tab:
            self._cancel_measurement()

    def _apply_scale(self):
        if self._pending_reference is None or self.busy or self._measurement_mode is not None:
            return
        try:
            length = float(self.known_length_entry.text().strip())
        except ValueError:
            length = 0
        if not isfinite(length) or length <= 0:
            self._sync_measurement_controls('Enter a positive known distance.')
            return
        scale = length / dist(*self._pending_reference)
        if not isfinite(scale) or scale == 0:
            self._sync_measurement_controls('Enter a known distance within the supported numeric range.')
            return
        self._measurement_scale = (scale, self.known_unit_combo.currentText())
        self._scale_reference = (self.current_frame, self._pending_reference)
        self._pending_reference = None
        self._sync_measurement_controls()
        self.focus_preview()

    def _start_measurement(self, mode):
        if self._frame_bgr is None or self.busy:
            return
        self._measurement_mode = mode
        self._measurement_start = None
        self.video_canvas.setCursor(Qt.CursorShape.CrossCursor)
        self.focus_preview()
        text = 'Click the first endpoint of the known length.' if mode == 'reference' else 'Click the first endpoint of the distance.'
        self._sync_measurement_controls(text)

    def _cancel_measurement(self):
        if self._measurement_mode is None:
            return False
        self._measurement_mode = None
        self._measurement_start = None
        self.video_canvas.unsetCursor()
        self._sync_measurement_controls()
        return True

    def _pick_measurement_point(self, position):
        point = self.video_canvas.frame_point(position)
        if point is None:
            return
        if self._measurement_start is None:
            self._measurement_start = point
            self._sync_measurement_controls('Click the second endpoint. Press Esc to cancel.')
            return
        segment = (self._measurement_start, point)
        pixels = dist(*segment)
        if pixels == 0:
            self._sync_measurement_controls('Choose a different point for the second endpoint.')
            return
        if self._measurement_mode == 'reference':
            self._pending_reference = segment
            self.known_length_entry.clear()
            self._cancel_measurement()
            self.known_length_entry.setFocus()
            return
        self._frame_measurements[self.current_frame] = segment
        self._cancel_measurement()

    def _clear_distance(self):
        self._frame_measurements.pop(self.current_frame, None)
        self._cancel_measurement()
        self._sync_measurement_controls()

    def _reset_scale(self):
        self._measurement_scale = None
        self._scale_reference = None
        self._pending_reference = None
        self._cancel_measurement()
        self._sync_measurement_controls()

    def _reset_measurements(self):
        self._frame_measurements.clear()
        self._measurement_frame = None
        self.known_length_entry.clear()
        self.known_unit_combo.setCurrentText('mm')
        self._reset_scale()

    def _sync_measurement_controls(self, hint=None):
        available = self._frame_bgr is not None and not self.busy
        segment = self._frame_measurements.get(self.current_frame)
        scale = self._measurement_scale
        pending = self._pending_reference
        for widget in (self.known_length_entry, self.known_unit_combo, self.set_scale_button):
            widget.setEnabled(available and pending is not None and self._measurement_mode is None)
        for widget in (self.pick_reference_button, self.measure_distance_button):
            widget.setEnabled(available)
        self.reset_scale_button.setEnabled(available and (scale is not None or pending is not None))
        self.clear_distance_button.setEnabled(available and segment is not None)
        self.scale_label.setText(f'{scale[0]:.6g} {scale[1]} per px' if scale else 'Scale not set')
        result = 'No distance on this frame'
        if segment:
            pixels = dist(*segment)
            result = f'{pixels:.2f} px'
            if scale:
                calibrated = pixels * scale[0]
                if isfinite(calibrated):
                    result = f'{calibrated:.6g} {scale[1]} ({result})'
        self.distance_label.setText(result)
        if hint is None:
            if pending is not None:
                hint = f'Reference spans {dist(*pending):.2f} px. Enter its known distance, choose a unit, and apply the scale.'
            elif self._frame_bgr is None:
                hint = 'Load a video to measure a frame.'
            else:
                hint = 'Use a reference in the same plane as the distance.'
        self.measurement_hint.setText(hint)
        self.video_canvas.update()

    def _measurement_frame_changed(self):
        if self._measurement_frame != self.current_frame:
            self._measurement_frame = self.current_frame
            self._pending_reference = None
            self._cancel_measurement()
            self._sync_measurement_controls()

    def _paint_measurements(self, painter, image_rect):
        painter.save()
        painter.setClipRect(image_rect)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        reference = self._scale_reference
        if self._pending_reference is not None:
            self._paint_measurement_segment(painter, self._pending_reference, '#fbbf24', dashed=True)
        elif reference and reference[0] == self.current_frame:
            self._paint_measurement_segment(painter, reference[1], '#fbbf24', dashed=True)
        segment = self._frame_measurements.get(self.current_frame)
        if segment:
            self._paint_measurement_segment(painter, segment, '#67e8f9')
        if self._measurement_start is not None:
            color = '#fbbf24' if self._measurement_mode == 'reference' else '#67e8f9'
            self._paint_measurement_segment(painter, (self._measurement_start,), color)
        painter.restore()

    def _paint_measurement_segment(self, painter, segment, color, dashed=False):
        points = [self.video_canvas.canvas_point(point) for point in segment]
        painter.setBrush(Qt.BrushStyle.NoBrush)
        if len(points) == 2:
            painter.setPen(QPen(QColor('#101820'), 4))
            painter.drawLine(*points)
            pen = QPen(QColor(color), 2)
            if dashed:
                pen.setStyle(Qt.PenStyle.DashLine)
            painter.setPen(pen)
            painter.drawLine(*points)
        painter.setPen(QPen(QColor('#101820'), 1.5))
        painter.setBrush(QColor(color))
        for point in points:
            painter.drawEllipse(point, 4, 4)
