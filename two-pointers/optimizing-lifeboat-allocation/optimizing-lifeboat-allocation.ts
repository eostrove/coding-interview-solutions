// Optimizing Lifeboat Allocation (Two pointers, Medium)
// https://firecode.io/problems/ts/optimizing-lifeboat-allocation?ref=gh

class Solution {
  numRescueBoats(people: number[], limit: number): number {
    people.sort((a,b) => a - b)
    let boatsRequired = 0
    let [l, r] = [0, people.length - 1];
    while (l <= r) {
      if (people[l] + people[r] <= limit) {
        boatsRequired++;
        l++;
        r--;
      } else {
        boatsRequired++;
        r--;
      }
    }
    return boatsRequired;
  }
}

export { Solution };
