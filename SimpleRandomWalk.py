import numpy as np
import matplotlib.pyplot as plt
import networkx

class SimpleRandomWalk():
    def __init__(self, num_steps, dimension):
        self.num_steps = num_steps
        self.dimension = dimension

    def set_path(self):
        d = self.dimension
        if d == 1:
            step_set = np.array([-1, 0, 1])
            random_steps = np.random.choice(step_set, size=self.num_steps)
            path = np.concatenate([[0], np.cumsum(random_steps)])
            return path

        if d == 2:
            step_set = np.array([(0, 1), (0, -1), (1, 0), (-1, 0),
                                 (1, -1), (1, 1), (-1, 1), (-1, -1)])
            random_steps = np.random.choice(len(step_set), size=self.num_steps)
            path = step_set[random_steps]
            path = np.concatenate([np.array([[0, 0]]), np.cumsum(path, axis=0)])
            return path

        if d == 3:
            step_set = np.array([(1, 0, 0), (1, 1, 0), (0, 1, 0), (-1, 1, 0),
                                 (-1, 0, 0), (-1, -1, 0), (0, -1, 0), (1, -1, 0),
                                 (1, 0, 1), (1, 1, 1), (0, 1, 1), (-1, 1, 1),
                                 (-1, 0, 1), (-1, -1, 1), (0, -1, 1), (1, -1, 1),
                                 (1, 0, -1), (1, 1, -1), (0, 1, -1), (-1, 1, -1),
                                 (-1, 0, -1), (-1, -1, -1), (0, -1, -1), (1, -1, -1)])
            random_steps = np.random.choice(len(step_set), size=self.num_steps)
            path = step_set[random_steps]
            path = np.concatenate([np.array([[0, 0, 0]]), np.cumsum(path, axis=0)])
            return path
        
    def plot_walk(self, path):
        d = self.dimension
        if d == 1:
            plt.figure(figsize=(10, 4))
            plt.plot(path, linewidth=1, color='blue')
            plt.title("One Dimensional Simple Random Walk")
            plt.xlabel("Steps")
            plt.ylabel("Position")
            plt.show()
        
        if d == 2:
            x, y = path[:, 0], path[:, 1]
            plt.figure(figsize=(10, 4))
            plt.plot(x, y, lw=0.5, color='blue')
            plt.title("Two Dimensional Simple Random Walk")
            plt.scatter(x[0], y[0], color='red', label='start')
            plt.scatter(x[-1], y[-1], color='black', label='end')
            plt.xlabel("x")
            plt.ylabel("y")
            plt.legend()
            plt.axis('equal')
            plt.show()

        if d == 3:
            x, y, z = path[:, 0], path[:, 1], path[:, 2]
            plt.figure(figsize=(10, 4))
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

def create_random_walk(num_steps, d):
    rw = SimpleRandomWalk(num_steps, d)
    path = rw.set_path()
    rw.plot_walk(path)
n = 10000

rw1 = create_random_walk(n, 1)
rw2 = create_random_walk(n, 2)
rw3 = create_random_walk(n, 3)
