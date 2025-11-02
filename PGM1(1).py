import numpy as np
import pandas as pd
import itertools
import networkx
import matplotlib.pyplot as plt

data = pd.read_csv('net_data.csv')

vertices = data.columns.values.tolist()
edges = [((u,v),data[u].corr(data[v])) for u,v in itertools.combinations(vertices, 2)]
edges = [(u,v,{'weight': c}) for (u,v),c in edges if c >= 0.3]

G = networkx.Graph()
G.add_edges_from(edges)

networkx.draw(G, with_labels=True, font_weight='bold')
plt.show()


##################### Variable Elimination 


from pgmpy.models import BayesianNetwork
from pgmpy.inference import VariableElimination
values = pd.DataFrame(np.random.randint(low=0, high=2, size=(1000, 5)),
                      columns=['A', 'B', 'C', 'D', 'E'])
model = BayesianNetwork([('A', 'B'), ('C', 'B'), ('C', 'D'), ('B', 'E')])
model.fit(values)
inference = VariableElimination(model)
inference.induced_graph(['C', 'D', 'A', 'B', 'E'])