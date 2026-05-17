"""
Breadth First Search (BFS) and Depth First Search (DFS)
Foundations of AI - Task Four
"""

from collections import deque
from typing import Dict, List, Optional


class GraphSearch:
    """
    Performs BFS and DFS on a graph to find path from start to goal
    """
    
    def __init__(self, graph: Dict[str, List[str]]):
        """
        Args:
            graph: Adjacency list {node: [neighbors]}
        """
        self.graph = graph
    
    def bfs(self, start: str, goal: str) -> Optional[List[str]]:
        """
        Breadth First Search - explores level by level
        Returns path from start to goal if found
        """
        # Queue stores (current_node, path_so_far)
        queue = deque([(start, [start])])
        visited = set([start])
        
        print(f"\n{'='*50}")
        print(f"BFS SEARCH: {start} → {goal}")
        print(f"{'='*50}")
        
        while queue:
            node, path = queue.popleft()
            print(f"Visiting: {node}, Path: {' → '.join(path)}")
            
            if node == goal:
                print(f"\n✓ Goal reached! Path: {' → '.join(path)}")
                return path
            
            for neighbor in self.graph.get(node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))
        
        print(f"\n✗ No path found from {start} to {goal}")
        return None
    
    def dfs(self, start: str, goal: str) -> Optional[List[str]]:
        """
        Depth First Search - explores deep into one branch first
        Returns path from start to goal if found
        """
        # Stack stores (current_node, path_so_far)
        stack = [(start, [start])]
        visited = set()
        
        print(f"\n{'='*50}")
        print(f"DFS SEARCH: {start} → {goal}")
        print(f"{'='*50}")
        
        while stack:
            node, path = stack.pop()
            
            if node not in visited:
                visited.add(node)
                print(f"Visiting: {node}, Path: {' → '.join(path)}")
                
                if node == goal:
                    print(f"\n✓ Goal reached! Path: {' → '.join(path)}")
                    return path
                
                for neighbor in self.graph.get(node, []):
                    if neighbor not in visited:
                        stack.append((neighbor, path + [neighbor]))
        
        print(f"\n✗ No path found from {start} to {goal}")
        return None


def main():
    """
    Test BFS and DFS on a sample graph
    """
    # Sample graph (adjacency list)
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': ['F'],
        'F': ['G'],
        'G': []
    }
    
    print("\n" + "="*60)
    print("GRAPH SEARCH ALGORITHMS - BFS & DFS")
    print("="*60)
    print("\nGraph representation:")
    for node, neighbors in graph.items():
        print(f"  {node} → {neighbors}")
    
    searcher = GraphSearch(graph)
    
    # BFS from A to G
    bfs_path = searcher.bfs('A', 'G')
    print(f"\nBFS Final Path: {' → '.join(bfs_path) if bfs_path else 'None'}")
    
    # DFS from A to G
    dfs_path = searcher.dfs('A', 'G')
    print(f"\nDFS Final Path: {' → '.join(dfs_path) if dfs_path else 'None'}")
    
    # Second test: Different start/goal
    print("\n" + "="*60)
    print("SECOND TEST: A → E")
    print("="*60)
    
    bfs_path2 = searcher.bfs('A', 'E')
    dfs_path2 = searcher.dfs('A', 'E')
    
    print(f"\nBFS Path A→E: {' → '.join(bfs_path2) if bfs_path2 else 'None'}")
    print(f"DFS Path A→E: {' → '.join(dfs_path2) if dfs_path2 else 'None'}")


if __name__ == "__main__":
    main()