// Merge sorted arrays (Sorting, Easy)
// https://firecode.io/problems/ts/merge-sorted-arrays?ref=gh

class Solution {
  mergeSorted(arr1: number[], arr2: number[]): number[] {
    const res = [];
    let [i, j] = [0, 0];
    while (i < arr1.length || j < arr2.length) {
      if (i === arr1.length || arr2[j] <= arr1[i]) {
        res.push(arr2[j]);
        j++;
      } else {
        res.push(arr1[i]);
        i++;
      }
    }
    return res;
  }
}

export { Solution };
