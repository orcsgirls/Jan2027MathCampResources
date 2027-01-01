# imports

import copy
import matplotlib.pyplot as plt

# compartment and rate classes  

class Compartment:
    def __init__(self, name, count = 0):
        self.name = name
        self.count = count

class Rate:
    def __init__(self, name, value = 0):
        self.name = name
        self.value = value 

class CompModel:
    def __init__(self, compartments = [], rates = []):
        self.compartments = compartments
        self.rates = rates
    
    def progressTime(self):
        # this is a rather precarious implementation because it's assuming that your arrays are [S, I, R] and [beta, gamma]. but it works.
        # to make it less precarious you could loop through the arrays checking the names of the compartments and rates but i don't feel like doing that
        beta = self.rates[0].value
        gamma = self.rates[1].value
        S = self.compartments[0].count
        I = self.compartments[1].count
        R = self.compartments[2].count
        N = S + I + R
        newS = S - (beta * ((S*I)/N))
        newI = I + (beta * ((S*I)/N)) - (gamma * I)
        newR = R + (gamma * I)
        self.compartments[0].count = newS
        self.compartments[1].count = newI
        self.compartments[2].count = newR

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
               [Rate("beta", 0.02), Rate("gamma", 0.03)])

make_graph(CM, 200)
# add the argument save_path='compartmental.png' to save the graph
