import random
from PySide6.QtGui import QPainter, QColor, QPen
from PySide6.QtCore import QPointF, Qt


class AnimatedBackground:
    def setup_particles(self, width, height):
        self.particles = []

        for i in range(75):
            self.particles.append([
                random.randint(0, width),
                random.randint(0, height),
                random.randint(1, 4),
                random.choice([-1, 1]),
                random.choice([-1, 1])
            ])

    def animate_particles(self):
        for p in self.particles:
            p[0] += p[3] * p[2]
            p[1] += p[4] * p[2]

            if p[0] < 0 or p[0] > self.width():
                p[3] *= -1

            if p[1] < 0 or p[1] > self.height():
                p[4] *= -1

    def draw_background(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        painter.fillRect(self.rect(), QColor("#050712"))

        for i, p1 in enumerate(self.particles):
            x1, y1 = p1[0], p1[1]

            size = p1[2] + 1

            painter.setBrush(QColor(255, 46, 118, 160))
            painter.setPen(Qt.NoPen)
            painter.drawEllipse(QPointF(x1, y1), size, size)

            pen = QPen(QColor(255, 46, 118, 65))
            pen.setWidth(1)
            painter.setPen(pen)

            for p2 in self.particles[i + 1:]:
                x2, y2 = p2[0], p2[1]

                distance = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5

                if distance < 125:
                    painter.drawLine(QPointF(x1, y1), QPointF(x2, y2))