# Advanced Coding — Phase 1: Canonical specifications for remaining 106 problems

**Scope:** Advanced Coding warm-up indices 39–144 (106 problems). Indices are zero-based and refer to `CODING_WARMUPS`, not the key order of `CODING_PROBLEM_DETAILS`.

**Purpose:** Freeze a language-neutral contract before generating C, C++, Java and Python adapters. The C++ signatures below are proposed canonical APIs; language-specific signatures and drivers must be generated from these records, not independently guessed.

**Important implementation constraints**
- The first 39 warm-ups are indices 0–38 and correspond to the existing typed adapter map. This was verified against the warm-up list: index 0 is Palindrome Check and index 38 is Median of Two Sorted Arrays.
- These 106 contracts are an analysis baseline, not yet compiler-verified implementations. Where the current prompt's I/O description is incomplete or non-standard, the output policy below makes the intended contract explicit; confirm it against all examples before enabling the runner.
- Design problems use operation-based class APIs, not a fake single method. Linked-list/tree/graph problems require shared node definitions and ownership rules in all four languages. C needs explicit structs and allocation/free policy.
- Output normalization must be deterministic: booleans as lowercase `true/false` unless the problem explicitly specifies `YES/NO`; arrays use space-separated values or the per-problem line format below; strings are emitted without debug labels.
- Edge cases listed are minimum required test categories, not an exhaustive hidden-test set.

