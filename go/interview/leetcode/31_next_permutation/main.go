package main

import "sort"

func nextPermutation(nums []int) {
	if len(nums) <= 1 {
		return
	}
	// Uses the algorithm https://stevenpcurtis.medium.com/leetcode-31-next-permutation-narayana-panditas-algorithm-eb1dcb4686a7
	// Find the point where the numbers start to decrease
	i := len(nums) - 1
	_ = i
	for i > 0 {
		if nums[i] > nums[i-1] {
			break
		}
		i -= 1
	}
	// If we reach the first number in the slice, it means this is the highest permutation, so return the first permutation
	if i == 0 {
		sort.Slice(nums, func(j, k int) bool {
			return nums[j] < nums[k]
		})
		return
	}
	// Swap that number with it's predecessor
	nums[i], nums[i-1] = nums[i-1], nums[i]
	if i == len(nums)-1 {
		return
	}
	// sort all the elements from i onwards ascending.
	sort.Slice(nums[i:], func(j, k int) bool {
		return nums[j] < nums[k]
	})
}
