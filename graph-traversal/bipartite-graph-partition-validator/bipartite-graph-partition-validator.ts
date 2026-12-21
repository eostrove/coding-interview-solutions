// Bipartite Graph Partition Validator (Graph traversal, Medium)
// https://firecode.io/problems/ts/bipartite-graph-partition-validator?ref=gh

class Solution {
  isBipartite(graph: number[][]): boolean {
    if (!graph.length) {
      return true
    }
    // bfs
    // store seen nodes in a set
    const setMap: Map<number, string> = new Map();
    function bfs(node: number, color: "red" | "blue") {
      setMap.set(node, color)
      const neighbors = graph[node];
      const neighborColor = color === "red" ? "blue" : "red"
      for (const neighbor of neighbors) {
        if (!setMap.has(neighbor)) {
          bfs(neighbor, neighborColor);
        } else if (setMap.get(neighbor) === color) {
          return false;
        }
      }
      return true
    }
    return bfs(0, "red")
  }
}

export { Solution };
