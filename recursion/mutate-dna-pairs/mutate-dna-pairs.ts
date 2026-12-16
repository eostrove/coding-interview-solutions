// Mutate DNA pairs (Recursion, Easy)
// https://firecode.io/problems/ts/mutate-dna-pairs?ref=gh

class Solution {
  mutateDnaPairs(sequence: string): string {
    if (!sequence.length) return ""
    // use a stack to store all the values
    const stack: string[] = []
    for (let char of sequence) {
      // peek at the end of the stack
      // if end of stack is same as curr
      if (stack.length > 0 && stack[stack.length - 1] == char) {
        stack.push("G")
      }
      stack.push(char)
    }
    return stack.reduce((acc, val) => acc+val)
  }
}

export { Solution };