| Index | Problem | Proposed canonical C++ API / method | Minimum edge-case coverage | Expected output contract |
|---:|---|---|---|---|
| 39 | Valid Palindrome | `bool isPalindrome(string s)` | empty/one-char; punctuation-only; mixed case; ASCII filtering | true/false |
| 40 | Two Sum II - Input Array Is Sorted | `vector<int> twoSum(vector<int> numbers, int target)` | negative values; duplicates; exactly one pair; 1-based indices | two 1-based indices |
| 41 | 3Sum | `vector<vector<int>> threeSum(vector<int> nums)` | fewer than 3 values; duplicates; all-positive/all-negative; zero triplets | unique sorted triplets, one per line |
| 42 | Container With Most Water | `long long maxArea(vector<int> height)` | minimum length 2; zero heights; equal heights; large area | maximum area integer |
| 43 | Trapping Rain Water | `long long trap(vector<int> height)` | length < 3; monotonic heights; plateaus; zero bars | total trapped water |
| 44 | Valid Parentheses | `bool isValid(string s)` | empty string; early closing; mismatched type; leftover opener | true/false |
| 45 | Min Stack | `class MinStack { push(int); pop(); top(); getMin(); }` | duplicate minima; negative values; pop current minimum; empty calls excluded by constraints | results for top/getMin operations in operation order |
| 46 | Evaluate Reverse Polish Notation | `int evalRPN(vector<string> tokens)` | single token; negative operands; division truncates toward zero; valid token sequence | integer result |
| 47 | Generate Parentheses | `vector<string> generateParenthesis(int n)` | n=1; ensure lexicographic order; Catalan output size | one valid string per line |
| 48 | Daily Temperatures | `vector<int> dailyTemperatures(vector<int> temperatures)` | strictly decreasing; all equal; last day has no warmer day | N wait values |
| 49 | Car Fleet | `int carFleet(int target, vector<int> position, vector<int> speed)` | one car; same arrival time; cars already near target; unique positions | fleet count |
| 50 | Largest Rectangle in Histogram | `long long largestRectangleArea(vector<int> heights)` | increasing/decreasing; equal bars; zero heights; single bar | maximum area |
| 51 | Best Time to Buy and Sell Stock | `int maxProfit(vector<int> prices)` | strictly decreasing; one price; repeated minimum/maximum; no profit | maximum profit, 0 if none |
| 52 | Longest Substring Without Repeating Characters | `int lengthOfLongestSubstring(string s)` | empty string; all same; all unique; spaces/symbols; repeated chars outside window | maximum length |
| 53 | Longest Repeating Character Replacement | `int characterReplacement(string s, int k)` | k=0; k>=length; all same; all distinct; uppercase alphabet | maximum length |
| 54 | Permutation in String | `bool checkInclusion(string s1, string s2)` | s1 longer than s2; repeated letters; exact-length match; no match | true/false |
| 55 | Minimum Window Substring | `string minWindow(string s, string t)` | no valid window; t longer than s; duplicate required chars; multiple equal windows | minimum window string; empty string if absent |
| 56 | Sliding Window Maximum | `vector<int> maxSlidingWindow(vector<int> nums, int k)` | k=1; k=n; negative values; repeated maxima | one maximum per window, space-separated |
| 57 | Insert Interval | `vector<vector<int>> insert(vector<vector<int>> intervals, vector<int> newInterval)` | empty intervals; insert before/after; overlap chain; touching endpoints per closed intervals | merged interval pairs, one per line |
| 58 | Merge Intervals | `vector<vector<int>> merge(vector<vector<int>> intervals)` | single interval; nested intervals; touching endpoints; unsorted starts if accepted | merged interval pairs, one per line |
| 59 | Non-overlapping Intervals | `int eraseOverlapIntervals(vector<vector<int>> intervals)` | already disjoint; all overlap; touching endpoints are non-overlap; one interval | minimum removals |
| 60 | Minimum Number of Arrows to Burst Balloons | `int findMinArrowShots(vector<vector<int>> points)` | one balloon; nested intervals; shared endpoints; negative coordinates | minimum arrow count |
| 61 | Interval List Intersections | `vector<vector<int>> intervalIntersection(vector<vector<int>> firstList, vector<vector<int>> secondList)` | empty list; point intersection; disjoint lists; endpoint equality | intersection pairs, one per line |
| 62 | Maximum Subarray | `long long maxSubArray(vector<int> nums)` | all negative; one element; zeros; large sums | maximum non-empty subarray sum |
| 63 | Jump Game | `bool canJump(vector<int> nums)` | single element; first value zero; unreachable zero barrier; large jumps | true/false |
| 64 | Jump Game II | `int jump(vector<int> nums)` | single element => 0; unreachable input excluded by guarantee; minimum jumps | minimum jump count |
| 65 | Gas Station | `int canCompleteCircuit(vector<int> gas, vector<int> cost)` | single station; total gas < total cost; valid start at index 0/last | zero-based start index or -1 |
| 66 | Hand of Straights | `bool isNStraightHand(vector<int> hand, int groupSize)` | N not divisible by groupSize; duplicates; consecutive boundary; groupSize=1 | true/false |
| 67 | Partition Labels | `vector<int> partitionLabels(string s)` | empty string if allowed; one character; all same; repeated letters spanning partitions | partition lengths |
| 68 | Reverse Linked List | `ListNode* reverseList(ListNode* head)` | null; one node; two nodes; preserve node values | reversed node values |
| 69 | Merge Two Sorted Lists | `ListNode* mergeTwoLists(ListNode* list1, ListNode* list2)` | both null; one null; equal values; uneven lengths | merged node values |
| 70 | Linked List Cycle | `bool hasCycle(ListNode* head)` | null; one node no cycle; self-loop; cycle at head/middle/tail | true/false |
| 71 | Reorder List | `void reorderList(ListNode* head)` | null; odd/even lengths; one/two nodes; mutate in place | reordered node values |
| 72 | Remove Nth Node From End of List | `ListNode* removeNthFromEnd(ListNode* head, int n)` | remove head; remove tail; one node; n equals length | remaining node values |
| 73 | Copy List with Random Pointer | `Node* copyRandomList(Node* head)` | null; random=null; self-random; shared random targets; deep-copy identity | copied value:random-index pairs |
| 74 | Add Two Numbers | `ListNode* addTwoNumbers(ListNode* l1, ListNode* l2)` | different lengths; final carry; zero; repeated 9s | sum digits in reverse order |
| 75 | LRU Cache | `class LRUCache { LRUCache(int capacity); int get(int key); void put(int key,int value); }` | capacity=1; eviction order; update existing key; get missing key | get results in operation order; -1 for miss |
| 76 | Merge K Sorted Lists | `ListNode* mergeKLists(vector<ListNode*> lists)` | k=0; empty lists; duplicate values; uneven lengths | merged sorted node values |
| 77 | Reverse Nodes in K-Group | `ListNode* reverseKGroup(ListNode* head, int k)` | k=1; k>length; incomplete final group unchanged; exact multiple | resulting node values |
| 78 | Single Number | `int singleNumber(vector<int> nums)` | single element; negative values; exactly one singleton | unique value |
| 79 | Number of 1 Bits | `int hammingWeight(uint32_t n)` | zero; all 32 bits set; highest bit set | set-bit count |
| 80 | Counting Bits | `vector<int> countBits(int n)` | n=0; n=1; output length exactly n+1 | counts for 0..n |
| 81 | Sum of Two Integers | `int getSum(int a, int b)` | negative operands; zero; overflow semantics must follow 32-bit contract | 32-bit integer sum |
| 82 | Invert Binary Tree | `TreeNode* invertTree(TreeNode* root)` | null; one node; skewed tree; preserve values | level-order traversal after inversion |
| 83 | Maximum Depth of Binary Tree | `int maxDepth(TreeNode* root)` | null => 0; one node; skewed tree | maximum node depth |
| 84 | Diameter of Binary Tree | `int diameterOfBinaryTree(TreeNode* root)` | single node => 0 edges; skewed tree; diameter may not pass root | diameter in edges |
| 85 | Balanced Binary Tree | `bool isBalanced(TreeNode* root)` | null; leaf; imbalance deep below root; height difference exactly 1 | true/false |
| 86 | Same Tree | `bool isSameTree(TreeNode* p, TreeNode* q)` | both null; one null; same values/different shape; negative values | true/false |
| 87 | Subtree of Another Tree | `bool isSubtree(TreeNode* root, TreeNode* subRoot)` | subRoot null; root null; duplicate values but different structure | true/false |
| 88 | Lowest Common Ancestor of a BST | `TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q)` | one target is ancestor; targets on opposite sides; target node identity/value contract | ancestor node value |
| 89 | Binary Tree Level Order Traversal | `vector<vector<int>> levelOrder(TreeNode* root)` | null; one node; sparse levels; left-to-right ordering | one level per line |
| 90 | Binary Tree Right Side View | `vector<int> rightSideView(TreeNode* root)` | null; left-skewed; right-skewed; sparse last node | rightmost value per level |
| 91 | Count Good Nodes in Binary Tree | `int goodNodes(TreeNode* root)` | negative root; equal-to-path-maximum counts; null if permitted | good-node count |
| 92 | Validate Binary Search Tree | `bool isValidBST(TreeNode* root)` | duplicates invalid; INT_MIN/INT_MAX; deep ancestor bound violations | true/false |
| 93 | Kth Smallest Element in a BST | `int kthSmallest(TreeNode* root, int k)` | k=1; k=node count; invalid k excluded by constraints | kth smallest value |
| 94 | Construct Binary Tree from Preorder and Inorder | `TreeNode* buildTree(vector<int> preorder, vector<int> inorder)` | empty traversal; one node; unique values assumption; inconsistent traversals invalid | level-order traversal of constructed tree |
| 95 | Binary Tree Maximum Path Sum | `int maxPathSum(TreeNode* root)` | all-negative tree; single node; path may be leaf-to-leaf or node-to-descendant | maximum non-empty path sum |
| 96 | Serialize and Deserialize Binary Tree | `class Codec { string serialize(TreeNode*); TreeNode* deserialize(string); }` | null tree; negative values; sparse tree; trailing null normalization; round-trip equality | canonical serialization line then restored level-order values |
| 97 | Kth Largest Element in a Stream | `class KthLargest { KthLargest(int k, vector<int> nums); int add(int val); }` | initial size < k; duplicates; negative values; each add returns current kth largest | kth-largest value after each add |
| 98 | Last Stone Weight | `int lastStoneWeight(vector<int> stones)` | empty/single stone; equal pair disappears; final remainder | remaining weight |
| 99 | K Closest Points to Origin | `vector<vector<int>> kClosest(vector<vector<int>> points, int k)` | k=0; k=n; ties at cutoff; deterministic tie policy needed | k coordinate pairs; ordering policy must be fixed |
| 100 | Kth Largest Element in an Array | `int findKthLargest(vector<int> nums, int k)` | k=1; k=n; duplicates; negative values | kth largest value |
| 101 | Task Scheduler | `int leastInterval(vector<char> tasks, int n)` | n=0; one task type; all unique; idle slots; empty tasks if allowed | minimum intervals |
| 102 | Design Twitter | `class Twitter { postTweet(int,int); getNewsFeed(int); follow(int,int); unfollow(int,int); }` | feed capped at 10; chronological order; follow self; unfollow absent; duplicate follow | getNewsFeed outputs latest 10 tweet IDs |
| 103 | Find Median from Data Stream | `class MedianFinder { addNum(int); double findMedian(); }` | odd/even count; negative values; duplicates; median uses safe widened sum | median for each query |
| 104 | Subsets | `vector<vector<int>> subsets(vector<int> nums)` | empty input => one empty subset; distinct input; deterministic ordering | all subsets, one per line or canonical nested list |
| 105 | Combination Sum | `vector<vector<int>> combinationSum(vector<int> candidates, int target)` | target=0; no solution; candidate reuse; positive candidates; deduplicate candidates | unique combinations, canonical sorted order |
| 106 | Permutations | `vector<vector<int>> permute(vector<int> nums)` | empty input => one empty permutation; distinct input; n=1 | all permutations |
| 107 | Subsets II | `vector<vector<int>> subsetsWithDup(vector<int> nums)` | empty input; repeated values; no duplicate subsets; deterministic order | unique subsets |
| 108 | Combination Sum II | `vector<vector<int>> combinationSum2(vector<int> candidates, int target)` | duplicates; each index used once; target=0; no solution | unique combinations |
| 109 | Word Search | `bool exist(vector<vector<char>> board, string word)` | word longer than cells; single cell; no cell reuse; repeated letters; empty word policy | true/false |
| 110 | Palindrome Partitioning | `vector<vector<string>> partition(string s)` | single char; all same chars; no empty partitions; deterministic order | each palindrome partition |
| 111 | Letter Combinations of a Phone Number | `vector<string> letterCombinations(string digits)` | empty digits => empty result; digits 2..9 only; output ordering | one combination per line |
| 112 | N-Queens | `vector<vector<string>> solveNQueens(int n)` | n=1; n=2/3 no solutions; board rows length n; deterministic order | each board as n rows; solution count may be separately derived |
| 113 | Implement Trie (Prefix Tree) | `class Trie { insert(string); bool search(string); bool startsWith(string); }` | empty prefix; duplicate insert; prefix is not full word; lowercase alphabet | boolean results for search/startsWith operations |
| 114 | Design Add and Search Words Data Structure | `class WordDictionary { addWord(string); bool search(string) }` | '.' matches exactly one char; empty word; repeated dots; no match | boolean results for search operations |
| 115 | Word Search II | `vector<string> findWords(vector<vector<char>> board, vector<string> words)` | empty words; duplicate dictionary words; word longer than cells; cell cannot be reused | found words once each; deterministic ordering |
| 116 | Number of Islands | `int numIslands(vector<vector<char>> grid)` | empty grid; all water; all land; diagonal adjacency does not connect | island count |
| 117 | Clone Graph | `Node* cloneGraph(Node* node)` | null graph; self-loop; cycles; disconnected nodes outside reachable component; preserve adjacency | cloned adjacency list |
| 118 | Max Area of Island | `int maxAreaOfIsland(vector<vector<int>> grid)` | empty/all-water; all-land; 4-direction connectivity only | maximum component area |
| 119 | Pacific Atlantic Water Flow | `vector<vector<int>> pacificAtlantic(vector<vector<int>> heights)` | single cell; flat matrix; duplicate reachability; deterministic coordinate order | qualifying (row,column) pairs |
| 120 | Surrounded Regions | `void solve(vector<vector<char>>& board)` | empty/small board; boundary-connected O preserved; enclosed O flipped; in-place mutation | transformed grid |
| 121 | Rotting Oranges | `int orangesRotting(vector<vector<int>> grid)` | no fresh oranges => 0; isolated fresh => -1; empty cells; simultaneous BFS layers | minutes or -1 |
| 122 | Course Schedule | `bool canFinish(int numCourses, vector<vector<int>> prerequisites)` | zero courses; no edges; self-cycle; multi-node cycle; duplicate edges | true/false |
| 123 | Course Schedule II | `vector<int> findOrder(int numCourses, vector<vector<int>> prerequisites)` | zero courses; cycle => empty; multiple valid orders need deterministic policy | valid topological order or empty list |
| 124 | Word Ladder | `int ladderLength(string beginWord, string endWord, vector<string> wordList)` | begin=end; end absent; no path; one-character difference; words unique | shortest sequence length or 0 |
| 125 | Network Delay Time | `int networkDelayTime(vector<vector<int>> times, int n, int k)` | unreachable node => -1; n=1; directed edges; positive weights; duplicate edges | maximum shortest-path distance or -1 |
| 126 | Min Cost to Connect All Points | `long long minCostConnectPoints(vector<vector<int>> points)` | one point => 0; duplicate points; negative coordinates; large total cost | minimum Manhattan MST cost |
| 127 | Cheapest Flights Within K Stops | `int findCheapestPrice(int n, vector<vector<int>> flights, int src, int dst, int k)` | src=dst; no route; direct route vs <=k stops; bounded edge relaxations | minimum price or -1 |
| 128 | Swim in Rising Water | `int swimInWater(vector<vector<int>> grid)` | 1x1; non-square invalid if square constraint; repeated elevations; minimax path | minimum required water level |
| 129 | Reconstruct Itinerary | `vector<string> findItinerary(vector<vector<string>> tickets)` | no tickets; duplicate tickets; multiple routes; lexical smallest valid itinerary; disconnected ticket set | airport sequence beginning JFK |
| 130 | Climbing Stairs | `long long climbStairs(int n)` | n=1; n=2; small n; integer overflow bound | number of ways |
| 131 | Min Cost Climbing Stairs | `int minCostClimbingStairs(vector<int> cost)` | two steps; choose start at 0 or 1; final step beyond last index | minimum cost |
| 132 | House Robber | `int rob(vector<int> nums)` | one house; two houses; all zero; cannot take adjacent; constraints imply non-empty | maximum amount |
| 133 | House Robber II | `int rob(vector<int> nums)` | one house; two houses; first/last mutually exclusive; all zero | maximum amount |
| 134 | Longest Palindromic Substring | `string longestPalindrome(string s)` | even/odd palindrome; all same; ties accept any longest; single char | one longest substring |
| 135 | Palindromic Substrings | `int countSubstrings(string s)` | single char; all same; count by position including duplicates | substring count |
| 136 | Decode Ways | `int numDecodings(string s)` | leading zero; embedded 0; 10/20 valid; 30 invalid; empty string policy | number of decodings |
| 137 | Coin Change | `int coinChange(vector<int> coins, int amount)` | amount=0 => 0; impossible => -1; duplicate denominations; large amount | minimum coin count or -1 |
| 138 | Maximum Product Subarray | `int maxProduct(vector<int> nums)` | negative pair; zero resets; all negative; single element; 32-bit result guarantee | maximum product |
| 139 | Word Break | `bool wordBreak(string s, vector<string> wordDict)` | whole-string match; overlapping prefixes; no segmentation; dictionary duplicates | true/false |
| 140 | Longest Increasing Subsequence | `int lengthOfLIS(vector<int> nums)` | strictly increasing; decreasing; duplicates do not extend; single element | LIS length |
| 141 | Unique Paths | `long long uniquePaths(int m, int n)` | 1x1; one row/column; result overflow policy for max dimensions | path count |
| 142 | Longest Common Subsequence | `int longestCommonSubsequence(string text1, string text2)` | no common chars; identical strings; one empty string; subsequence not substring | LCS length |
| 143 | Edit Distance | `int minDistance(string word1, string word2)` | empty strings; identical strings; one empty; insertion/deletion/replacement | minimum edit count |
| 144 | Burst Balloons | `long long maxCoins(vector<int> nums)` | one balloon; zero values; order matters; boundary neighbors treated as 1; large product | maximum coins |

