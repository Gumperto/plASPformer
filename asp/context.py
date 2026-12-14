from clingo.symbol import Number

from files import write_results

class Context:
    """This is just for encoding stuff in Python and making it usable in clingo"""
    def below(self, y):
        return Number(y.number + 1)

def on_model(model):
    write_results(str(model))
