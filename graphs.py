from collections import defaultdict, deque

class Graph:
    """
    An optimized implementation of an unweighted graph using an adjacency list.

    The graph is represented by a dictionary where keys are the vertices
    and values are sets of their adjacent vertices. Using a `defaultdict(set)`
    optimizes the addition of new vertices and edges.
    """

    def __init__(self):
        """
        Initializes the graph.
        The adjacency list uses a defaultdict with sets to store neighbors,
        which allows for O(1) average time complexity for adding edges
        and checking for adjacency, while also preventing duplicate edges.
        """
        self.adj_list = defaultdict(set)

    def add_vertex(self, vertex):
        """
        Adds a vertex to the graph.
        While not strictly necessary (adding an edge will create vertices),
        this method is useful for adding standalone or disconnected vertices.
        Time Complexity: O(1)
        """
        # The defaultdict automatically handles the creation of the vertex key.
        # This line ensures the vertex exists even if it has no edges.
        self.adj_list[vertex]

    def add_edge(self, v1, v2, directed=False):
        """
        Adds an edge between two vertices.
        By default, the graph is undirected, so an edge is added
        from v1 to v2 and from v2 to v1.

        Args:
            v1: The first vertex.
            v2: The second vertex.
            directed (bool): If True, creates a directed edge from v1 to v2.

        Time Complexity: O(1) on average, due to using a set.
        """
        self.adj_list[v1].add(v2)
        if not directed:
            self.adj_list[v2].add(v1)

    def __str__(self):
        """
        Provides a string representation of the graph's adjacency list.
        """
        if not self.adj_list:
            return "Graph is empty."
        
        output = ""
        for vertex, neighbors in self.adj_list.items():
            output += f"{vertex} -> {{{', '.join(map(str, neighbors))}}}\n"
        return output

    def bfs(self, start_node):
        """
        Performs a Breadth-First Search (BFS) traversal starting from a given node.

        BFS explores the graph layer by layer, visiting all neighbors of a node
        before moving on to the next level of neighbors. It's useful for finding
        the shortest path in an unweighted graph.

        Args:
            start_node: The vertex from which to start the traversal.

        Returns:
            A list of vertices in the order they were visited.
            Returns an empty list if the start_node is not in the graph.

        Time Complexity: O(V + E), where V is the number of vertices and E is the number of edges.
        """
        if start_node not in self.adj_list:
            return []

        # Use a deque for an efficient queue (O(1) for append and popleft)
        queue = deque([start_node])
        # Use a set for visited nodes for O(1) lookups
        visited = {start_node}
        traversal_order = []

        while queue:
            current_vertex = queue.popleft()
            traversal_order.append(current_vertex)

            # Visit all unvisited neighbors
            for neighbor in self.adj_list[current_vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        
        return traversal_order

    def dfs(self, start_node):
        """
        Performs an iterative Depth-First Search (DFS) traversal.

        DFS explores as far as possible along each branch before backtracking.
        This iterative version uses a stack to avoid recursion depth limits,
        making it more robust for large graphs.

        Args:
            start_node: The vertex from which to start the traversal.

        Returns:
            A list of vertices in the order they were visited.
            Returns an empty list if the start_node is not in the graph.
            
        Time Complexity: O(V + E), where V is the number of vertices and E is the number of edges.
        """
        if start_node not in self.adj_list:
            return []

        # Use a list as a stack (LIFO)
        stack = [start_node]
        # Use a set for visited nodes for O(1) lookups
        visited = {start_node}
        traversal_order = []

        while stack:
            current_vertex = stack.pop()
            traversal_order.append(current_vertex)

            # Visit all unvisited neighbors
            # Note: We iterate in sorted order for consistent output, but it's not required for correctness.
            for neighbor in sorted(self.adj_list[current_vertex], reverse=True):
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
        
        return traversal_order

# --- Example Usage ---
if __name__ == "__main__":
    # Create a graph representing a small network
    # 
    g = Graph()
    
    # Add vertices and edges
    g.add_edge('A', 'B')
    g.add_edge('A', 'C')
    g.add_edge('B', 'D')
    g.add_edge('B', 'E')
    g.add_edge('C', 'F')
    g.add_edge('E', 'F')
    
    # Add a standalone vertex
    g.add_vertex('G')
    
    print("Graph Adjacency List:")
    print(g)
    
    start_vertex = 'A'
    
    print(f"--- Traversals starting from '{start_vertex}' ---")
    
    # Perform BFS
    bfs_result = g.bfs(start_vertex)
    print(f"BFS Traversal: {' -> '.join(bfs_result)}")
    
    # Perform DFS
    dfs_result = g.dfs(start_vertex)
    print(f"DFS Traversal: {' -> '.join(dfs_result)}")

    print("\n--- Traversing a graph with cycles ---")
    # E-F is already a cycle with A-C-F and A-B-E
    # Let's see how it behaves from a different start node
    start_vertex_cycle = 'E'
    bfs_cycle = g.bfs(start_vertex_cycle)
    dfs_cycle = g.dfs(start_vertex_cycle)
    print(f"BFS from '{start_vertex_cycle}': {' -> '.join(bfs_cycle)}")
    print(f"DFS from '{start_vertex_cycle}': {' -> '.join(dfs_cycle)}")
