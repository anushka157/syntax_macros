#Problem: Top K Frequent Elements
#Description

#Given an integer array nums and an integer k, return the k most frequent elements in the array.

#Uses hash maps and heap / sorting

#Medium difficulty, common in interviews

#Efficient solution: O(n log k) using a heap



from collections import Counter
import heapq

def top_k_frequent(nums, k):
    count = Counter(nums)
    return [item for item, freq in heapq.nlargest(k, count.items(), key=lambda x: x[1])]

# ---------------- Example Usage ----------------
if __name__ == "__main__":
    nums = [1,1,1,2,2,3]
    k = 2
    print("Top K frequent elements:", top_k_frequent(nums, k))
