# Key patterns

The moves that solve families of problems. Each problem in `problems/` names one. Recognizing
when to reach for a pattern is the skill, so each entry leads with its cue.

Fill in "Your words" once a pattern lands, in a sentence of your own. Until then the entry is a
map of what's coming. Taught patterns become recall cards in the learning loop.

## Hash map
- When: you'd search back through what you've already seen, once per item; "find a pair", "seen before", "duplicate", "count how many"
- Idea: remember each item in a dict (or set) as you go, so each check is an O(1) lookup instead of an O(n) scan; trade O(n) space for O(n) time
- Examples: two-sum, valid-anagram, contains-duplicate, group-anagrams, top-k-frequent-elements, longest-consecutive-sequence
- Your words: dictionaries look up by value in O(1), while a list makes you cycle through it to match a value, which is linear (Dec 1 drive, on Two Sum)
- Taught: 2026-12-01

## Two pointers
- When: the input is sorted (or can be), and you need a pair or need to shrink from both ends
- Examples: valid-palindrome, 3sum, container-with-most-water

## Sliding window
- When: the answer is a contiguous run (substring or subarray) that grows and shrinks as you scan
- Examples: best-time-to-buy-and-sell-stock, longest-substring-without-repeating-characters, longest-repeating-character-replacement, minimum-window-substring

## Stack
- When: things open and close in nested order, or you need the most recent unmatched item
- Examples: valid-parentheses, min-stack

## Monotonic stack
- When: for each item you need the next greater or smaller item
- Examples: daily-temperatures

## Binary search
- When: the data is sorted, or the answer is a number you can test with yes or no (search on the answer)
- Examples: search-in-rotated-sorted-array, koko-eating-bananas

## Prefix and suffix products
- When: each position needs a summary of everything to its left and right
- Examples: product-of-array-except-self

## Linked list pointers
- When: you rewire nodes in place, or walk two lists at once
- Examples: reverse-linked-list, merge-two-sorted-lists

## Tree traversal
- When: the input is a tree; depth-first for paths and recursion, breadth-first for levels
- Examples: invert-binary-tree, binary-tree-level-order-traversal, validate-binary-search-tree, lowest-common-ancestor-of-a-binary-search-tree, kth-smallest-element-in-a-bst, serialize-and-deserialize-binary-tree

## Graph search
- When: things connect to other things (grids, dependencies, networks); BFS for shortest steps, DFS to explore, topological sort for order
- Examples: number-of-islands, clone-graph, rotting-oranges, course-schedule, course-schedule-ii, pacific-atlantic-water-flow, word-ladder, network-delay-time

## Heap
- When: you need the k largest or smallest, or the next smallest item over and over
- Examples: kth-largest-element-in-an-array, k-closest-points-to-origin, merge-k-sorted-lists, task-scheduler

## Intervals
- When: the input is ranges with starts and ends that may overlap
- Examples: merge-intervals, insert-interval, non-overlapping-intervals

## Class design
- When: you're asked to build a data structure with fixed-time operations
- Examples: lru-cache, time-based-key-value-store

## Dynamic programming
- When: the answer for n is built from answers for smaller n, and plain recursion repeats work
- Examples: climbing-stairs, house-robber, coin-change, longest-increasing-subsequence, word-break, unique-paths, longest-common-subsequence

## Backtracking
- When: you must list every combination, permutation or path that fits a rule
- Examples: subsets, combination-sum, permutations, word-search
