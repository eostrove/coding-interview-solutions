// Lowest Common Ancestor of a Binary Tree (Graph traversal, Medium)
// https://firecode.io/problems/ts/lowest-common-ancestor-of-a-binary-tree?ref=gh

class Solution {
  lowestCommonAncestor(root: TreeNode | null, p: TreeNode, q: TreeNode): TreeNode | null {
    function dfs(node: TreeNode) {
      if (!node) return null;
      if (node.data === p.data || node.data === q.data) {
        return node
      }
      const left = dfs(node.left);
      const right = dfs(node.right);
      if (left && right) {
        return node
      } else if (left) {
        return left
      } else if (right) {
        return right
      }
      return null;
    }
    return dfs(root)
  }
}

export { Solution };
