#!/bin/python

import typing as t

# Problem 14: Longest Common Prefix
# Source: https://leetcode.com/problems/longest-common-prefix/
def longestCommonPrefix(strs: list[str]) -> str:
    # Naive approach: O(n*m), n = len(strs), m = len(min(strs))
    if len(strs) == 0:
        return ""

    def check(strs: list[str], i: int, prev: str) -> bool:
        for s in strs:
            if i >= len(s): 
                return False
            if s[i] != prev:
                return False
        return True

    i = 0
    while True:
        if i >= len(strs[0]):
            break
        prev = strs[0][i]
        if not self.check(strs, i, prev):
            break
        i += 1
    return strs[0][:i]

# Problem 25: Reverse Nodes in k-Group
# Source: https://leetcode.com/problems/reverse-nodes-in-k-group/
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def advance(head: ListNode, k: int) -> ListNode: 
    # Returns the k-th element in the list starting at head or None if the list has less than k elements.
    while head != None and k > 1:
        head = head.next
        k -= 1
    if k == 1 and head != None:
        return head
    return None

def reverse(first: ListNode, last:ListNode) -> (ListNode, ListNode):
    # Reverses a list between first and last 
    # !!! Assumes there is a link between first and last.
    # !!! Assumes first and last are not None.
    # ¡¡¡ Assumes first and last are not identical. 
    # first -> second -> last -> third (might be None)
    # Returns a pointer to the first element and the last one in the reversed list.
    prev = None
    cur = first
    while cur != last:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return (last, first)

def reverse_k_group(head: ListNode, k: int) -> ListNode:
    if head == None:
        return head
    if k <= 1: 
        return head
    last = advance(head, k)
    if last == None:
        return head
    (head, last) = reverse(head, last)
    while last.next != None:
        (first, last) = (last.next, advance(last.next, k))
        if last == None:
            return head
        (new_first, new_last) = reverse(first, last)
        last.next = new_first
        last = new_last
    return head 

def reverse_k_group_2(head: ListNode, k: int) -> ListNode:
    if not head:
        return None

    tail = head

    for _ in range(k):
        if not tail:
            return head
        tail = tail.next

    def reverse(cur, end):
        prev = None

        while cur != end:
            next = cur.next
            cur.next = prev
            prev = cur
            cur = next

        return prev      

    new_head = reverse(head, tail)
    head.next = reverse_k_group(tail, k)

    return new_head 

# Problem 23: Merge K Sorted Lists
# See: https://leetcode.com/problems/merge-k-sorted-lists/
def merge_k_lists(lists: list[ListNode]) -> ListNode:
    out = None
    for l in lists:
        out = merge_2_lists(out, l)
    return out

def merge_2_lists(l1: ListNode, l2: ListNode) -> ListNode:
    if l1 == None and l2 == None:
        return None
    if l1 == None and l2 != None:
        return l2
    if l1 != None and l2 == None:
        return l1
    new_head = ListNode(-1, None) # Fake first node
    prev = new_head
    while l1 != None and l2 != None:
        if l1.val < l2.val:
            cur = l1
            l1 = l1.next
            cur.next = None
            prev.next = cur
            prev = cur
        elif l1.val > l2.val:
            cur = l2
            l2 = l2.next
            cur.next = None
            prev.next = cur
            prev = cur
        else:
            cur1 = l1 
            cur2 = l2 
            l1 = l1.next
            l2 = l2.next
            prev.next = cur1
            cur1.next = cur2
            cur2.next = None
            prev = cur2
    if l1 != None:
        prev.next = l1
    if l2 != None:
        prev.next = l2
    return new_head.next # Ignore fake first node.


# Problem 36: Valid Sudoku
# Source: https://leetcode.com/problems/valid-sudoku/description/

def is_valid_sudoku(board: list[list[str]]) -> bool:
    for i in range(9):
        if not check(line(board, i)):
            return False
        if not check(column(board, i)):
            return False
    for i in range(3):
        for j in range(3):
            if not check(square(board, i, j)):
                return False
    return True

def line(board: list[list[str]], i: int) -> t.Iterator[str]:
    for j in range(9):
        yield board[i][j]

def column(board: list[list[str]], j: int) -> t.Iterator[str]:
    for i in range(9):
        yield board[i][j]

def square(board: list[list[str]], i: int, j: int) -> t.Iterator[str]:
    for l in range(i*3, (i+1)*3):
        for c in range(j*3, (j+1)*3):
            yield board[l][c]

def check(values: t.Iterator[str]) -> bool:
    mask = 0;
    for value in values:
        if value == ".":
            continue
        ivalue = int(value)
        if mask & (1 << ivalue): 
            return False
        mask += 1 << ivalue
    return True

# Problem 18: 4Sum
# Source: https://leetcode.com/problems/4sum/description/  
def four_sum(nums: list[int], target: int) -> list[list[int]]:
    # O(n^2) time complexity, O(n^2) space complexity.
    # Build a map: keys are sums for all distinct pairs in nums
    nums.sort()
    sums = {} 
    n = len(nums)
    for i in range(n-1):
        for j in range(i+1, n):
            s = nums[i] + nums[j]
            if not(s in sums):
                sums[s] = []
            sums[s].append((i, j))
    # Build pairs of distinct values in nums, and check if we have cached another pair of different values for the diff.
    out = set()
    for i in range(n-3):
        for j in range(i+1, n-2):
            diff = target - nums[i] - nums[j]
            if not(diff in sums):
                continue
            for (k, l) in sums[diff]:
                if j < k and k < l: # Distinct indices.
                    out.add((nums[i], nums[j], nums[k], nums[l]))
    return [list(l) for l in out] 

