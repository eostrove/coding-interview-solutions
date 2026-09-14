# Stacked Function Execution Timer (Array, Medium)
# https://firecode.io/problems/py/stacked-function-execution-timer?ref=gh
# Solved 2026-09-14

from typing import List

class Solution:
    def exclusive_time(self, n: int, logs: List[str]) -> List[int]:
        times = [0] * n
        stack = []
        prev_time = 0
        
        for log in logs:
            fxn_id_str, event, time_str = log.split(":")
            fxn_id = int(fxn_id_str)
            time = int(time_str)
            if event == "start":
                if stack:
                    times[stack[-1]] += time - prev_time
                stack.append(fxn_id)
                prev_time = time
            else:
                times[stack.pop()] += time - prev_time + 1
                prev_time = time + 1
        return times
