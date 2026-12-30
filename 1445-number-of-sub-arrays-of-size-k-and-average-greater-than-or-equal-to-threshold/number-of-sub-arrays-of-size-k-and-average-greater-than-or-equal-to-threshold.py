class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        current_sum = sum(arr[0:k])
        count = 0

        current_avg = current_sum/k
        if current_avg >= threshold:
            count+=1

        for i in range(k, len(arr)):
            current_sum = current_sum - arr[i-k] + arr[i]
            current_avg = current_sum/k

            if current_avg >= threshold:
                count+=1
        return count
        