def four_sum2(nums: list[int], target: int) -> list[list[int]]:
    # Space complexity O(n^3)
    n = len(nums)
    nums.sort() # O(n^2)
    out = []
    for i in range(n-3):
        for j in range(i+1, n-2):
            diff = target - nums[i] - nums[j]
            k, l = j+1, n-1
            while k < l:
                partial = nums[k] + nums[l] 
                if partial < diff:
                    k += 1
                elif partial > diff:
                    l -= 1
                else:
                    out.append([nums[i], nums[j], nums[k], nums[l]])
                    k +=1
                    l -= 1
    return out

# Problem 30: Substring with Concatenation of all Words
# See: https://leetcode.com/problems/substring-with-concatenation-of-all-words/
# Note: words can contain duplicates!
def find_substring(s: str, words: list[str]) -> list[int]:
    words_len = sum([len(w) for w in words])
    i = 0
    out = []
    while i < len(s) - words_len: 
        if not is_permutation_v2(words, s, i):
            i += 1
            continue
        out.append(i)
        i += 1
    return out

def is_permutation(words: list[str], s: str, i: int) -> bool:
    words = words[:] # Make a copy in order to modify it!
    while len(words) != 0:
        found_word_idx: int = -1
        for j, word in enumerate(words):
            if s.startswith(word, i):
                found_word_idx = j
                break
        if found_word_idx != -1:
            i += len(words[found_word_idx])
            del words[found_word_idx]
        else:
            return False
    return True

def is_permutation_v2(words: list[str], s: str, i: int) -> bool:
    # Idea: find and "remove" words from the trie in s at index i until the trie is empty.
    words_map = set()

    while len(words_map) != len(words):
        found = None
        for j, word in enumerate(words):
            if s.startswith(word, i):
                if j in words_map:
                    continue
                else:
                    found = j
                    break
        if found is not None:
            i += len(words[found])
            words_map.add(found)
        else:
            return False
    return True

# Problem 29: divide two integers
# Source: https://leetcode.com/problems/divide-two-integers/description/
def divide(dividend: int, divisor: int) -> int:
    if divisor == 0:
        exit(1)
    # divident / divisor = quotient, remainder 
    quotient = 0
    while abs(dividend) >= abs(divisor):
        if (dividend < 0 and divisor > 0) or (dividend > 0 and divisor < 0):
            dividend += divisor
            quotient -= 1
        else:
            dividend -= divisor
            quotient += 1
    return quotient

# Problem 30: Substring with concatenation of all words.
# Source: https://leetcode.com/problems/substring-with-concatenation-of-all-words/
def find_substring(s: str, words: list[str]) -> list[int]:
    words_len = sum([len(w) for w in words])
    i = 0
    out = []
    while i < len(s): 
        if not is_permutation_v2(words, s, i):
            i += 1
            continue
        out.append(i)
        i += 1
    return out

def is_permutation(words: list[str], s: str, i: int) -> bool:
    words = words[:] # Make a copy in order to modify it!
    while len(words) != 0:
        found_word_idx: int = -1
        for j, word in enumerate(words):
            if s.startswith(word, i):
                found_word_idx = j
                break
        if found_word_idx != -1:
            i += len(words[found_word_idx])
            del words[found_word_idx]
        else:
            return False
    return True

def is_permutation_v2(words: list[str], s: str, i: int) -> bool:
    # Idea: find and "remove" words from the trie in s at index i until the trie is empty.
    words_map = {}

    while len(words_map) != len(words):
        found = None
        for j, word in enumerate(words):
            if s.startswith(word, i):
                if (j, word) in words_map:
                    continue
                else:
                    found = (j, word)
                    break
        if found:
            words_map[(j, word)] = True
            i += len(word)
        else:
            return False
    return Truede

# Problem 32: Longest Valid Parantheses
# Source: https://leetcode.com/problems/longest-valid-parentheses/
def valid_longest_parantheses(s: str) -> int: 
    if len(s) == 0:
        return 0
    stack = [] # Keeps track of the indices of open parantheses.
    max_len = 0
    last = {-1: 0} # last_idx -> last_len
    for i, c in enumerate(s):
        if c == '(':
            stack.append(i)
        elif c == ')':
            if len(stack) == 0: # no current open parens.
                continue
            j = stack.pop()
            if j-1 in last:
                last[i] = last[j-1] + i-j+1
            else:
                last[i] = i-j+1
        else:
            continue
    return max(last.values())

# Problem 38: Count and Say
# See: https://leetcode.com/problems/count-and-say/description/

def count_and_say(n: int) -> str:
    out = "1"
    for i in range(2, n+1):
        out = run_len_enc(out)
    return out


def run_len_enc(n: str) -> str:
    out = ""
    last = n[0]
    last_count = 1
    for i in range(1, len(n)):
        if n[i] == last:
            last_count += 1
        else:
            out += str(last_count) + last
            last = n[i]
            last_count = 1
    out += str(last_count) + last
    return out

# let count_and_say n =
#    let rec consume y = function
#    | [] -> (0, [])
#    | x::xs as all -> 
#        if y == x then 
#            let subcount, rest = consume y, xs
#            in (1 + subcount, rest)
#        else (0, all)
#    in let rec run_len_enc = function
#    | [] -> ""
#    | head::_ as all -> 
#        let count, rest = consume head all
#        in count + head + run_len_enc rest
#    in run_len_enc (n-1)