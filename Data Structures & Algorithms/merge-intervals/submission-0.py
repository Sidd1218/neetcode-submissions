class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []

        sorted_intervals = sorted(intervals)
        merged_intervals = [sorted_intervals[0]]

        for next_interval in sorted_intervals[1:]:
            current = merged_intervals[-1]

            if current[1] >= next_interval[0]:
                current[1] = max(current[1], next_interval[1])
            else:
                merged_intervals.append(next_interval)

        return merged_intervals