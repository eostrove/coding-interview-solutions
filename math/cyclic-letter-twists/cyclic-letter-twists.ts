// Cyclic Letter Twists (Math, Easy)
// https://firecode.io/problems/ts/cyclic-letter-twists?ref=gh

class Solution {
  stringShift(s: string, shift: number[][]): string {
    const queue = s.split("")
    for (const [direction, distance] of shift) {
      let shiftsRemaining = distance
      while (shiftsRemaining) {
        // shift to the left
        if (direction == 0) {
          const char = queue.shift()
          queue.push(char)
        // shift to the right
        } else {
          const char = queue.pop()
          queue.unshift(char)
        }
        shiftsRemaining--
      }
    }
    return queue.reduce((acc, v) => acc + v)
  }
}

// try it out
// queue = [ a, b, c,]
// shifts = [ [0,1], [1,2] ]

export { Solution };
