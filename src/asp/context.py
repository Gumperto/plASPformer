from clingo.symbol import Number

class Context:
    """This is just for encoding stuff in Python and making it usable in clingo"""
    def __init__(self, width=10, height=10, start=None, goal=None):
        self.width = width
        self.height = height
        if start is None:
            self.start = (1, self.height - 1 - 2)
        else:
            self.start = start

        if goal is None:
            self.goal = (self.width - 1 - 2, self.height - 1 - 2)
        else:
            self.goal = goal

    # def below(self, y):
    #     return Number(y.number + 1)

    def get_width(self):
        return Number(self.width)

    def get_height(self):
        return Number(self.height)

    def get_start_x(self):
        return Number(self.start[0])

    def get_start_y(self):
        return Number(self.start[1])

    def get_goal_x(self):
        return Number(self.goal[0])

    def get_goal_y(self):
        return Number(self.goal[1])

