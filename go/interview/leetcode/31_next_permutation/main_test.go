package main

import (
	"reflect"
	"testing"
)

func TestNextPermutation(t *testing.T) {
	testCases := []struct {
		input    []int
		expected []int
	}{
		// Edge cases.
		{[]int{}, []int{}},
		{[]int{1}, []int{1}},
		{[]int{1, 1, 1, 1}, []int{1, 1, 1, 1}},
		// Problem input.
		{[]int{1, 2, 3}, []int{1, 3, 2}},
		{[]int{2, 3, 1}, []int{3, 1, 2}},
		{[]int{3, 2, 1}, []int{1, 2, 3}},
		{[]int{1, 1, 5}, []int{1, 5, 1}},
	}
	for _, tc := range testCases {
		nextPermutation(tc.input)
		if !reflect.DeepEqual(tc.expected, tc.input) {
			t.Errorf("expected %v not equal to actual %v", tc.expected, tc.input)
		}
	}
}
