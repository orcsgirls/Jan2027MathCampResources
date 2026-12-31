# imports

import copy
import matplotlib.pyplot as plt

# compartment and rate classes  

class Compartment:
    def __init__(self, name, count = 0):
        self.name = name
        self.count = count

class Rate:
    def __init__(self, compFrom, compTo, value = 0):
        self.compFrom = compFrom
        self.compTo = compTo
        self.value = value 

class CompModel:
    def __init__(self, compartments = [], rates = []):
        self.compartments = compartments
        self.rates = rates
    
    def progressTime(self):
        # what should happen every time the simulation progresses by a single time period?
        return # remove this line once you've finished writing the function

# helper function that generates a line graph with matplotlib

def make_graph(model, periods, figsize=(9, 4.5), save_path=None):
    model = copy.deepcopy(model)

    counts = [[c.count for c in model.compartments]]
    for _ in range(periods):
        model.progressTime()
        counts.append([c.count for c in model.compartments])

    fig, ax = plt.subplots(figsize=figsize)

    for i, comp in enumerate(model.compartments):
        series = [row[i] for row in counts]
        ax.plot(range(periods + 1), series, label=comp.name)

    ax.set_xlabel("time period")
    ax.set_ylabel("count")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")

    return fig, ax

CM = CompModel([Compartment("S", 100), Compartment("I", 1), Compartment("R", 0)], 
               [Rate("S", "I", 0), Rate("I", "R", 0)])

make_graph(CM, 200)
# add the argument save_path='compartmental.png' to save the graph
