// Recursively find the maximum node of a binary tree (Recursion, Easy)
// https://firecode.io/problems/ts/recursively-find-the-maximum-node-of-a-binary-tree?ref=gh

class Solution {
  maxData(root: TreeNode | null): number {
    const outOfRange = -10001
    function dfs(node: TreeNode): number {
      if (!node) return outOfRange;
      const left = dfs(node.left);
      const right = dfs(node.right);
      return Math.max(left, right, node.data)
    }
    return dfs(root);
  }
}

export { Solution };
