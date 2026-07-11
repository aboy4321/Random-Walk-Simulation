import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
import itertools

class SimpleRandomWalk():
    def __init__(self, num_steps, dimension):
        self.num_steps = num_steps
        self.dimension = dimension
        self.path = self.set_path()
        self.G = self.initialize_graph()

    def set_path(self):
            d = self.dimension
            
            # Programmatically generate all possible steps including diagonals
            all_combinations = list(itertools.product([-1, 0, 1], repeat=d))
            step_set = np.array([step for step in all_combinations if any(step)])
            
            # Vectorized choice using indices
            random_indices = np.random.choice(len(step_set), size=self.num_steps)
            random_steps = step_set[random_indices]
            
            # Prepend the origin
            origin = np.zeros((1, d), dtype=int)
            path = np.concatenate([origin, np.cumsum(random_steps, axis=0)])
            
            # FIX: Ensure path is always a 2D array, even if d=1
            if d == 1 and path.ndim == 1:
                path = path[:, np.newaxis]
                
            return path            
    def initialize_graph(self):
        d = self.dimension
        path = self.path
        G = nx.Graph()

        nodes = [tuple(pos) for pos in path]

        G.add_nodes_from(nodes)

        G.add_edges_from(zip(nodes[:-1], nodes[1:]))

        return G
               
    def plot_walk(self):
        d = self.dimension
        path = self.path
        
        plt.figure(figsize=(10, 4))
        if d == 1:
            plt.plot(path[:, 0], linewidth=1, color='blue')
            plt.title("One Dimensional Simple Random Walk")
            plt.xlabel("Steps")
            plt.ylabel("Position")
        
        if d == 2:
            x, y = path[:, 0], path[:, 1]
            plt.plot(x, y, lw=0.5, color='blue')
            plt.title("Two Dimensional Simple Random Walk")
            plt.scatter(x[0], y[0], color='red', label='start')
            plt.scatter(x[-1], y[-1], color='black', label='end')
            plt.xlabel("x")
            plt.ylabel("y")
            plt.legend()
            plt.axis('equal')

        if d == 3:
            x, y, z = path[:, 0], path[:, 1], path[:, 2]
            ax = plt.subplot(1, 1, 1, projection='3d')
            ax.set_title("Three Dimensional Simple Random Walk")
            ax.plot(x, y, z, lw= 1.0, color='blue')
            ax.scatter(x[0], y[0], z[0], color='red', label='start')
            ax.scatter(x[-1], y[-1], z[-1], color='black', label='end')
            ax.set_xlabel("x")
            ax.set_ylabel("y")
            ax.set_zlabel("z")
            ax.legend()
            ax.view_init(elev=30, azim=45)

        plt.show()
    def plot_graph(self):
        d = self.dimension
        G = self.G
        plt.figure(figsize=(10, 4))

        if d == 1:
            pos = {node : (node[0], 0) for node in G.nodes()}
            nx.draw(G, pos, node_size=1)
        if d == 2:
            pos = {node : (node[0], node[1]) for node in G.nodes()} 
            nx.draw(G, pos, node_size=1)
            plt.axis('equal')
        plt.show()



def create_random_walk(num_steps, d):
    rw = SimpleRandomWalk(num_steps, d)
    rw.plot_walk()
    if d != 3:
        rw.plot_graph()


n = 100

rw1 = create_random_walk(n, 1)
rw2 = create_random_walk(n, 2)
rw3 = create_random_walk(n, 3)
