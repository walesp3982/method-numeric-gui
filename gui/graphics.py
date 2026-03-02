from matplotlib.figure import Figure

from gui.service import Function, ServiceGraphics


class Graphics:
    def __init__(self, functions: list[Function], lines_x: list[float]):
        self.service = ServiceGraphics(functions, lines_x)

    def graph(self):
        graphics: Figure = self.service.generate_graphics()
        graphics.show()
