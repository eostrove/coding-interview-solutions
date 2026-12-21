// Array-Encoded Integer Sum (Math, Easy)
// https://firecode.io/problems/ts/array-encoded-integer-sum?ref=gh

class Solution {
  addToArrayForm(num: number[], k: number): number[] {
    const j = parseInt(num.map((n) => n.toString()).join(""))
    const l = j + k
    return l.toString().split("").map((n) => parseInt(n))
  }
}

export { Solution };
