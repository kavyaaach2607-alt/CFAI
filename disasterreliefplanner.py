from dataclasses import dataclass
from typing import Dict
from collections import deque
import heapq
import random

# -------------------- CO1 --------------------

@dataclass
class State:
    location: str
    supplies_left: int

Graph = Dict[str, Dict[str, int]]

# -------------------- CO2 --------------------

class SearchAlgorithms:

    @staticmethod
    def bfs(graph: Graph, start: str, goal: str):
        queue = deque([(start, [start])])
        visited = set()

        while queue:
            node, path = queue.popleft()
            if node == goal:
                return path
            visited.add(node)

            for n in graph[node]:
                if n not in visited:
                    queue.append((n, path + [n]))

    @staticmethod
    def dfs(graph: Graph, start: str, goal: str):
        stack = [(start, [start])]
        visited = set()

        while stack:
            node, path = stack.pop()
            if node == goal:
                return path
            visited.add(node)

            for n in graph[node]:
                if n not in visited:
                    stack.append((n, path + [n]))

    @staticmethod
    def ucs(graph: Graph, start: str, goal: str):
        pq = [(0, start, [start])]
        visited = set()

        while pq:
            cost, node, path = heapq.heappop(pq)
            if node == goal:
                return path, cost
            if node in visited:
                continue
            visited.add(node)

            for n, c in graph[node].items():
                heapq.heappush(pq, (cost + c, n, path + [n]))

    @staticmethod
    def a_star(graph: Graph, start: str, goal: str, heuristic):
        pq = [(heuristic(start), 0, start, [start])]
        closed = set()

        while pq:
            f, g, node, path = heapq.heappop(pq)
            if node == goal:
                return path, g

            closed.add(node)
            for n, cost in graph[node].items():
                if n not in closed:
                    heapq.heappush(
                        pq,
                        (g + cost + heuristic(n), g + cost, n, path + [n])
                    )

# -------------------- CO3 --------------------

class ResourceCSP:

    def __init__(self, demands: Dict[str, int], total_supply: int):
        self.demands = demands
        self.total_supply = total_supply
        self.assignment = {}

    def backtracking(self, zones, idx=0):
        if idx == len(zones):
            return True

        zone = zones[idx]
        for supply in range(self.demands[zone], self.total_supply + 1):
            if self.is_valid(supply):
                self.assignment[zone] = supply
                if self.backtracking(zones, idx + 1):
                    return True
                del self.assignment[zone]
        return False

    def is_valid(self, supply):
        return sum(self.assignment.values()) + supply <= self.total_supply

# -------------------- CO4 --------------------

class ReliefGame:

    def minimax(self, depth, maximizing):
        if depth == 0:
            return random.randint(1, 10)

        values = [self.minimax(depth - 1, not maximizing) for _ in range(2)]
        return max(values) if maximizing else min(values)

# -------------------- CO5 --------------------

class BayesianNetwork:

    def __init__(self):
        self.P_rain = 0.3
        self.P_flood_rain = 0.8
        self.P_flood_no_rain = 0.1

    def flood_probability(self):
        return (
            self.P_flood_rain * self.P_rain +
            self.P_flood_no_rain * (1 - self.P_rain)
        )

# -------------------- CO6 --------------------

class DisasterReliefPlanner:

    def __init__(self):
        self.graph = {
            "HQ": {"A": 2, "B": 5},
            "A": {"C": 4},
            "B": {"C": 1},
            "C": {}
        }

    def heuristic(self, node):
        return {"HQ": 5, "A": 3, "B": 2, "C": 0}[node]

    def run(self):
        print("A* Search:")
        path, cost = SearchAlgorithms.a_star(
            self.graph, "HQ", "C", self.heuristic
        )
        print("Route:", path, "Cost:", cost)

        print("\nCSP Allocation:")
        csp = ResourceCSP({"Zone1": 3, "Zone2": 4}, 10)
        csp.backtracking(list(csp.demands.keys()))
        print("Allocation:", csp.assignment)

        print("\nMinimax Priority:")
        game = ReliefGame()
        print("Score:", game.minimax(3, True))

        print("\nBayesian Flood Probability:")
        bn = BayesianNetwork()
        print("Probability:", round(bn.flood_probability(), 3))


# -------------------- MAIN --------------------

if __name__ == "__main__":
    DisasterReliefPlanner().run()