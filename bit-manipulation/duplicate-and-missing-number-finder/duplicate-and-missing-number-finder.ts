// Duplicate and Missing Number Finder (Bit manipulation, Easy)
// https://firecode.io/problems/ts/duplicate-and-missing-number-finder?ref=gh

class Solution {
  findErrorNums(nums: number[]): number[] {
    // use array to store the numbers we've seen
    const seen = new Array<number>(nums.length).fill(0)

    const res = [0, 0]
    for (let num of nums) {
      // we haven't seen this number yet
      if (seen[num-1] == 0) {
        seen[num-1] = num
      // we have seen this number before - it's a duplicate
      } else if (seen[num-1] != 0) {
        res[0] = num
      }
    }
    const missingNum = seen.indexOf(0) + 1
    res[1] = missingNum
    return res
  }
}

export { Solution };
