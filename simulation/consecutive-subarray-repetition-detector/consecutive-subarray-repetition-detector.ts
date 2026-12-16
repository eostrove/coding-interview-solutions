// Consecutive Subarray Repetition Detector (Simulation, Easy)
// https://firecode.io/problems/ts/consecutive-subarray-repetition-detector?ref=gh

class Solution {
  containsPattern(arr: number[], m: number, k: number): boolean {
    for (let i = 0; i < arr.length - m; i++) {
      const pattern = arr.slice(i, i + m).reduce((acc, v) => acc+v)
      let count = 1
      for (let j = i + m; j <= arr.length - m; j += m) {
        const currPattern = arr.slice(j, j + m).reduce((acc, v) => acc+v)
        if (currPattern == pattern) {
          console.log(pattern, currPattern)
          count++
          if (count >= k) {
            return true
          }
        }
      }
    }
    return false
  }
}

// try this out
// arr = [1,1]
//        i
//         j
// p = 41
// c = 1
// cp = 2

export { Solution };
