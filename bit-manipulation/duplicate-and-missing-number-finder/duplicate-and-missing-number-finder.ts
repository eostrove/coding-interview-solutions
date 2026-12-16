// Duplicate and Missing Number Finder (Bit manipulation, Easy)
// https://firecode.io/problems/ts/duplicate-and-missing-number-finder?ref=gh

class Solution {
  findErrorNums(nums: number[]): number[] {
    nums.sort((a, b) => a - b)
    let res = [Infinity, Infinity]
    for (let i = 0; i < nums.length; i++) {
      if (i < 1) {
        if (nums[i] != 1) {
          res[1] = 1
        }
      } else {
        // we found a duplicate
        if (nums[i-1] == nums[i]) {
          res[0] = nums[i]
        // we found a missing value
        } else if (nums[i-1] + 1 < nums[i]) {
          res[1] = nums[i] - 1
        // the last val in nums is not lenght of nums, so it's the missing value
        }
        if (i == nums.length - 1 && nums[i] != nums.length) {
          res[1] = nums.length
        }
      }
    }
    return res
  }
}

// walk through example
// [1,1,2,3]
//      i
// res = [1, inf]

export { Solution };