## Cross-language mapping rules

- **C++:** use the signatures in the table as the canonical source of truth.
- **Java:** map `vector<int>` → `int[]`, `vector<vector<int>>` → `int[][]` or `List<List<Integer>>` consistently, `string` → `String`, `bool` → `boolean`, and node pointers → shared `ListNode` / `TreeNode` / `Node` classes.
- **Python:** use `List[int]`, `List[List[int]]`, `str`, `bool`, and typed node classes. Class-design problems preserve their constructor and operation names.
- **C:** define explicit `IntArray`, `IntMatrix`, `StringArray`, `ListNode`, `TreeNode`, and graph/random-list node structs. Every returned heap allocation must have a documented ownership/freeing convention; never return pointers to stack memory.
- **Numeric widths:** use 64-bit intermediates for area, sums, path costs and combinatorial counts wherever constraints can exceed 32-bit. Preserve the problem's required return width.
- **Mutation:** methods such as Reorder List and Surrounded Regions are in-place; drivers must serialize the mutated input. Other methods return values without mutating unless explicitly stated.
- **Ordering:** where output can have multiple valid orders, use the deterministic ordering specified by the prompt or define and test one canonical ordering across all four languages.

## Risks requiring resolution before Phase 2

1. **Index contract:** frontend sends a zero-based `problemIndex`; backend lookup must use this exact warm-up index. Do not key the new adapters by the insertion order of `CODING_PROBLEM_DETAILS`.
2. **Prompt quality:** some descriptions say only “Return the result required by the problem statement”; those entries need an explicit output format and input parser before they can be considered ready.
3. **Design APIs:** MinStack, LRUCache, Twitter, MedianFinder, Trie, WordDictionary, KthLargest and Codec need operation-sequence drivers and constructor semantics.
4. **Pointer structures:** linked lists, random-pointer lists, trees and graphs need language-specific serializers/deserializers and deterministic cleanup in C.
5. **Ambiguous ordering:** K Closest Points, graph traversals, subsets/combinations, itinerary and serialization need canonical output ordering to avoid false mismatches.
6. **Numeric safety:** use wide intermediates for products, sums, Manhattan distances, histogram areas and DP counts; validate constraints before narrowing.

## Phase 1 exit criteria

- Exactly 106 unique warm-up indices (39–144) are represented.
- Every record has method/API name, parameter types, return type or class API, edge-case checklist and output contract.
- Every record is cross-checked against its statement, constraints, examples and input/output format.
- Ambiguous prompts are corrected before drivers are generated.
- Phase 2 can generate all four language adapters from this single contract source.
