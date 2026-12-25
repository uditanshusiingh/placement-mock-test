"""Typed LeetCode-style adapters for Advanced Coding practice.

Only problems with preloaded PRACTICE_TESTS are enabled. Candidate code implements
a problem-specific Solution method; generated main() parses stdin and serializes
the return value to the existing test format.
"""
from __future__ import annotations

class AdvancedRunnerError(ValueError):
    pass

# index: (starter method, generated C++ driver body)
CPP = {
0: ("bool isPalindrome(string s)", r'''
string s; getline(cin >> ws, s); Solution x; cout << (x.isPalindrome(s) ? "YES" : "NO");
'''),
1: ("vector<int> countVowelsConsonants(string s)", r'''
string s; getline(cin >> ws, s); Solution x; auto r=x.countVowelsConsonants(s); cout<<r[0]<<" "<<r[1];
'''),
2: ("long long factorial(int n)", r'''
int n; cin>>n; Solution x; cout<<x.factorial(n);
'''),
3: ("long long fib(int n)", r'''
int n; cin>>n; Solution x; cout<<x.fib(n);
'''),
4: ("bool isPrime(int n)", r'''
int n; cin>>n; Solution x; cout<<(x.isPrime(n)?"YES":"NO");
'''),
5: ("vector<long long> gcdLcm(long long a, long long b)", r'''
long long a,b; cin>>a>>b; Solution x; auto r=x.gcdLcm(a,b); cout<<r[0]<<" "<<r[1];
'''),
6: ("bool isArmstrong(long long n)", r'''
long long n; cin>>n; Solution x; cout<<(x.isArmstrong(n)?"YES":"NO");
'''),
7: ("vector<long long> digitSumReverse(long long n)", r'''
long long n; cin>>n; Solution x; auto r=x.digitSumReverse(n); cout<<r[0]<<" "<<r[1];
'''),
8: ("int secondLargest(vector<int> nums)", r'''
int n; cin>>n; vector<int>a(n); for(int&i:a)cin>>i; Solution x; cout<<x.secondLargest(a);
'''),
9: ("string charFrequency(string s)", r'''
string s; getline(cin >> ws, s); Solution x; cout<<x.charFrequency(s);
'''),
10: ("bool isAnagram(string s, string t)", r'''
string s,t; getline(cin>>ws,s); getline(cin>>ws,t); Solution x; cout<<(x.isAnagram(s,t)?"YES":"NO");
'''),
11: ("vector<int> rotateLeft(vector<int> nums, int k)", r'''
int n,k; cin>>n>>k; vector<int>a(n); for(int&i:a)cin>>i; Solution x; auto r=x.rotateLeft(a,k); for(int i=0;i<(int)r.size();++i){if(i)cout<<" ";cout<<r[i];}
'''),
12: ("int missingNumber(int n, vector<int> nums)", r'''
int n; cin>>n; vector<int>a(max(0,n-1)); for(int&i:a)cin>>i; Solution x; cout<<x.missingNumber(n,a);
'''),
13: ("bool hasPairSum(vector<int> nums, int target)", r'''
int n,target; cin>>n>>target; vector<int>a(n); for(int&i:a)cin>>i; Solution x; cout<<(x.hasPairSum(a,target)?"YES":"NO");
'''),
14: ("long long maxSubArray(vector<int> nums)", r'''
int n; cin>>n; vector<int>a(n); for(int&i:a)cin>>i; Solution x; cout<<x.maxSubArray(a);
'''),
15: ("string toBinary(int n)", r'''
int n; cin>>n; Solution x; cout<<x.toBinary(n);
'''),
16: ("vector<vector<int>> generate(int numRows)", r'''
int n; cin>>n; Solution x; auto r=x.generate(n); for(int i=0;i<(int)r.size();++i){if(i)cout<<"\n";for(int j=0;j<(int)r[i].size();++j){if(j)cout<<" ";cout<<r[i][j];}}
'''),
17: ("vector<long long> diagonalSums(vector<vector<int>> matrix)", r'''
int n; cin>>n; vector<vector<int>> a(n,vector<int>(n)); for(auto&row:a)for(int&v:row)cin>>v; Solution x; auto r=x.diagonalSums(a); cout<<r[0]<<" "<<r[1];
'''),
18: ("vector<string> wordCountLongest(string s)", r'''
string s; getline(cin>>ws,s); Solution x; auto r=x.wordCountLongest(s); cout<<r[0]<<" "<<r[1];
'''),
19: ("vector<int> removeDuplicates(vector<int> nums)", r'''
int n; cin>>n; vector<int>a(n); for(int&i:a)cin>>i; Solution x; auto r=x.removeDuplicates(a); for(int i=0;i<(int)r.size();++i){if(i)cout<<" ";cout<<r[i];}
'''),
20: ("bool isValid(string s)", r'''
string s; getline(cin>>ws,s); Solution x; cout<<(x.isValid(s)?"YES":"NO");
'''),
21: ("int romanToInt(string s)", r'''
string s; cin>>s; Solution x; cout<<x.romanToInt(s);
'''),
22: ("int searchPosition(vector<int> nums, int target)", r'''
int n,target; cin>>n>>target; vector<int>a(n); for(int&i:a)cin>>i; Solution x; cout<<x.searchPosition(a,target);
'''),
23: ("int bubbleSortSwaps(vector<int> nums)", r'''
int n; cin>>n; vector<int>a(n); for(int&i:a)cin>>i; Solution x; cout<<x.bubbleSortSwaps(a);
'''),
24: ("string longestCommonPrefix(vector<string> strs)", r'''
int n; cin>>n; vector<string>a(n); for(auto&s:a)cin>>s; Solution x; string r=x.longestCommonPrefix(a); cout<<(r.empty()?"-1":r);
'''),
25: ("vector<int> twoSum(vector<int> nums, int target)", r'''
int n,target; cin>>n>>target; vector<int>a(n); for(int&i:a)cin>>i; Solution x; auto r=x.twoSum(a,target); for(int i=0;i<(int)r.size();++i){if(i)cout<<" ";cout<<r[i];}
'''),
26: ("bool containsDuplicate(vector<int> nums)", r'''
int n; cin>>n; vector<int>a(n); for(int&i:a)cin>>i; Solution x; cout<<(x.containsDuplicate(a)?"true":"false");
'''),
27: ("bool isAnagram(string s, string t)", r'''
string s,t; getline(cin>>ws,s); getline(cin>>ws,t); Solution x; cout<<(x.isAnagram(s,t)?"true":"false");
'''),
28: ("vector<vector<string>> groupAnagrams(vector<string> strs)", r'''
int n; cin>>n; vector<string>a(n); for(auto&s:a)cin>>s; Solution x; auto r=x.groupAnagrams(a); for(int i=0;i<(int)r.size();++i){if(i)cout<<"\n";for(int j=0;j<(int)r[i].size();++j){if(j)cout<<" ";cout<<r[i][j];}}
'''),
29: ("vector<int> topKFrequent(vector<int> nums, int k)", r'''
int n,k; cin>>n>>k; vector<int>a(n); for(int&i:a)cin>>i; Solution x; auto r=x.topKFrequent(a,k); for(int i=0;i<(int)r.size();++i){if(i)cout<<" ";cout<<r[i];}
'''),
30: ("vector<int> productExceptSelf(vector<int> nums)", r'''
int n; cin>>n; vector<int>a(n); for(int&i:a)cin>>i; Solution x; auto r=x.productExceptSelf(a); for(int i=0;i<(int)r.size();++i){if(i)cout<<" ";cout<<r[i];}
'''),
31: ("int longestConsecutive(vector<int> nums)", r'''
int n; cin>>n; vector<int>a(n); for(int&i:a)cin>>i; Solution x; cout<<x.longestConsecutive(a);
'''),
32: ("int search(vector<int> nums, int target)", r'''
int n,target; cin>>n>>target; vector<int>a(n); for(int&i:a)cin>>i; Solution x; cout<<x.search(a,target);
'''),
33: ("bool searchMatrix(vector<vector<int>> matrix, int target)", r'''
int m,n,target; cin>>m>>n>>target; vector<vector<int>>a(m,vector<int>(n)); for(auto&row:a)for(int&v:row)cin>>v; Solution x; cout<<(x.searchMatrix(a,target)?"YES":"NO");
'''),
34: ("int minEatingSpeed(vector<int> piles, int h)", r'''
int n,h; cin>>n>>h; vector<int>a(n); for(int&i:a)cin>>i; Solution x; cout<<x.minEatingSpeed(a,h);
'''),
35: ("int findMin(vector<int> nums)", r'''
int n; cin>>n; vector<int>a(n); for(int&i:a)cin>>i; Solution x; cout<<x.findMin(a);
'''),
36: ("int search(vector<int> nums, int target)", r'''
int n,target; cin>>n>>target; vector<int>a(n); for(int&i:a)cin>>i; Solution x; cout<<x.search(a,target);
'''),
37: ("vector<string> timeMap(vector<vector<string>> operations)", r'''
int n; cin>>n; vector<vector<string>> ops; for(int i=0;i<n;++i){string op,key,val;cin>>op>>key;if(op=="set"){int ts;cin>>val>>ts;ops.push_back({op,key,val,to_string(ts)});}else{int ts;cin>>ts;ops.push_back({op,key,to_string(ts)});}} Solution x; auto r=x.timeMap(ops); for(int i=0;i<(int)r.size();++i){if(i)cout<<"\n";cout<<r[i];}
'''),
38: ("double findMedianSortedArrays(vector<int> nums1, vector<int> nums2)", r'''
int n,m; cin>>n>>m; vector<int>a(n),b(m); for(int&i:a)cin>>i; for(int&i:b)cin>>i; Solution x; cout<<setprecision(12)<<x.findMedianSortedArrays(a,b);
'''),
39: ("bool isPalindrome(string s)", r'''
string s; getline(cin >> ws, s); Solution x; cout << (x.isPalindrome(s) ? "true" : "false");
'''),
40: ("vector<int> twoSum(vector<int> numbers, int target)", r'''
int n,target; cin>>n>>target; vector<int>a(n); for(int&i:a)cin>>i; Solution x; auto r=x.twoSum(a,target); for(int i=0;i<(int)r.size();++i){if(i)cout<<" ";cout<<r[i];}
'''),
41: ("vector<vector<int>> threeSum(vector<int> nums)", r'''
int n; cin>>n; vector<int>a(n); for(int&i:a)cin>>i; Solution x; auto r=x.threeSum(a); for(int i=0;i<(int)r.size();++i){if(i)cout<<"\n";for(int j=0;j<(int)r[i].size();++j){if(j)cout<<" ";cout<<r[i][j];}}
'''),
42: ("long long maxArea(vector<int> height)", r'''
int n; cin>>n; vector<int>a(n); for(int&i:a)cin>>i; Solution x; cout<<x.maxArea(a);
'''),
43: ("long long trap(vector<int> height)", r'''
int n; cin>>n; vector<int>a(n); for(int&i:a)cin>>i; Solution x; cout<<x.trap(a);
'''),
44: ("bool isValid(string s)", r'''
string s; getline(cin >> ws, s); Solution x; cout << (x.isValid(s) ? "true" : "false");
'''),
45: ("vector<int> minStack(vector<vector<int>> operations)", r'''
int q; cin>>q; vector<vector<int>> ops; for(int i=0;i<q;++i){string op;cin>>op;int code=0,value=0;if(op=="push"){code=1;cin>>value;}else if(op=="pop")code=2;else if(op=="top")code=3;else if(op=="getMin")code=4;ops.push_back({code,value});} Solution x; auto r=x.minStack(ops); for(int i=0;i<(int)r.size();++i){if(i)cout<<"\n";cout<<r[i];}
'''),
46: ("int evalRPN(vector<string> tokens)", r'''
int n;cin>>n;vector<string>a(n);for(auto&s:a)cin>>s;Solution x;cout<<x.evalRPN(a);
'''),
47: ("vector<string> generateParenthesis(int n)", r'''
int n;cin>>n;Solution x;auto r=x.generateParenthesis(n);for(int i=0;i<(int)r.size();++i){if(i)cout<<"\n";cout<<r[i];}
'''),
48: ("vector<int> dailyTemperatures(vector<int> temperatures)", r'''
int n;cin>>n;vector<int>a(n);for(int&v:a)cin>>v;Solution x;auto r=x.dailyTemperatures(a);for(int i=0;i<(int)r.size();++i){if(i)cout<<" ";cout<<r[i];}
'''),
49: ("int carFleet(int target, vector<int> position, vector<int> speed)", r'''
int n,target;cin>>n>>target;vector<int>p(n),s(n);for(int&v:p)cin>>v;for(int&v:s)cin>>v;Solution x;cout<<x.carFleet(target,p,s);
'''),
50: ("long long largestRectangleArea(vector<int> heights)", r'''
int n;cin>>n;vector<int>a(n);for(int&v:a)cin>>v;Solution x;cout<<x.largestRectangleArea(a);
'''),
51: ("int maxProfit(vector<int> prices)", r'''
int n;cin>>n;vector<int>a(n);for(int&v:a)cin>>v;Solution x;cout<<x.maxProfit(a);
'''),
52: ("int lengthOfLongestSubstring(string s)", r'''
string first,s;getline(cin,first);bool numeric=!first.empty()&&all_of(first.begin(),first.end(),[](unsigned char c){return isdigit(c);});if(numeric)getline(cin,s);else s=first;Solution x;cout<<x.lengthOfLongestSubstring(s);
string s;getline(cin,s);if(!s.empty()&&all_of(s.begin(),s.end(),[](unsigned char ch){return isdigit(ch);})){string rest;if(getline(cin,rest)&&rest.size()==(size_t)stoull(s))s=rest;}Solution x;cout<<x.lengthOfLongestSubstring(s);
'''),
53: ("int characterReplacement(string s, int k)", r'''
string s;getline(cin,s);int k;cin>>k;Solution x;cout<<x.characterReplacement(s,k);
'''),
54: ("bool checkInclusion(string s1, string s2)", r'''
string a,b;getline(cin,a);getline(cin,b);Solution x;cout<<(x.checkInclusion(a,b)?"true":"false");
'''),
55: ("string minWindow(string s, string t)", r'''
string a,b;getline(cin,a);getline(cin,b);Solution x;cout<<x.minWindow(a,b);
'''),
56: ("vector<int> maxSlidingWindow(vector<int> nums, int k)", r'''
int n,k;cin>>n>>k;vector<int>a(n);for(int&v:a)cin>>v;Solution x;auto r=x.maxSlidingWindow(a,k);for(int i=0;i<(int)r.size();++i){if(i)cout<<" ";cout<<r[i];}
'''),
57: ("vector<vector<int>> insert(vector<vector<int>> intervals, vector<int> newInterval)", r'''
int n;cin>>n;vector<vector<int>> a(n,vector<int>(2));for(auto&v:a)cin>>v[0]>>v[1];vector<int>b(2);cin>>b[0]>>b[1];Solution x;auto r=x.insert(a,b);for(int i=0;i<(int)r.size();++i){if(i)cout<<"\n";cout<<r[i][0]<<" "<<r[i][1];}
'''),
58: ("vector<vector<int>> merge(vector<vector<int>> intervals)", r'''
int n;cin>>n;vector<vector<int>> a(n,vector<int>(2));for(auto&v:a)cin>>v[0]>>v[1];Solution x;auto r=x.merge(a);for(int i=0;i<(int)r.size();++i){if(i)cout<<"\n";cout<<r[i][0]<<" "<<r[i][1];}
'''),
59: ("int eraseOverlapIntervals(vector<vector<int>> intervals)", r'''
int n;cin>>n;vector<vector<int>> a(n,vector<int>(2));for(auto&v:a)cin>>v[0]>>v[1];Solution x;cout<<x.eraseOverlapIntervals(a);
'''),
60: ("int findMinArrowShots(vector<vector<int>> points)", r'''
int n;cin>>n;vector<vector<int>> a(n,vector<int>(2));for(auto&v:a)cin>>v[0]>>v[1];Solution x;cout<<x.findMinArrowShots(a);
'''),
61: ("vector<vector<int>> intervalIntersection(vector<vector<int>> firstList, vector<vector<int>> secondList)", r'''
int n,m;cin>>n>>m;vector<vector<int>> a(n,vector<int>(2)),b(m,vector<int>(2));for(auto&v:a)cin>>v[0]>>v[1];for(auto&v:b)cin>>v[0]>>v[1];Solution x;auto r=x.intervalIntersection(a,b);for(int i=0;i<(int)r.size();++i){if(i)cout<<"\n";cout<<r[i][0]<<" "<<r[i][1];}
'''),
62: ("long long maxSubArray(vector<int> nums)", r'''
int n;cin>>n;vector<int>a(n);for(int&v:a)cin>>v;Solution x;cout<<x.maxSubArray(a);
'''),
63:("bool canJump(vector<int> nums)", r'''int n;cin>>n;vector<int>a(n);for(int&v:a)cin>>v;Solution x;cout<<(x.canJump(a)?"true":"false");
'''),
64:("int jump(vector<int> nums)", r'''int n;cin>>n;vector<int>a(n);for(int&v:a)cin>>v;Solution x;cout<<x.jump(a);
'''),
65:("int canCompleteCircuit(vector<int> gas, vector<int> cost)", r'''int n;cin>>n;vector<int>g(n),c(n);for(int&v:g)cin>>v;for(int&v:c)cin>>v;Solution x;cout<<x.canCompleteCircuit(g,c);
'''),
66:("bool isNStraightHand(vector<int> hand, int groupSize)", r'''int n,k;cin>>n>>k;vector<int>a(n);for(int&v:a)cin>>v;Solution x;cout<<(x.isNStraightHand(a,k)?"true":"false");
'''),
67:("vector<int> partitionLabels(string s)", r'''string s;getline(cin>>ws,s);Solution x;auto r=x.partitionLabels(s);for(int i=0;i<(int)r.size();++i){if(i)cout<<" ";cout<<r[i];}
'''),
68: ("ListNode* reverseList(ListNode* head)", r'''int n;cin>>n;vector<int>v(n);for(int&i:v)cin>>i;ListNode*h=makeList(v);Solution x;printList(x.reverseList(h));'''),
69: ("ListNode* mergeTwoLists(ListNode* list1, ListNode* list2)", r'''int n,m;cin>>n>>m;vector<int>a(n),b(m);for(int&i:a)cin>>i;for(int&i:b)cin>>i;Solution x;printList(x.mergeTwoLists(makeList(a),makeList(b)));'''),
70: ("bool hasCycle(ListNode* head)", r'''int n,pos;cin>>n>>pos;vector<int>v(n);for(int&i:v)cin>>i;vector<ListNode*>nodes;for(int x:v)nodes.push_back(new ListNode(x));for(int i=1;i<n;i++)nodes[i-1]->next=nodes[i];if(n>0&&pos>=0&&pos<n)nodes[n-1]->next=nodes[pos];Solution x;cout<<(x.hasCycle(n?nodes[0]:nullptr)?"true":"false");'''),
71: ("void reorderList(ListNode* head)", r'''int n;cin>>n;vector<int>v(n);for(int&i:v)cin>>i;ListNode*h=makeList(v);Solution x;x.reorderList(h);printList(h);'''),
72: ("ListNode* removeNthFromEnd(ListNode* head, int n)", r'''int sz,k;cin>>sz>>k;vector<int>v(sz);for(int&i:v)cin>>i;ListNode*h=makeList(v);Solution x;printList(x.removeNthFromEnd(h,k));'''),73: ("RandomNode* copyRandomList(RandomNode* head)", r'''int n;cin>>n;vector<int>v(n),p(n);vector<RandomNode*>a(n);for(int i=0;i<n;i++){cin>>v[i]>>p[i];a[i]=new RandomNode(v[i]);if(i)a[i-1]->next=a[i];}for(int i=0;i<n;i++)if(p[i]>=0&&p[i]<n)a[i]->random=a[p[i]];Solution x;RandomNode*z=x.copyRandomList(n?a[0]:nullptr);if(n)a[0]->val+=1000000;vector<RandomNode*>q;for(;z;z=z->next)q.push_back(z);for(int i=0;i<(int)q.size();i++){int p=-1;for(int j=0;j<(int)q.size();j++)if(q[i]->random==q[j])p=j;if(i)cout<<" ";cout<<q[i]->val<<":"<<p;}'''),
74: ("ListNode* addTwoNumbers(ListNode* l1, ListNode* l2)", r'''int n,m;cin>>n>>m;vector<int>a(n),b(m);for(int&i:a)cin>>i;for(int&i:b)cin>>i;Solution x;printList(x.addTwoNumbers(makeList(a),makeList(b)));'''),
75: ("vector<int> lruCache(int capacity, vector<vector<int>> operations)", r'''int cap,q;cin>>cap>>q;vector<vector<int>>ops;for(int i=0;i<q;i++){string op;int k,v=0;cin>>op>>k;if(op=="put")cin>>v;ops.push_back({op=="put"?1:0,k,v});}Solution x;auto z=x.lruCache(cap,ops);for(int i=0;i<(int)z.size();i++){if(i)cout<<" ";cout<<z[i];}'''),
76: ("ListNode* mergeKLists(vector<ListNode*> lists)", r'''int k;cin>>k;vector<ListNode*>a(k);for(int i=0;i<k;i++){int n;cin>>n;vector<int>v(n);for(int&x:v)cin>>x;a[i]=makeList(v);}Solution x;printList(x.mergeKLists(a));'''),
77: ("ListNode* reverseKGroup(ListNode* head, int k)", r'''int n,k;cin>>n>>k;vector<int>v(n);for(int&i:v)cin>>i;Solution x;printList(x.reverseKGroup(makeList(v),k));'''),
78: ("int singleNumber(vector<int> nums)", r'''int n;cin>>n;vector<int>a(n);for(int&i:a)cin>>i;Solution x;cout<<x.singleNumber(a);'''),
79: ("int hammingWeight(unsigned int n)", r'''unsigned int n;cin>>n;Solution x;cout<<x.hammingWeight(n);'''),
80: ("vector<int> countBits(int n)", r'''int n;cin>>n;Solution x;auto r=x.countBits(n);for(int i=0;i<(int)r.size();++i){if(i)cout<<" ";cout<<r[i];}'''),
81: ("int getSum(int a, int b)", r'''int a,b;cin>>a>>b;Solution x;cout<<x.getSum(a,b);'''),
82: ("TreeNode* invertTree(TreeNode* root)", r'''int n;cin>>n;vector<TreeNode*> nodes(n);for(int i=0;i<n;i++){int v;cin>>v;nodes[i]=new TreeNode(v);}for(int i=0;i<n;i++){if(2*i+1<n)nodes[i]->left=nodes[2*i+1];if(2*i+2<n)nodes[i]->right=nodes[2*i+2];}Solution x;TreeNode*r=x.invertTree(n?nodes[0]:nullptr);queue<TreeNode*>q;if(r)q.push(r);bool first=true;while(!q.empty()){auto*t=q.front();q.pop();if(!first)cout<<" ";first=false;cout<<t->val;if(t->left)q.push(t->left);if(t->right)q.push(t->right);}'''),

83: ("int maxDepth(TreeNode* root)", r'''auto build=[](string line){stringstream ss(line);vector<string>v;string z;while(ss>>z)v.push_back(z);if(v.empty()||v[0]=="null")return (TreeNode*)nullptr;vector<TreeNode*>a(v.size(),nullptr);for(int i=0;i<(int)v.size();++i)if(v[i]!="null")a[i]=new TreeNode(stoi(v[i]));int j=1;for(int i=0;i<(int)v.size()&&j<(int)v.size();++i)if(a[i]){if(j<(int)v.size()&&v[j]!="null")a[i]->left=a[j];++j;if(j<(int)v.size()&&v[j]!="null")a[i]->right=a[j];++j;}return a[0];};string line;getline(cin,line);Solution x;cout<<x.maxDepth(build(line));'''),
84: ("int diameterOfBinaryTree(TreeNode* root)", r'''auto build=[](string line){stringstream ss(line);vector<string>v;string z;while(ss>>z)v.push_back(z);if(v.empty()||v[0]=="null")return (TreeNode*)nullptr;vector<TreeNode*>a(v.size(),nullptr);for(int i=0;i<(int)v.size();++i)if(v[i]!="null")a[i]=new TreeNode(stoi(v[i]));int j=1;for(int i=0;i<(int)v.size()&&j<(int)v.size();++i)if(a[i]){if(j<(int)v.size()&&v[j]!="null")a[i]->left=a[j];++j;if(j<(int)v.size()&&v[j]!="null")a[i]->right=a[j];++j;}return a[0];};string line;getline(cin,line);Solution x;cout<<x.diameterOfBinaryTree(build(line));'''),
85: ("bool isBalanced(TreeNode* root)", r'''auto build=[](string line){stringstream ss(line);vector<string>v;string z;while(ss>>z)v.push_back(z);if(v.empty()||v[0]=="null")return (TreeNode*)nullptr;vector<TreeNode*>a(v.size(),nullptr);for(int i=0;i<(int)v.size();++i)if(v[i]!="null")a[i]=new TreeNode(stoi(v[i]));int j=1;for(int i=0;i<(int)v.size()&&j<(int)v.size();++i)if(a[i]){if(j<(int)v.size()&&v[j]!="null")a[i]->left=a[j];++j;if(j<(int)v.size()&&v[j]!="null")a[i]->right=a[j];++j;}return a[0];};string line;getline(cin,line);Solution x;cout<<(x.isBalanced(build(line))?"true":"false");'''),
86: ("bool isSameTree(TreeNode* p, TreeNode* q)", r'''auto build=[](string line){stringstream ss(line);vector<string>v;string z;while(ss>>z)v.push_back(z);if(v.empty()||v[0]=="null")return (TreeNode*)nullptr;vector<TreeNode*>a(v.size(),nullptr);for(int i=0;i<(int)v.size();++i)if(v[i]!="null")a[i]=new TreeNode(stoi(v[i]));int j=1;for(int i=0;i<(int)v.size()&&j<(int)v.size();++i)if(a[i]){if(j<(int)v.size()&&v[j]!="null")a[i]->left=a[j];++j;if(j<(int)v.size()&&v[j]!="null")a[i]->right=a[j];++j;}return a[0];};string l1,l2;getline(cin,l1);getline(cin,l2);Solution x;cout<<(x.isSameTree(build(l1),build(l2))?"true":"false");'''),
87: ("bool isSubtree(TreeNode* root, TreeNode* subRoot)", r'''auto build=[](string line){stringstream ss(line);vector<string>v;string z;while(ss>>z)v.push_back(z);if(v.empty()||v[0]=="null")return (TreeNode*)nullptr;vector<TreeNode*>a(v.size(),nullptr);for(int i=0;i<(int)v.size();++i)if(v[i]!="null")a[i]=new TreeNode(stoi(v[i]));int j=1;for(int i=0;i<(int)v.size()&&j<(int)v.size();++i)if(a[i]){if(j<(int)v.size()&&v[j]!="null")a[i]->left=a[j];++j;if(j<(int)v.size()&&v[j]!="null")a[i]->right=a[j];++j;}return a[0];};string l1,l2;getline(cin,l1);getline(cin,l2);Solution x;cout<<(x.isSubtree(build(l1),build(l2))?"true":"false");'''),

88: ("TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q)", r'''string line;getline(cin,line);int pv,qv;cin>>pv>>qv;stringstream ss(line);vector<string>v;string z;while(ss>>z)v.push_back(z);TreeNode*root=nullptr;if(!v.empty()&&v[0]!="null"){vector<TreeNode*>a(v.size(),nullptr);for(int i=0;i<(int)v.size();++i)if(v[i]!="null")a[i]=new TreeNode(stoi(v[i]));int j=1;for(int i=0;i<(int)v.size()&&j<(int)v.size();++i)if(a[i]){if(j<(int)v.size()&&v[j]!="null")a[i]->left=a[j];++j;if(j<(int)v.size()&&v[j]!="null")a[i]->right=a[j];++j;}root=a[0];}TreeNode*p=root,*q=root;while(p&&p->val!=pv)p=pv<p->val?p->left:p->right;while(q&&q->val!=qv)q=qv<q->val?q->left:q->right;Solution x;TreeNode*ans=x.lowestCommonAncestor(root,p,q);if(ans)cout<<ans->val;'''),
89: ("vector<vector<int>> levelOrder(TreeNode* root)", r'''string line;getline(cin,line);stringstream ss(line);vector<string>v;string z;while(ss>>z)v.push_back(z);TreeNode*root=nullptr;if(!v.empty()&&v[0]!="null"){vector<TreeNode*>a(v.size(),nullptr);for(int i=0;i<(int)v.size();++i)if(v[i]!="null")a[i]=new TreeNode(stoi(v[i]));int j=1;for(int i=0;i<(int)v.size()&&j<(int)v.size();++i)if(a[i]){if(j<(int)v.size()&&v[j]!="null")a[i]->left=a[j];++j;if(j<(int)v.size()&&v[j]!="null")a[i]->right=a[j];++j;}root=a[0];}Solution x;auto out=x.levelOrder(root);for(auto&row:out){for(int i=0;i<(int)row.size();++i){if(i)cout<<" ";cout<<row[i];}cout<<endl;}'''),
90: ("vector<int> rightSideView(TreeNode* root)", r'''string line;getline(cin,line);stringstream ss(line);vector<string>v;string z;while(ss>>z)v.push_back(z);TreeNode*root=nullptr;if(!v.empty()&&v[0]!="null"){vector<TreeNode*>a(v.size(),nullptr);for(int i=0;i<(int)v.size();++i)if(v[i]!="null")a[i]=new TreeNode(stoi(v[i]));int j=1;for(int i=0;i<(int)v.size()&&j<(int)v.size();++i)if(a[i]){if(j<(int)v.size()&&v[j]!="null")a[i]->left=a[j];++j;if(j<(int)v.size()&&v[j]!="null")a[i]->right=a[j];++j;}root=a[0];}Solution x;auto out=x.rightSideView(root);for(int i=0;i<(int)out.size();++i){if(i)cout<<" ";cout<<out[i];}'''),
91: ("int goodNodes(TreeNode* root)", r'''string line;getline(cin,line);stringstream ss(line);vector<string>v;string z;while(ss>>z)v.push_back(z);TreeNode*root=nullptr;if(!v.empty()&&v[0]!="null"){vector<TreeNode*>a(v.size(),nullptr);for(int i=0;i<(int)v.size();++i)if(v[i]!="null")a[i]=new TreeNode(stoi(v[i]));int j=1;for(int i=0;i<(int)v.size()&&j<(int)v.size();++i)if(a[i]){if(j<(int)v.size()&&v[j]!="null")a[i]->left=a[j];++j;if(j<(int)v.size()&&v[j]!="null")a[i]->right=a[j];++j;}root=a[0];}Solution x;cout<<x.goodNodes(root);'''),
92: ("bool isValidBST(TreeNode* root)", r'''string line;getline(cin,line);stringstream ss(line);vector<string>v;string z;while(ss>>z)v.push_back(z);TreeNode*root=nullptr;if(!v.empty()&&v[0]!="null"){vector<TreeNode*>a(v.size(),nullptr);for(int i=0;i<(int)v.size();++i)if(v[i]!="null")a[i]=new TreeNode(stoi(v[i]));int j=1;for(int i=0;i<(int)v.size()&&j<(int)v.size();++i)if(a[i]){if(j<(int)v.size()&&v[j]!="null")a[i]->left=a[j];++j;if(j<(int)v.size()&&v[j]!="null")a[i]->right=a[j];++j;}root=a[0];}Solution x;cout<<(x.isValidBST(root)?"true":"false");'''),
93: ("int kthSmallest(TreeNode* root, int k)", r'''string line;getline(cin,line);int k;cin>>k;stringstream ss(line);vector<string>v;string z;while(ss>>z)v.push_back(z);TreeNode*root=nullptr;if(!v.empty()&&v[0]!="null"){vector<TreeNode*>a(v.size(),nullptr);for(int i=0;i<(int)v.size();++i)if(v[i]!="null")a[i]=new TreeNode(stoi(v[i]));int j=1;for(int i=0;i<(int)v.size()&&j<(int)v.size();++i)if(a[i]){if(j<(int)v.size()&&v[j]!="null")a[i]->left=a[j];++j;if(j<(int)v.size()&&v[j]!="null")a[i]->right=a[j];++j;}root=a[0];}Solution x;cout<<x.kthSmallest(root,k);'''),
94: ("TreeNode* buildTree(vector<int> preorder, vector<int> inorder)", r'''int n;cin>>n;vector<int>pre(n),in(n);for(int&i:pre)cin>>i;for(int&i:in)cin>>i;Solution x;TreeNode*root=x.buildTree(pre,in);vector<TreeNode*>q;if(root)q.push_back(root);for(int i=0;i<(int)q.size();++i){TreeNode*p=q[i];if(i)cout<<" ";cout<<p->val;if(p->left)q.push_back(p->left);if(p->right)q.push_back(p->right);}'''),
95: ("int maxPathSum(TreeNode* root)", r'''string line;getline(cin,line);stringstream ss(line);vector<string>v;string z;while(ss>>z)v.push_back(z);TreeNode*root=nullptr;if(!v.empty()&&v[0]!="null"){vector<TreeNode*>a(v.size(),nullptr);for(int i=0;i<(int)v.size();++i)if(v[i]!="null")a[i]=new TreeNode(stoi(v[i]));int j=1;for(int i=0;i<(int)v.size()&&j<(int)v.size();++i)if(a[i]){if(j<(int)v.size()&&v[j]!="null")a[i]->left=a[j];++j;if(j<(int)v.size()&&v[j]!="null")a[i]->right=a[j];++j;}root=a[0];}Solution x;cout<<x.maxPathSum(root);'''),
96: ("vector<string> serializeDeserialize(TreeNode* root)", r'''string line;getline(cin,line);stringstream ss(line);vector<string>v;string z;while(ss>>z)v.push_back(z);TreeNode*root=nullptr;if(!v.empty()&&v[0]!="null"){vector<TreeNode*>a(v.size(),nullptr);for(int i=0;i<(int)v.size();++i)if(v[i]!="null")a[i]=new TreeNode(stoi(v[i]));int j=1;for(int i=0;i<(int)v.size()&&j<(int)v.size();++i)if(a[i]){if(j<(int)v.size()&&v[j]!="null")a[i]->left=a[j];++j;if(j<(int)v.size()&&v[j]!="null")a[i]->right=a[j];++j;}root=a[0];}Solution x;auto out=x.serializeDeserialize(root);for(int i=0;i<(int)out.size();++i){if(i)cout<<endl;cout<<out[i];}'''),
97: ("vector<int> kthLargest(int k, vector<int> nums, vector<int> additions)", r'''string first;getline(cin,first);stringstream ss(first);int k;ss>>k;vector<int>nums;int x;while(ss>>x)nums.push_back(x);string second;getline(cin,second);stringstream as(second);vector<int>adds;while(as>>x)adds.push_back(x);Solution sol;auto out=sol.kthLargest(k,nums,adds);for(int i=0;i<(int)out.size();++i){if(i)cout<<" ";cout<<out[i];}'''),


98: ("int lastStoneWeight(vector<int> stones)", r'''int n;cin>>n;vector<int>v(n);for(int&i:v)cin>>i;Solution x;cout<<x.lastStoneWeight(v);'''),
99: ("vector<vector<int>> kClosest(vector<vector<int>> points, int k)", r'''int n;cin>>n;vector<vector<int>>p(n,vector<int>(2));for(auto&row:p)cin>>row[0]>>row[1];int k;cin>>k;Solution x;auto out=x.kClosest(p,k);for(auto&row:out){cout<<row[0]<<" "<<row[1]<<endl;}'''),
100: ("int findKthLargest(vector<int> nums, int k)", r'''int n;cin>>n;vector<int>v(n);for(int&i:v)cin>>i;int k;cin>>k;Solution x;cout<<x.findKthLargest(v,k);'''),
101: ("int leastInterval(vector<string> tasks, int n)", r'''string line;getline(cin>>ws,line);stringstream ss(line);vector<string>tasks;string task;while(ss>>task)tasks.push_back(task);int n;cin>>n;Solution x;cout<<x.leastInterval(tasks,n);'''),
102: ("vector<vector<int>> designTwitter(vector<vector<int>> operations)", r'''int n;cin>>n;vector<vector<int>>ops(n,vector<int>(3));for(auto&row:ops)cin>>row[0]>>row[1]>>row[2];Solution x;auto out=x.designTwitter(ops);for(auto&row:out){for(int i=0;i<(int)row.size();++i){if(i)cout<<" ";cout<<row[i];}cout<<endl;}'''),
103: ("vector<string> medianFinder(vector<vector<int>> operations)", r'''int q;cin>>q;vector<vector<int>>ops(q,vector<int>(2));for(auto &row:ops)cin>>row[0]>>row[1];Solution x;auto out=x.medianFinder(ops);for(size_t i=0;i<out.size();++i){if(i)cout<<"\n";cout<<out[i];}'''),
104: ("vector<vector<int>> subsets(vector<int> nums)", r'''int n;cin>>n;vector<int>a(n);for(int &v:a)cin>>v;Solution x;auto r=x.subsets(a);sort(r.begin(),r.end());for(size_t i=0;i<r.size();++i){if(i)cout<<"\n";if(r[i].empty()){cout<<"#";continue;}for(size_t j=0;j<r[i].size();++j){if(j)cout<<" ";cout<<r[i][j];}}'''),
105: ("vector<vector<int>> combinationSum(vector<int> candidates, int target)", r'''int n,target;cin>>n;vector<int>a(n);for(int &v:a)cin>>v;cin>>target;Solution x;auto r=x.combinationSum(a,target);for(auto &v:r)sort(v.begin(),v.end());sort(r.begin(),r.end());for(size_t i=0;i<r.size();++i){if(i)cout<<"\n";for(size_t j=0;j<r[i].size();++j){if(j)cout<<" ";cout<<r[i][j];}}'''),
106: ("vector<vector<int>> permute(vector<int> nums)", r'''int n;cin>>n;vector<int>a(n);for(int &v:a)cin>>v;Solution x;auto r=x.permute(a);sort(r.begin(),r.end());for(size_t i=0;i<r.size();++i){if(i)cout<<"\n";for(size_t j=0;j<r[i].size();++j){if(j)cout<<" ";cout<<r[i][j];}}'''),
107: ("vector<vector<int>> subsetsWithDup(vector<int> nums)", r'''int n;cin>>n;vector<int>a(n);for(int &v:a)cin>>v;Solution x;auto r=x.subsetsWithDup(a);sort(r.begin(),r.end());for(size_t i=0;i<r.size();++i){if(i)cout<<"\n";if(r[i].empty()){cout<<"#";continue;}for(size_t j=0;j<r[i].size();++j){if(j)cout<<" ";cout<<r[i][j];}}'''),

108: ("vector<vector<int>> combinationSum2(vector<int> candidates, int target)", r'''string line;getline(cin>>ws,line);stringstream ss(line);vector<int>a;int v;while(ss>>v)a.push_back(v);int target;cin>>target;Solution x;auto r=x.combinationSum2(a,target);for(size_t i=0;i<r.size();++i){if(i)cout<<"\n";for(size_t j=0;j<r[i].size();++j){if(j)cout<<" ";cout<<r[i][j];}}'''),
109: ("bool exist(vector<vector<char>> board, string word)", r'''int m,n;cin>>m>>n;vector<vector<char>>b(m,vector<char>(n));for(int i=0;i<m;i++){string row;cin>>row;for(int j=0;j<n;j++)b[i][j]=row[j];}string word;cin>>word;Solution x;cout<<(x.exist(b,word)?"true":"false");'''),
110: ("vector<vector<string>> partition(string s)", r'''string s;cin>>s;Solution x;auto r=x.partition(s);for(size_t i=0;i<r.size();++i){if(i)cout<<"\n";for(size_t j=0;j<r[i].size();++j){if(j)cout<<" ";cout<<r[i][j];}}'''),
111: ("vector<string> letterCombinations(string digits)", r'''string digits;cin>>digits;Solution x;auto r=x.letterCombinations(digits);for(size_t i=0;i<r.size();++i){if(i)cout<<"\n";cout<<r[i];}'''),
112: ("vector<vector<string>> solveNQueens(int n)", r'''int n;cin>>n;Solution x;auto r=x.solveNQueens(n);for(size_t i=0;i<r.size();++i){if(i)cout<<"\n";for(size_t j=0;j<r[i].size();++j){if(j)cout<<" ";cout<<r[i][j];}}'''),




113: ("vector<string> trie(vector<vector<string>> operations)", r'''int n;cin>>n;vector<vector<string>>ops(n,vector<string>(2));for(int i=0;i<n;i++)cin>>ops[i][0]>>ops[i][1];Solution x;auto r=x.trie(ops);for(size_t i=0;i<r.size();i++){if(i)cout<<"\n";cout<<r[i];}'''),
114: ("vector<string> wordDictionary(vector<vector<string>> operations)", r'''int n;cin>>n;vector<vector<string>>ops(n,vector<string>(2));for(int i=0;i<n;i++)cin>>ops[i][0]>>ops[i][1];Solution x;auto r=x.wordDictionary(ops);for(size_t i=0;i<r.size();i++){if(i)cout<<"\n";cout<<r[i];}'''),
115: ("vector<string> findWords(vector<vector<char>> board, vector<string> words)", r'''int m,n;cin>>m>>n;vector<vector<char>>b(m,vector<char>(n));for(int i=0;i<m;i++){string row;cin>>row;for(int j=0;j<n;j++)b[i][j]=row[j];}int w;cin>>w;vector<string>words(w);for(auto &s:words)cin>>s;Solution x;auto r=x.findWords(b,words);for(size_t i=0;i<r.size();i++){if(i)cout<<"\n";cout<<r[i];}'''),
116: ("int numIslands(vector<vector<char>> grid)", r'''int m,n;cin>>m>>n;vector<vector<char>>g(m,vector<char>(n));for(int i=0;i<m;i++){string row;cin>>row;for(int j=0;j<n;j++)g[i][j]=row[j];}Solution x;cout<<x.numIslands(g);'''),
117: ("Node* cloneGraph(Node* node)", r'''int n;cin>>n;vector<Node*>nodes(n+1);for(int i=1;i<=n;i++)nodes[i]=new Node(i);for(int i=1;i<=n;i++){int d;cin>>d;while(d--){int v;cin>>v;nodes[i]->neighbors.push_back(nodes[v]);}}Solution x;Node*root=n?x.cloneGraph(nodes[1]):nullptr;vector<Node*>copy(n+1);if(root){queue<Node*>q;q.push(root);copy[root->val]=root;while(!q.empty()){Node*u=q.front();q.pop();for(Node*v:u->neighbors)if(!copy[v->val]){copy[v->val]=v;q.push(v);}}}for(int i=1;i<=n;i++){if(i>1)cout<<"\n";if(copy[i])for(size_t j=0;j<copy[i]->neighbors.size();j++){if(j)cout<<" ";cout<<copy[i]->neighbors[j]->val;}}''')
,
118: ("int maxAreaOfIsland(vector<vector<int>> grid)", r'''int m,n;cin>>m>>n;auto g=vector<vector<int>>(m,vector<int>(n));for(auto&row:g)for(int&v:row)cin>>v;Solution x;cout<<x.maxAreaOfIsland(g);'''),
119: ("vector<vector<int>> pacificAtlantic(vector<vector<int>> heights)", r'''int m,n;cin>>m>>n;vector<vector<int>>g(m,vector<int>(n));for(auto&r:g)for(int&v:r)cin>>v;Solution x;auto a=x.pacificAtlantic(g);sort(a.begin(),a.end());for(size_t i=0;i<a.size();i++){if(i)cout<<"\n";cout<<a[i][0]<<" "<<a[i][1];}'''),
120: ("vector<vector<char>> solve(vector<vector<char>> board)", r'''int m,n;cin>>m>>n;vector<vector<char>>b(m,vector<char>(n));for(auto&r:b)for(char&v:r)cin>>v;Solution x;auto a=x.solve(b);for(size_t i=0;i<a.size();i++){if(i)cout<<"\n";for(size_t j=0;j<a[i].size();j++){if(j)cout<<" ";cout<<a[i][j];}}'''),
121: ("int orangesRotting(vector<vector<int>> grid)", r'''int m,n;cin>>m>>n;vector<vector<int>>g(m,vector<int>(n));for(auto&r:g)for(int&v:r)cin>>v;Solution x;cout<<x.orangesRotting(g);'''),
122: ("bool canFinish(int numCourses, vector<vector<int>> prerequisites)", r'''int n,m;cin>>n>>m;vector<vector<int>>p(m,vector<int>(2));for(auto&r:p)cin>>r[0]>>r[1];Solution x;cout<<(x.canFinish(n,p)?"true":"false");'''),
123: ("vector<int> findOrder(int numCourses, vector<vector<int>> prerequisites)", r'''int n,m;cin>>n>>m;vector<vector<int>>p(m,vector<int>(2));for(auto&r:p)cin>>r[0]>>r[1];Solution x;auto a=x.findOrder(n,p);for(size_t i=0;i<a.size();i++){if(i)cout<<" ";cout<<a[i];}'''),
124: ("int ladderLength(string beginWord, string endWord, vector<string> wordList)", r'''string b,e;int n;cin>>b>>e>>n;vector<string>w(n);for(auto&s:w)cin>>s;Solution x;cout<<x.ladderLength(b,e,w);'''),
125: ("int networkDelayTime(vector<vector<int>> times, int n, int k)", r'''int n,m,k;cin>>n>>m>>k;vector<vector<int>>t(m,vector<int>(3));for(auto&r:t)cin>>r[0]>>r[1]>>r[2];Solution x;cout<<x.networkDelayTime(t,n,k);'''),
126: ("int minCostConnectPoints(vector<vector<int>> points)", r'''int n;cin>>n;vector<vector<int>>p(n,vector<int>(2));for(auto&r:p)cin>>r[0]>>r[1];Solution x;cout<<x.minCostConnectPoints(p);'''),
127: ("int findCheapestPrice(int n, vector<vector<int>> flights, int src, int dst, int k)", r'''int n,m,s,d,k;cin>>n>>m>>s>>d>>k;vector<vector<int>>f(m,vector<int>(3));for(auto&r:f)cin>>r[0]>>r[1]>>r[2];Solution x;cout<<x.findCheapestPrice(n,f,s,d,k);'''),
128: ("int swimInWater(vector<vector<int>> grid)", r'''int n;cin>>n;vector<vector<int>>g(n,vector<int>(n));for(auto&r:g)for(int&v:r)cin>>v;Solution x;cout<<x.swimInWater(g);'''),
129: ("vector<string> findItinerary(vector<vector<string>> tickets)", r'''int n;cin>>n;vector<vector<string>>t(n,vector<string>(2));for(auto&r:t)cin>>r[0]>>r[1];Solution x;auto a=x.findItinerary(t);for(size_t i=0;i<a.size();i++){if(i)cout<<" ";cout<<a[i];}'''),
130: ("int climbStairs(int n)", r'''int n;cin>>n;Solution x;cout<<x.climbStairs(n);'''),
131: ("int minCostClimbingStairs(vector<int> cost)", r'''int n;cin>>n;vector<int>c(n);for(int&v:c)cin>>v;Solution x;cout<<x.minCostClimbingStairs(c);'''),
132: ("int rob(vector<int> nums)", r'''int n;cin>>n;vector<int>a(n);for(int&v:a)cin>>v;Solution x;cout<<x.rob(a);'''),
133: ("int rob(vector<int> nums)", r'''int n;cin>>n;vector<int>a(n);for(int&v:a)cin>>v;Solution x;cout<<x.rob(a);'''),
134: ("string longestPalindrome(string s)", r'''string s;cin>>s;Solution x;cout<<x.longestPalindrome(s);'''),
135: ("int countSubstrings(string s)", r'''string s;cin>>s;Solution x;cout<<x.countSubstrings(s);'''),
136: ("int numDecodings(string s)", r'''string s;cin>>s;Solution x;cout<<x.numDecodings(s);'''),
137: ("int coinChange(vector<int> coins, int amount)", r'''int n,amount;cin>>n;vector<int>c(n);for(int&v:c)cin>>v;cin>>amount;Solution x;cout<<x.coinChange(c,amount);'''),
138: ("int maxProduct(vector<int> nums)", r'''int n;cin>>n;vector<int>a(n);for(int&v:a)cin>>v;Solution x;cout<<x.maxProduct(a);'''),
139: ("bool wordBreak(string s, vector<string> wordDict)", r'''string s;int n;cin>>s>>n;vector<string>w(n);for(auto&v:w)cin>>v;Solution x;cout<<(x.wordBreak(s,w)?"true":"false");'''),
140: ("int lengthOfLIS(vector<int> nums)", r'''int n;cin>>n;vector<int>a(n);for(int&v:a)cin>>v;Solution x;cout<<x.lengthOfLIS(a);'''),
141: ("int uniquePaths(int m, int n)", r'''int m,n;cin>>m>>n;Solution x;cout<<x.uniquePaths(m,n);'''),
142: ("int longestCommonSubsequence(string text1, string text2)", r'''string a,b;cin>>a>>b;Solution x;cout<<x.longestCommonSubsequence(a,b);'''),
143: ("int minDistance(string word1, string word2)", r'''string a,b;cin>>a>>b;Solution x;cout<<x.minDistance(a,b);'''),
144: ("int maxCoins(vector<int> nums)", r'''int n;cin>>n;vector<int>a(n);for(int&v:a)cin>>v;Solution x;cout<<x.maxCoins(a);''')
}


# Language-specific typed signatures are derived from the canonical C++ API.
# C uses explicit owning view structs for array parameters/returns.
JAVA_TYPES = {
    "vector<vector<string>>":"List<List<String>>",
    "vector<vector<char>>":"List<List<Character>>",
    "vector<vector<int>>":"List<List<Integer>>",
    "vector<long long>":"List<Long>",
    "vector<string>":"List<String>",
    "vector<int>":"int[]",
    "string":"String",
    "long long":"long",
    "bool":"boolean",
    "int":"int",
    "unsigned int":"int",
    "double":"double",
"ListNode*":"ListNode",
    "TreeNode*":"TreeNode",
"RandomNode*":"RandomNode",
"Node*":"Node",
"vector<ListNode*>":"List<ListNode>",
"void":"void",
}
PY_TYPES = {
    "vector<vector<string>>":"List[List[str]]",
    "vector<vector<char>>":"List[List[str]]",
    "vector<vector<int>>":"List[List[int]]",
    "vector<long long>":"List[int]",
    "vector<string>":"List[str]",
    "vector<int>":"List[int]",
    "string":"str",
    "long long":"int",
    "bool":"bool",
    "int":"int",
    "unsigned int":"int",
    "double":"float",
"ListNode*":"Optional[ListNode]",
"TreeNode*":"Optional[TreeNode]",
"RandomNode*":"Optional[RandomNode]",
"Node*":"Optional[Node]",
"vector<ListNode*>":"List[Optional[ListNode]]",
"void":"None",
}
C_TYPES = {
    "vector<vector<string>>":"StringMatrix",
    "vector<vector<char>>":"CharMatrix",
    "vector<vector<int>>":"IntMatrix",
    "vector<long long>":"LongArray",
    "vector<string>":"StringArray",
    "vector<int>":"IntArray",
    "string":"char *",
    "long long":"long long",
    "bool":"int",
    "int":"int",
    "unsigned int":"unsigned int",
    "double":"double",
"ListNode*":"ListNode *",
"TreeNode*":"TreeNode *",
"RandomNode*":"RandomNode *",
"Node*":"Node *",
"vector<ListNode*>":"ListNodeArray",
"void":"void",
}

def _split_signature(signature: str):
    result, rest = signature.split(" ", 1)
    # Return types containing spaces (long long, vector<...>) need longest-match.
    for candidate in sorted(JAVA_TYPES, key=len, reverse=True):
        if signature.startswith(candidate + " "):
            result = candidate
            rest = signature[len(candidate) + 1:]
            break
    name, args_text = rest.split("(", 1)
    args_text = args_text.rsplit(")", 1)[0]
    args = []
    if args_text.strip():
        for item in args_text.split(","):
            typ, arg_name = item.strip().rsplit(" ", 1)
            args.append((typ.strip(), arg_name.strip()))
    return result, name.strip(), args

def _translate_signature(signature: str, language: str) -> str:
    ret, name, args = _split_signature(signature)
    mapping = {"java": JAVA_TYPES, "python": PY_TYPES, "c": C_TYPES}[language]
    converted = ", ".join(mapping[t] + (" " if language != "python" else ": ") +
                          (n if language != "python" else n + ("" if mapping[t] == "str" else "")) +
                          ("" if language != "python" else "") for t, n in args)
    if language == "python":
        # Python annotations are kept on each argument; return annotation is explicit.
        converted = ", ".join(n + ": " + mapping[t] for t, n in args)
        return "def " + name + "(self, " + converted + ") -> " + mapping[ret] + ":"
    if language == "java":
        return "public " + mapping[ret] + " " + name + "(" + converted + ")"
    return mapping[ret] + " " + name + "(" + converted + ")"

def starter(language: str, problem_index: int) -> str:
    if problem_index not in CPP:
        raise AdvancedRunnerError("Typed method template is not available for this problem.")
    signature = CPP[problem_index][0]
    if problem_index == 45:
        cpp_note = "// operations: [1,value]=push, [2]=pop, [3]=top, [4]=getMin; return top/getMin outputs in order.\n    "
        comment_note = "# operations: [1,value]=push, [2]=pop, [3]=top, [4]=getMin; return top/getMin outputs in order.\n    "
        c_note = "/* operations: [1,value]=push, [2]=pop, [3]=top, [4]=getMin; return top/getMin outputs in order. */\n"
    elif problem_index == 103:
        cpp_note = "// operations: [1,value]=add number, [2,0]=emit current median; returns median strings in query order.\n    "
        comment_note = "# operations: [1,value]=add number, [2,0]=emit current median; returns median strings in query order.\n    "
        c_note = "/* operations: [1,value]=add number, [2,0]=emit current median; returns median strings in query order. */\n"
    elif problem_index == 109:
        cpp_note = "// Input: row count, column count, compact grid rows, then target word.\n    "
        comment_note = "# Input: row count, column count, compact grid rows, then target word.\n    "
        c_note = "/* Input: row count, column count, compact grid rows, then target word. */\n"
    elif problem_index == 113:
        cpp_note = "// Wrapper input: insert word | search word | startsWith prefix; emits booleans for query operations.\n    "
        comment_note = "# Wrapper input: insert word | search word | startsWith prefix; emits booleans for query operations.\n    "
        c_note = "/* Wrapper input: insert word | search word | startsWith prefix; emits booleans for query operations. */\n"
    elif problem_index == 114:
        cpp_note = "// Wrapper input: addWord word | search pattern; dot matches any character. Emits search booleans.\n    "
        comment_note = "# Wrapper input: addWord word | search pattern; dot matches any character. Emits search booleans.\n    "
        c_note = "/* Wrapper input: addWord word | search pattern; dot matches any character. Emits search booleans. */\n"
    elif problem_index == 117:
        cpp_note = "// Graph input: node count, then one row per node: degree followed by neighbor labels.\n    "
        comment_note = "# Graph input: node count, then one row per node: degree followed by neighbor labels.\n    "
        c_note = "/* Graph input: node count, then one row per node: degree followed by neighbor labels. */\n"
    elif problem_index == 118:
        cpp_note = "// Input: row count, column count, then the integer grid.\n    "
        comment_note = "# Input: row count, column count, then the integer grid.\n    "
        c_note = "/* Input: row count, column count, then the integer grid. */\n"
    elif problem_index == 119:
        cpp_note = "// Input: row count, column count, then heights; returns Pacific/Atlantic-reachable coordinates.\n    "
        comment_note = "# Input: row count, column count, then heights; returns Pacific/Atlantic-reachable coordinates.\n    "
        c_note = "/* Input: row count, column count, then heights; returns Pacific/Atlantic-reachable coordinates. */\n"
    elif problem_index == 120:
        cpp_note = "// Input: row count, column count, then compact X/O rows; returns the transformed board.\n    "
        comment_note = "# Input: row count, column count, then compact X/O rows; returns the transformed board.\n    "
        c_note = "/* Input: row count, column count, then compact X/O rows; returns the transformed board. */\n"
    elif problem_index == 121:
        cpp_note = "// Input: row count, column count, then the 0/1/2 orange grid.\n    "
        comment_note = "# Input: row count, column count, then the 0/1/2 orange grid.\n    "
        c_note = "/* Input: row count, column count, then the 0/1/2 orange grid. */\n"
    elif problem_index == 122:
        cpp_note = "// Input: course count, prerequisite-pair count, then prerequisite pairs.\n    "
        comment_note = "# Input: course count, prerequisite-pair count, then prerequisite pairs.\n    "
        c_note = "/* Input: course count, prerequisite-pair count, then prerequisite pairs. */\n"
    else:
        cpp_note = comment_note = c_note = ""
    if language == "cpp":
        return "#include <bits/stdc++.h>\nusing namespace std;\n\nstruct ListNode { int val; ListNode *next; ListNode(int x=0):val(x),next(nullptr){} };\nstruct RandomNode { int val; RandomNode *next,*random; RandomNode(int x=0):val(x),next(nullptr),random(nullptr){} };\nstruct TreeNode { int val; TreeNode *left,*right; TreeNode(int x=0):val(x),left(nullptr),right(nullptr){} };\nstruct Node { int val; vector<Node*> neighbors; Node(int v=0):val(v){} };\nstatic ListNode* makeList(const vector<int>& v){ListNode d;ListNode*t=&d;for(int x:v){t->next=new ListNode(x);t=t->next;}return d.next;}\nstatic void printList(ListNode*h){bool f=true;while(h){if(!f)cout.put(32);f=false;cout<<h->val;h=h->next;}}\n\nclass Solution {\npublic:\n    " + cpp_note + signature + " {\n        // TODO: implement this method\n    }\n};"
    if language == "java":
        method = _translate_signature(signature, language)
        return "import java.util.*;\n\nclass ListNode { int val; ListNode next; ListNode(int x){val=x;} }\nclass RandomNode { int val; RandomNode next,random; RandomNode(int x){val=x;} }\nclass TreeNode { int val; TreeNode left,right; TreeNode(int x){val=x;} }\nclass Node { public int val; public List<Node> neighbors=new ArrayList<>(); Node(int v){val=v;} }\n\nclass Solution {\n    " + ("// operations: [1,value]=push, [2]=pop, [3]=top, [4]=getMin; return top/getMin outputs in order.\n    " if problem_index == 45 else "") + method + " {\n        // TODO: implement this method\n        " + _java_default(_split_signature(signature)[0]) + "\n    }\n}"
    if language == "python":
        method = _translate_signature(signature, language)
        return "from typing import List, Optional\n\nclass ListNode:\n    def __init__(self, val=0, next=None): self.val, self.next = val, next\nclass RandomNode:\n    def __init__(self, val=0, next=None, random=None): self.val, self.next, self.random = val, next, random\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None): self.val, self.left, self.right = val, left, right\nclass Node:\n    def __init__(self, val=0, neighbors=None): self.val, self.neighbors = val, (neighbors or [])\n\ndef _build_list(values):\n    dummy=ListNode(); tail=dummy\n    for value in values: tail.next=ListNode(value); tail=tail.next\n    return dummy.next\n\ndef _list_values(head):\n    values=[]\n    while head: values.append(head.val); head=head.next\n    return values\n\ndef _build_tree(line):\n    tokens=line.split()\n    if not tokens or tokens[0].lower() in (\"null\", \"none\", \"#\"): return None\n    root=TreeNode(int(tokens[0])); q=[root]; i=1\n    for node in q:\n        if i<len(tokens) and tokens[i].lower() not in (\"null\", \"none\", \"#\"): node.left=TreeNode(int(tokens[i])); q.append(node.left)\n        i+=1\n        if i<len(tokens) and tokens[i].lower() not in (\"null\", \"none\", \"#\"): node.right=TreeNode(int(tokens[i])); q.append(node.right)\n        i+=1\n    return root\n\nclass Solution:\n    " + comment_note + method + "\n        # TODO: implement this method\n        " + _python_default(_split_signature(signature)[0]) + "\n"
    if language == "c":
        method = _translate_signature(signature, language)
        return ("#include <stdbool.h>\n#include <stddef.h>\n#include <stdlib.h>\n#include <string.h>\n#include <ctype.h>\n"
                "typedef struct { int *data; int size; } IntArray;\n"
                "typedef struct { long long *data; int size; } LongArray;\n"
                "typedef struct { char **data; int size; } StringArray;\n"
                "typedef struct { char *data; int size; } CharArray;\n"
                "typedef struct { CharArray *data; int size; } CharMatrix;\n"
                "typedef struct { IntArray *data; int size; } IntMatrix;\n"
                "typedef struct { StringArray *data; int size; } StringMatrix;\ntypedef struct ListNode { int val; struct ListNode *next; } ListNode;\ntypedef struct RandomNode { int val; struct RandomNode *next,*random; } RandomNode;\ntypedef struct TreeNode { int val; struct TreeNode *left,*right; } TreeNode;\ntypedef struct Node { int val; struct Node **neighbors; int neighborsSize; } Node;\ntypedef struct { ListNode **data; int size; } ListNodeArray;\n\n"
                "/* Implement the typed function below. Array arguments are passed by value as views. */\n"
                + c_note + method + " {\n    " + _c_default(_split_signature(signature)[0]) + "\n}\n")
    raise AdvancedRunnerError("Choose C, C++, Java, or Python.")

def _java_default(ret):
    return {"bool":"return false;","int":"return 0;","long long":"return 0L;","double":"return 0.0;","string":'return "";',"ListNode*":"return null;","TreeNode*":"return null;","RandomNode*":"return null;","Node*":"return null;","void":"return;", "vector<int>":"return new int[0];","vector<long long>":"return new ArrayList<>();","vector<string>":"return new ArrayList<>();","vector<vector<int>>":"return new ArrayList<>();","vector<vector<string>>":"return new ArrayList<>();","vector<vector<char>>":"return new ArrayList<>();"}[ret]

def _python_default(ret):
    return {"bool":"return False","int":"return 0","long long":"return 0","double":"return 0.0","string":"return \"\"","ListNode*":"return None","TreeNode*":"return None","RandomNode*":"return None","Node*":"return None","void":"return None","vector<int>":"return []","vector<long long>":"return []","vector<string>":"return []","vector<vector<int>>":"return []","vector<vector<string>>":"return []","vector<vector<char>>":"return []"}[ret]

def _c_default(ret):
    return {"bool":"return 0;","int":"return 0;","long long":"return 0;","double":"return 0.0;","string":"return NULL;" ,"ListNode*":"return NULL;","TreeNode*":"return NULL;","RandomNode*":"return NULL;","Node*":"return NULL;","void":"return;","vector<int>":"return (IntArray){NULL, 0};","vector<long long>":"return (LongArray){NULL, 0};","vector<string>":"return (StringArray){NULL, 0};","vector<vector<int>>":"return (IntMatrix){NULL, 0};","vector<vector<string>>":"return (StringMatrix){NULL, 0};","vector<vector<char>>":"return (CharMatrix){NULL, 0};"}[ret]



# Python stdin adapters. Each adapter mirrors the corresponding canonical C++
# driver's input shape and output normalization.
PYTHON_DRIVERS = {
0: 's = data.strip(); out = "YES" if sol.isPalindrome(s) else "NO"',
1: 's = data.strip(); r = sol.countVowelsConsonants(s); out = f"{r[0]} {r[1]}"',
2: 'n = int(data.strip()); out = str(sol.factorial(n))',
3: 'n = int(data.strip()); out = str(sol.fib(n))',
4: 'n = int(data.strip()); out = "YES" if sol.isPrime(n) else "NO"',
5: 'a,b = map(int, data.split()); r = sol.gcdLcm(a,b); out = f"{r[0]} {r[1]}"',
6: 'n = int(data.strip()); out = "YES" if sol.isArmstrong(n) else "NO"',
7: 'n = int(data.strip()); r = sol.digitSumReverse(n); out = f"{r[0]} {r[1]}"',
8: 'v = list(map(int, data.split())); n=v[0]; out=str(sol.secondLargest(v[1:1+n]))',
9: 's = data.strip(); out = sol.charFrequency(s)',
10: 'a,b = data.splitlines()[:2]; out = "YES" if sol.isAnagram(a,b) else "NO"',
11: 'v=list(map(int,data.split())); n,k=v[:2]; out=" ".join(map(str,sol.rotateLeft(v[2:2+n],k)))',
12: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.missingNumber(n,v[1:]))',
13: 'v=list(map(int,data.split())); n,target=v[:2]; out="YES" if sol.hasPairSum(v[2:2+n],target) else "NO"',
14: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.maxSubArray(v[1:1+n]))',
15: 'n=int(data.strip()); out=str(sol.toBinary(n))',
16: 'n=int(data.strip()); out="\\n".join(" ".join(map(str,row)) for row in sol.generate(n))',
17: 'v=list(map(int,data.split())); n=v[0]; a=[v[1+i*n:1+(i+1)*n] for i in range(n)]; r=sol.diagonalSums(a); out=f"{r[0]} {r[1]}"',
18: 's=data.strip(); r=sol.wordCountLongest(s); out=f"{r[0]} {r[1]}"',
19: 'v=list(map(int,data.split())); n=v[0]; out=" ".join(map(str,sol.removeDuplicates(v[1:1+n])))',
20: 's=data.strip(); out="YES" if sol.isValid(s) else "NO"',
21: 's=data.strip(); out=str(sol.romanToInt(s))',
22: 'v=list(map(int,data.split())); n,target=v[:2]; out=str(sol.searchPosition(v[2:2+n],target))',
23: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.bubbleSortSwaps(v[1:1+n]))',
24: 'v=data.split(); n=int(v[0]); r=sol.longestCommonPrefix(v[1:1+n]); out=r if r else "-1"',
25: 'v=list(map(int,data.split())); n,target=v[:2]; out=" ".join(map(str,sol.twoSum(v[2:2+n],target)))',
26: 'v=list(map(int,data.split())); n=v[0]; out="true" if sol.containsDuplicate(v[1:1+n]) else "false"',
27: 'a,b=data.splitlines()[:2]; out="true" if sol.isAnagram(a,b) else "false"',
28: 'v=data.split(); n=int(v[0]); r=sol.groupAnagrams(v[1:1+n]); out="\\n".join(" ".join(row) for row in r)',
29: 'v=list(map(int,data.split())); n,k=v[:2]; out=" ".join(map(str,sol.topKFrequent(v[2:2+n],k)))',
30: 'v=list(map(int,data.split())); n=v[0]; out=" ".join(map(str,sol.productExceptSelf(v[1:1+n])))',
31: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.longestConsecutive(v[1:1+n]))',
32: 'v=list(map(int,data.split())); n,target=v[:2]; out=str(sol.search(v[2:2+n],target))',
33: 'v=list(map(int,data.split())); m,n,target=v[:3]; a=[v[3+i*n:3+(i+1)*n] for i in range(m)]; out="YES" if sol.searchMatrix(a,target) else "NO"',
34: 'v=list(map(int,data.split())); n,h=v[:2]; out=str(sol.minEatingSpeed(v[2:2+n],h))',
35: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.findMin(v[1:1+n]))',
36: 'v=list(map(int,data.split())); n,target=v[:2]; out=str(sol.search(v[2:2+n],target))',
37: 'lines=data.splitlines(); n=int(lines[0]); ops=[line.split() for line in lines[1:1+n]]; out="\\n".join(sol.timeMap(ops))',
38: 'v=list(map(int,data.split())); n,m=v[:2]; a=v[2:2+n]; b=v[2+n:2+n+m]; out=format(sol.findMedianSortedArrays(a,b), ".12g")',
39: 's=data.rstrip("\\n"); out="true" if sol.isPalindrome(s) else "false"',
40: 'v=list(map(int,data.split())); n,target=v[:2]; out=" ".join(map(str,sol.twoSum(v[2:2+n],target)))',
41: 'v=list(map(int,data.split())); n=v[0]; r=sol.threeSum(v[1:1+n]); out="\\n".join(" ".join(map(str,row)) for row in r)',
42: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.maxArea(v[1:1+n]))',
43: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.trap(v[1:1+n]))',
44: 's=data.rstrip("\\n"); out="true" if sol.isValid(s) else "false"',
45: 'lines=data.splitlines(); q=int(lines[0]); ops=[];\n    for line in lines[1:1+q]:\n        p=line.split(); ops.append([{"push":1,"pop":2,"top":3,"getMin":4}[p[0]], int(p[1]) if len(p)>1 else 0])\n    r=sol.minStack(ops); out="\\n".join(map(str,r))',
46: 'v=data.split(); n=int(v[0]); out=str(sol.evalRPN(v[1:1+n]))',
47: 'n=int(data.strip()); out="\\n".join(sol.generateParenthesis(n))',
48: 'v=list(map(int,data.split())); n=v[0]; out=" ".join(map(str,sol.dailyTemperatures(v[1:1+n])))',
49: 'v=list(map(int,data.split())); n,target=v[:2]; p=v[2:2+n]; s=v[2+n:2+2*n]; out=str(sol.carFleet(target,p,s))',
50: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.largestRectangleArea(v[1:1+n]))',
51: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.maxProfit(v[1:1+n]))',
52: 'lines=data.splitlines(); first=lines[0] if lines else ""; s=(lines[1] if len(lines)>1 else "") if first.isdigit() else first; out=str(sol.lengthOfLongestSubstring(s))',
52: 'lines=data.splitlines(); s=lines[0] if lines else ""; s=lines[1] if len(lines)>1 and lines[0].isdigit() and len(lines[1])==int(lines[0]) else s; out=str(sol.lengthOfLongestSubstring(s))',
53: 'lines=data.splitlines(); s=lines[0] if lines else ""; k=int(lines[1]); out=str(sol.characterReplacement(s,k))',
54: 'lines=data.splitlines(); s1,s2=lines[:2]; out="true" if sol.checkInclusion(s1,s2) else "false"',
55: 'lines=data.splitlines(); s,t=lines[:2]; out=sol.minWindow(s,t)',
56: 'v=list(map(int,data.split())); n,k=v[:2]; out=" ".join(map(str,sol.maxSlidingWindow(v[2:2+n],k)))',
57: 'v=list(map(int,data.split())); n=v[0]; a=[v[1+2*i:3+2*i] for i in range(n)]; b=v[1+2*n:3+2*n]; out="\\n".join(" ".join(map(str,row)) for row in sol.insert(a,b))',
58: 'v=list(map(int,data.split())); n=v[0]; a=[v[1+2*i:3+2*i] for i in range(n)]; out="\\n".join(" ".join(map(str,row)) for row in sol.merge(a))',
59: 'v=list(map(int,data.split())); n=v[0]; a=[v[1+2*i:3+2*i] for i in range(n)]; out=str(sol.eraseOverlapIntervals(a))',
60: 'v=list(map(int,data.split())); n=v[0]; a=[v[1+2*i:3+2*i] for i in range(n)]; out=str(sol.findMinArrowShots(a))',
61: 'v=list(map(int,data.split())); n,m=v[:2]; p=2; a=[v[p+2*i:p+2*i+2] for i in range(n)]; p+=2*n; b=[v[p+2*i:p+2*i+2] for i in range(m)]; out="\\n".join(" ".join(map(str,row)) for row in sol.intervalIntersection(a,b))',
62: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.maxSubArray(v[1:1+n]))',
63:'v=list(map(int,data.split())); n=v[0]; out="true" if sol.canJump(v[1:1+n]) else "false"',
64:'v=list(map(int,data.split())); n=v[0]; out=str(sol.jump(v[1:1+n]))',
65:'v=list(map(int,data.split())); n=v[0]; out=str(sol.canCompleteCircuit(v[1:1+n],v[1+n:1+2*n]))',
66:'v=list(map(int,data.split())); n,k=v[:2]; out="true" if sol.isNStraightHand(v[2:2+n],k) else "false"',
67:'s=data.rstrip("\\n"); out=" ".join(map(str,sol.partitionLabels(s)))',
68: "v=list(map(int,data.split())); n=v[0]; head=_build_list(v[1:1+n]); out=\" \".join(map(str,_list_values(sol.reverseList(head))))",
69: "v=list(map(int,data.split())); n,m=v[:2]; a=_build_list(v[2:2+n]); b=_build_list(v[2+n:2+n+m]); out=\" \".join(map(str,_list_values(sol.mergeTwoLists(a,b))))",
70: "v=list(map(int,data.split())); n,pos=v[:2]; nodes=[ListNode(x) for x in v[2:2+n]]; [setattr(nodes[i],\"next\",nodes[i+1]) for i in range(n-1)];\n    if n and 0<=pos<n: nodes[-1].next=nodes[pos]\n    head=nodes[0] if n else None; out=\"true\" if sol.hasCycle(head) else \"false\"",
71: "v=list(map(int,data.split())); n=v[0]; head=_build_list(v[1:1+n]); sol.reorderList(head); out=\" \".join(map(str,_list_values(head)))",
72: "v=list(map(int,data.split())); n,k=v[:2]; head=_build_list(v[2:2+n]); out=\" \".join(map(str,_list_values(sol.removeNthFromEnd(head,k))))",73: 'v=list(map(int,data.split())); n=v[0]; pairs=[v[1+2*i:3+2*i] for i in range(n)]; nodes=[RandomNode(x) for x,_ in pairs]\n    for i,(_,p) in enumerate(pairs):\n        if i+1<n: nodes[i].next=nodes[i+1]\n        if 0<=p<n: nodes[i].random=nodes[p]\n    z=sol.copyRandomList(nodes[0] if n else None);\n    if n: nodes[0].val+=1000000\n    copied=[]; cur=z\n    while cur: copied.append(cur); cur=cur.next\n    out=" ".join(f"{node.val}:{next((j for j,x in enumerate(copied) if x is node.random),-1)}" for node in copied)',
74: 'v=list(map(int,data.split())); n,m=v[:2]; out=" ".join(map(str,_list_values(sol.addTwoNumbers(_build_list(v[2:2+n]),_build_list(v[2+n:2+n+m])))))',
75: 'lines=data.splitlines(); cap,q=map(int,lines[0].split()); ops=[]\n    for line in lines[1:1+q]:\n        p=line.split(); ops.append([1,int(p[1]),int(p[2])] if p[0]=="put" else [0,int(p[1]),0])\n    out=" ".join(map(str,sol.lruCache(cap,ops)))',
76: 'v=list(map(int,data.split())); k=v[0]; p=1; lists=[]\n    for _ in range(k):\n        n=v[p];p+=1;lists.append(_build_list(v[p:p+n]));p+=n\n    out=" ".join(map(str,_list_values(sol.mergeKLists(lists))))',
77: 'v=list(map(int,data.split())); n,k=v[:2]; out=" ".join(map(str,_list_values(sol.reverseKGroup(_build_list(v[2:2+n]),k))))',
78: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.singleNumber(v[1:1+n]))',
79: 'n=int(data.strip()); out=str(sol.hammingWeight(n))',
80: 'n=int(data.strip()); out=" ".join(map(str,sol.countBits(n)))',
81: 'a,b=map(int,data.split()); out=str(sol.getSum(a,b))',
82: 'v=list(map(int,data.split())); n=v[0]; nodes=[TreeNode(x) for x in v[1:1+n]]; [setattr(nodes[i],"left",nodes[2*i+1]) for i in range(n) if 2*i+1<n]; [setattr(nodes[i],"right",nodes[2*i+2]) for i in range(n) if 2*i+2<n]; root=sol.invertTree(nodes[0] if n else None); q=[root] if root else []; vals=[]\n    while q:\n        node=q.pop(0); vals.append(node.val)\n        if node.left: q.append(node.left)\n        if node.right: q.append(node.right)\n    out=" ".join(map(str,vals))',

83: 'root=_build_tree(data.splitlines()[0] if data.splitlines() else ""); out=str(sol.maxDepth(root))',
84: 'root=_build_tree(data.splitlines()[0] if data.splitlines() else ""); out=str(sol.diameterOfBinaryTree(root))',
85: 'root=_build_tree(data.splitlines()[0] if data.splitlines() else ""); out="true" if sol.isBalanced(root) else "false"',
86: 'lines=data.splitlines(); out="true" if sol.isSameTree(_build_tree(lines[0] if lines else ""),_build_tree(lines[1] if len(lines)>1 else "")) else "false"',
87: 'lines=data.splitlines(); out="true" if sol.isSubtree(_build_tree(lines[0] if lines else ""),_build_tree(lines[1] if len(lines)>1 else "")) else "false"',

88: 'lines=data.splitlines(); vals=list(map(int,lines[1].split())); root=_build_tree(lines[0]); find=lambda n,v: None if n is None else (n if n.val==v else (find(n.left,v) or find(n.right,v))); ans=sol.lowestCommonAncestor(root,find(root,vals[0]),find(root,vals[1])); out=str(ans.val) if ans else ""',
89: 'root=_build_tree(data.splitlines()[0] if data.splitlines() else ""); out="\\n".join(" ".join(map(str,row)) for row in sol.levelOrder(root))',
90: 'root=_build_tree(data.splitlines()[0] if data.splitlines() else ""); out=" ".join(map(str,sol.rightSideView(root)))',
91: 'root=_build_tree(data.splitlines()[0] if data.splitlines() else ""); out=str(sol.goodNodes(root))',
92: 'root=_build_tree(data.splitlines()[0] if data.splitlines() else ""); out="true" if sol.isValidBST(root) else "false"',

93: 'lines=data.splitlines(); root=_build_tree(lines[0]); k=int(lines[1]); out=str(sol.kthSmallest(root,k))',
94: 'lines=data.splitlines(); n=int(lines[0]); pre=list(map(int,lines[1].split())); ino=list(map(int,lines[2].split())); root=sol.buildTree(pre,ino); q=[root] if root else []; vals=[]; i=0\n    while i<len(q): node=q[i]; i+=1; vals.append(node.val); q.extend([x for x in (node.left,node.right) if x])\n    out=" ".join(map(str,vals))',
95: 'root=_build_tree(data.splitlines()[0] if data.splitlines() else ""); out=str(sol.maxPathSum(root))',
96: 'root=_build_tree(data.splitlines()[0] if data.splitlines() else ""); out="\\n".join(sol.serializeDeserialize(root))',
97: 'lines=data.splitlines(); first=list(map(int,lines[0].split())); k=first[0]; nums=first[1:]; adds=list(map(int,lines[1].split())) if len(lines)>1 and lines[1].strip() else []; out=" ".join(map(str,sol.kthLargest(k,nums,adds)))',


98: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.lastStoneWeight(v[1:1+n]))',
99: 'lines=data.splitlines(); n=int(lines[0]); points=[list(map(int,x.split())) for x in lines[1:n+1]]; k=int(lines[n+1]); out="\\n".join(" ".join(map(str,row)) for row in sol.kClosest(points,k))',
100: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.findKthLargest(v[1:n+1],v[n+1]))',
101: 'lines=data.splitlines(); tasks=lines[0].split(); cooldown=int(lines[1]); out=str(sol.leastInterval(tasks,cooldown))',
102: 'lines=data.splitlines(); n=int(lines[0]); ops=[list(map(int,x.split())) for x in lines[1:n+1]]; out="\\n".join(" ".join(map(str,row)) for row in sol.designTwitter(ops))',
103: 'v=list(map(int,data.split()));q=v[0];ops=[[v[1+2*i],v[2+2*i]] for i in range(q)];out="\\n".join(sol.medianFinder(ops))',
104: 'v=list(map(int,data.split()));n=v[0];r=sorted(sol.subsets(v[1:1+n]));out="\\n".join(" ".join(map(str,row)) if row else "#" for row in r)',
105: 'v=list(map(int,data.split()));n=v[0];target=v[n+1];r=sorted([sorted(row) for row in sol.combinationSum(v[1:n+1],target)]);out="\\n".join(" ".join(map(str,row)) for row in r)',
106: 'v=list(map(int,data.split()));n=v[0];r=sorted(sol.permute(v[1:1+n]));out="\\n".join(" ".join(map(str,row)) for row in r)',
107: 'v=list(map(int,data.split()));n=v[0];r=sorted(sol.subsetsWithDup(v[1:1+n]));out="\\n".join(" ".join(map(str,row)) if row else "#" for row in r)',

108: 'lines=data.splitlines(); candidates=list(map(int,lines[0].split())); target=int(lines[1]); r=sol.combinationSum2(candidates,target); out="\\n".join(" ".join(map(str,row)) for row in r)',
109: 'lines=data.split(); m,n=map(int,lines[:2]); board=[list(row) for row in lines[2:2+m]]; word=lines[2+m]; out="true" if sol.exist(board,word) else "false"',110: 's=data.strip(); r=sol.partition(s); out="\\n".join(" ".join(row) for row in r)',
111: 'digits=data.strip(); out="\\n".join(sol.letterCombinations(digits))',
112: 'n=int(data.strip()); r=sol.solveNQueens(n); out="\\n".join(" ".join(board) for board in r)',




113: 'lines=data.splitlines(); n=int(lines[0]); ops=[line.split() for line in lines[1:n+1]]; out="\\n".join(sol.trie(ops))',
114: 'lines=data.splitlines(); n=int(lines[0]); ops=[line.split() for line in lines[1:n+1]]; out="\\n".join(sol.wordDictionary(ops))',
115: 'lines=data.split(); m,n=map(int,lines[:2]); board=[list(row) for row in lines[2:2+m]]; w=int(lines[2+m]); words=lines[3+m:3+m+w]; out="\\n".join(sol.findWords(board,words))',
116: 'lines=data.split(); m,n=map(int,lines[:2]); grid=[list(row) for row in lines[2:2+m]]; out=str(sol.numIslands(grid))',
117: 'lines=data.splitlines(); n=int(lines[0]); rows=[list(map(int,lines[i+1].split())) for i in range(n)]; nodes={i:Node(i) for i in range(1,n+1)}; [setattr(nodes[i],"neighbors",[nodes[v] for v in rows[i-1][1:]]) for i in range(1,n+1)]; root=sol.cloneGraph(nodes[1]) if n else None; copies={root.val:root} if root else {}; q=[root] if root else []; [(copies.setdefault(v.val,v),q.append(v)) for u in q for v in u.neighbors if v.val not in copies]; out="\\n".join(" ".join(str(v.val) for v in copies[i].neighbors) if i in copies else "" for i in range(1,n+1))'
,
118: 'lines=list(map(int,data.split())); m,n=lines[:2]; grid=[lines[2+i*n:2+(i+1)*n] for i in range(m)]; out=str(sol.maxAreaOfIsland(grid))',
119: 'lines=list(map(int,data.split())); m,n=lines[:2]; grid=[lines[2+i*n:2+(i+1)*n] for i in range(m)]; out="\\n".join(" ".join(map(str,row)) for row in sorted(sol.pacificAtlantic(grid)))',
120: 'lines=data.split(); m,n=map(int,lines[:2]); board=[list(row) for row in lines[2:2+m]]; ans=sol.solve(board); out="\\n".join(" ".join(row) for row in ans)',
121: 'lines=list(map(int,data.split())); m,n=lines[:2]; grid=[lines[2+i*n:2+(i+1)*n] for i in range(m)]; out=str(sol.orangesRotting(grid))',
122: 'lines=list(map(int,data.split())); n,m=lines[:2]; pre=[lines[2+2*i:4+2*i] for i in range(m)]; out="true" if sol.canFinish(n,pre) else "false"',
123: 'v=list(map(int,data.split())); n,m=v[:2]; p=[v[2+2*i:4+2*i] for i in range(m)]; out=" ".join(map(str,sol.findOrder(n,p)))',
124: 'lines=data.split(); b,e=lines[:2]; n=int(lines[2]); out=str(sol.ladderLength(b,e,lines[3:3+n]))',
125: 'v=list(map(int,data.split())); n,m,k=v[:3]; times=[v[3+3*i:6+3*i] for i in range(m)]; out=str(sol.networkDelayTime(times,n,k))',
126: 'v=list(map(int,data.split())); n=v[0]; points=[v[1+2*i:3+2*i] for i in range(n)]; out=str(sol.minCostConnectPoints(points))',
127: 'v=list(map(int,data.split())); n,m,src,dst,k=v[:5]; flights=[v[5+3*i:8+3*i] for i in range(m)]; out=str(sol.findCheapestPrice(n,flights,src,dst,k))',
128: 'v=list(map(int,data.split())); n=v[0]; grid=[v[1+i*n:1+(i+1)*n] for i in range(n)]; out=str(sol.swimInWater(grid))',
129: 'lines=data.split(); n=int(lines[0]); tickets=[lines[1+2*i:3+2*i] for i in range(n)]; out=" ".join(sol.findItinerary(tickets))',
130: 'n=int(data.strip()); out=str(sol.climbStairs(n))',
131: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.minCostClimbingStairs(v[1:1+n]))',
132: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.rob(v[1:1+n]))',
133: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.rob(v[1:1+n]))',
134: 's=data.strip(); out=sol.longestPalindrome(s)',
135: 's=data.strip(); out=str(sol.countSubstrings(s))',
136: 's=data.strip(); out=str(sol.numDecodings(s))',
137: 'v=list(map(int,data.split())); n=v[0]; coins=v[1:1+n]; amount=v[1+n]; out=str(sol.coinChange(coins,amount))',
138: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.maxProduct(v[1:1+n]))',
139: 'parts=data.split(); s=parts[0]; n=int(parts[1]); out="true" if sol.wordBreak(s,parts[2:2+n]) else "false"',
140: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.lengthOfLIS(v[1:1+n]))',
141: 'm,n=map(int,data.split()); out=str(sol.uniquePaths(m,n))',
142: 'a,b=data.split()[:2]; out=str(sol.longestCommonSubsequence(a,b))',
143: 'a,b=data.split()[:2]; out=str(sol.minDistance(a,b))',
144: 'v=list(map(int,data.split())); n=v[0]; out=str(sol.maxCoins(v[1:1+n]))'
}

def _python_driver(problem_index: int) -> str:
    body = PYTHON_DRIVERS[problem_index]
    return (
        "\n\nif __name__ == '__main__':\n"
        "    import sys\n"
        "    data = sys.stdin.read()\n"
        "    sol = Solution()\n"
        "    " + body + "\n"
        "    sys.stdout.write(out)\n"
    )




JAVA_DRIVERS = {
0:'String s=sc.nextLine(); System.out.print(sol.isPalindrome(s)?"YES":"NO");',
1:'String s=sc.nextLine(); int[] r=sol.countVowelsConsonants(s); System.out.print(r[0]+" "+r[1]);',
2:'System.out.print(sol.factorial(sc.nextInt()));',
3:'System.out.print(sol.fib(sc.nextInt()));',
4:'System.out.print(sol.isPrime(sc.nextInt())?"YES":"NO");',
5:'long a=sc.nextLong(), b=sc.nextLong(); List<Long> r=sol.gcdLcm(a,b); System.out.print(r.get(0)+" "+r.get(1));',
6:'System.out.print(sol.isArmstrong(sc.nextLong())?"YES":"NO");',
7:'List<Long> r=sol.digitSumReverse(sc.nextLong()); System.out.print(r.get(0)+" "+r.get(1));',
8:'int n=sc.nextInt(); int[] a=new int[n]; for(int i=0;i<n;i++)a[i]=sc.nextInt(); System.out.print(sol.secondLargest(a));',
9:'String s=sc.nextLine(); System.out.print(sol.charFrequency(s));',
10:'String a=sc.nextLine(), b=sc.nextLine(); System.out.print(sol.isAnagram(a,b)?"YES":"NO");',
11:'int n=sc.nextInt(),k=sc.nextInt(); int[] a=new int[n]; for(int i=0;i<n;i++)a[i]=sc.nextInt(); int[] r=sol.rotateLeft(a,k); for(int i=0;i<r.length;i++){if(i>0)System.out.print(" ");System.out.print(r[i]);}',
12:'int n=sc.nextInt(); int[] a=new int[Math.max(0,n-1)]; for(int i=0;i<a.length;i++)a[i]=sc.nextInt(); System.out.print(sol.missingNumber(n,a));',
13:'int n=sc.nextInt(),t=sc.nextInt(); int[] a=new int[n]; for(int i=0;i<n;i++)a[i]=sc.nextInt(); System.out.print(sol.hasPairSum(a,t)?"YES":"NO");',
14:'int n=sc.nextInt(); int[] a=new int[n]; for(int i=0;i<n;i++)a[i]=sc.nextInt(); System.out.print(sol.maxSubArray(a));',
15:'System.out.print(sol.toBinary(sc.nextInt()));',
16:'List<List<Integer>> r=sol.generate(sc.nextInt()); for(int i=0;i<r.size();i++){if(i>0)System.out.println(); for(int j=0;j<r.get(i).size();j++){if(j>0)System.out.print(" ");System.out.print(r.get(i).get(j));}}',
17:'int n=sc.nextInt(); List<List<Integer>> a=new ArrayList<>(); for(int i=0;i<n;i++){List<Integer> row=new ArrayList<>();for(int j=0;j<n;j++)row.add(sc.nextInt());a.add(row);} List<Long> r=sol.diagonalSums(a);System.out.print(r.get(0)+" "+r.get(1));',
18:'String s=sc.nextLine(); List<String> r=sol.wordCountLongest(s);System.out.print(r.get(0)+" "+r.get(1));',
19:'int n=sc.nextInt();int[] a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();int[] r=sol.removeDuplicates(a);for(int i=0;i<r.length;i++){if(i>0)System.out.print(" ");System.out.print(r[i]);}',
20:'String s=sc.nextLine();System.out.print(sol.isValid(s)?"YES":"NO");',
21:'System.out.print(sol.romanToInt(sc.next()));',
22:'int n=sc.nextInt(),t=sc.nextInt();int[] a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.searchPosition(a,t));',
23:'int n=sc.nextInt();int[] a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.bubbleSortSwaps(a));',
24:'int n=sc.nextInt();List<String>a=new ArrayList<>();for(int i=0;i<n;i++)a.add(sc.next());String r=sol.longestCommonPrefix(a);System.out.print(r.isEmpty()?"-1":r);',
25:'int n=sc.nextInt(),t=sc.nextInt();int[] a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();int[] r=sol.twoSum(a,t);for(int i=0;i<r.length;i++){if(i>0)System.out.print(" ");System.out.print(r[i]);}',
26:'int n=sc.nextInt();int[] a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.containsDuplicate(a)?"true":"false");',
27:'String a=sc.nextLine(),b=sc.nextLine();System.out.print(sol.isAnagram(a,b)?"true":"false");',
28:'int n=sc.nextInt();List<String>a=new ArrayList<>();for(int i=0;i<n;i++)a.add(sc.next());List<List<String>>r=sol.groupAnagrams(a);for(int i=0;i<r.size();i++){if(i>0)System.out.println();for(int j=0;j<r.get(i).size();j++){if(j>0)System.out.print(" ");System.out.print(r.get(i).get(j));}}',
29:'int n=sc.nextInt(),k=sc.nextInt();int[] a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();int[] r=sol.topKFrequent(a,k);for(int i=0;i<r.length;i++){if(i>0)System.out.print(" ");System.out.print(r[i]);}',
30:'int n=sc.nextInt();int[] a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();int[] r=sol.productExceptSelf(a);for(int i=0;i<r.length;i++){if(i>0)System.out.print(" ");System.out.print(r[i]);}',
31:'int n=sc.nextInt();int[] a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.longestConsecutive(a));',
32:'int n=sc.nextInt(),t=sc.nextInt();int[] a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.search(a,t));',
33:'int m=sc.nextInt(),n=sc.nextInt(),t=sc.nextInt();List<List<Integer>>a=new ArrayList<>();for(int i=0;i<m;i++){List<Integer>row=new ArrayList<>();for(int j=0;j<n;j++)row.add(sc.nextInt());a.add(row);}System.out.print(sol.searchMatrix(a,t)?"YES":"NO");',
34:'int n=sc.nextInt(),h=sc.nextInt();int[] a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.minEatingSpeed(a,h));',
35:'int n=sc.nextInt();int[] a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.findMin(a));',
36:'int n=sc.nextInt(),t=sc.nextInt();int[] a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.search(a,t));',
37:'int n=sc.nextInt();List<List<String>>ops=new ArrayList<>();for(int i=0;i<n;i++){String op=sc.next(),key=sc.next();List<String> row=new ArrayList<>();row.add(op);row.add(key);if(op.equals("set")){row.add(sc.next());row.add(sc.next());}else row.add(sc.next());ops.add(row);}List<String>r=sol.timeMap(ops);for(int i=0;i<r.size();i++){if(i>0)System.out.println();System.out.print(r.get(i));}',
38:'int n=sc.nextInt(),m=sc.nextInt();int[]a=new int[n],b=new int[m];for(int i=0;i<n;i++)a[i]=sc.nextInt();for(int i=0;i<m;i++)b[i]=sc.nextInt();double v=sol.findMedianSortedArrays(a,b);System.out.print(java.math.BigDecimal.valueOf(v).stripTrailingZeros().toPlainString());',
38:'int n=sc.nextInt(),m=sc.nextInt();int[]a=new int[n],b=new int[m];for(int i=0;i<n;i++)a[i]=sc.nextInt();for(int i=0;i<m;i++)b[i]=sc.nextInt();double median=sol.findMedianSortedArrays(a,b);if(median==Math.rint(median))System.out.print((long)median);else System.out.print(median);',
39:'String s=sc.nextLine(); System.out.print(sol.isPalindrome(s)?"true":"false");',
40:'int n=sc.nextInt(),t=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();int[]r=sol.twoSum(a,t);for(int i=0;i<r.length;i++){if(i>0)System.out.print(" ");System.out.print(r[i]);}',
41:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();List<List<Integer>>r=sol.threeSum(a);for(int i=0;i<r.size();i++){if(i>0)System.out.println();for(int j=0;j<r.get(i).size();j++){if(j>0)System.out.print(" ");System.out.print(r.get(i).get(j));}}',
42:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.maxArea(a));',
43:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.trap(a));',
44:'String s=sc.nextLine(); System.out.print(sol.isValid(s)?"true":"false");',
45:'int q=sc.nextInt();List<List<Integer>>ops=new ArrayList<>();for(int i=0;i<q;i++){String op=sc.next();int code=0,value=0;if(op.equals("push")){code=1;value=sc.nextInt();}else if(op.equals("pop"))code=2;else if(op.equals("top"))code=3;else if(op.equals("getMin"))code=4;ops.add(Arrays.asList(code,value));}int[]r=sol.minStack(ops);for(int i=0;i<r.length;i++){if(i>0)System.out.println();System.out.print(r[i]);}',
46:'int n=sc.nextInt();List<String>a=new ArrayList<>();for(int i=0;i<n;i++)a.add(sc.next());System.out.print(sol.evalRPN(a));',
47:'List<String>r=sol.generateParenthesis(sc.nextInt());for(int i=0;i<r.size();i++){if(i>0)System.out.println();System.out.print(r.get(i));}',
48:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();int[]r=sol.dailyTemperatures(a);for(int i=0;i<r.length;i++){if(i>0)System.out.print(" ");System.out.print(r[i]);}',
49:'int n=sc.nextInt(),target=sc.nextInt();int[]p=new int[n],s=new int[n];for(int i=0;i<n;i++)p[i]=sc.nextInt();for(int i=0;i<n;i++)s[i]=sc.nextInt();System.out.print(sol.carFleet(target,p,s));',
50:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.largestRectangleArea(a));',
51:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.maxProfit(a));',
52:'String first=sc.nextLine();String s=first.matches("[0-9]+")?(sc.hasNextLine()?sc.nextLine():""):first;System.out.print(sol.lengthOfLongestSubstring(s));',
52:'String s=sc.nextLine();if(s.matches("\\\\d+")&&sc.hasNextLine()){String rest=sc.nextLine();if(rest.length()==Integer.parseInt(s))s=rest;}System.out.print(sol.lengthOfLongestSubstring(s));',
53:'String s=sc.nextLine();int k=sc.nextInt();System.out.print(sol.characterReplacement(s,k));',
54:'String s1=sc.nextLine(),s2=sc.nextLine();System.out.print(sol.checkInclusion(s1,s2)?"true":"false");',
55:'String s=sc.nextLine(),t=sc.nextLine();System.out.print(sol.minWindow(s,t));',
56:'int n=sc.nextInt(),k=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();int[]r=sol.maxSlidingWindow(a,k);for(int i=0;i<r.length;i++){if(i>0)System.out.print(" ");System.out.print(r[i]);}',
57:'int n=sc.nextInt();List<List<Integer>>a=new ArrayList<>();for(int i=0;i<n;i++)a.add(Arrays.asList(sc.nextInt(),sc.nextInt()));int[]b={sc.nextInt(),sc.nextInt()};List<List<Integer>>r=sol.insert(a,b);for(int i=0;i<r.size();i++){if(i>0)System.out.println();System.out.print(r.get(i).get(0)+" "+r.get(i).get(1));}',
58:'int n=sc.nextInt();List<List<Integer>>a=new ArrayList<>();for(int i=0;i<n;i++)a.add(Arrays.asList(sc.nextInt(),sc.nextInt()));List<List<Integer>>r=sol.merge(a);for(int i=0;i<r.size();i++){if(i>0)System.out.println();System.out.print(r.get(i).get(0)+" "+r.get(i).get(1));}',
59:'int n=sc.nextInt();List<List<Integer>>a=new ArrayList<>();for(int i=0;i<n;i++)a.add(Arrays.asList(sc.nextInt(),sc.nextInt()));System.out.print(sol.eraseOverlapIntervals(a));',
60:'int n=sc.nextInt();List<List<Integer>>a=new ArrayList<>();for(int i=0;i<n;i++)a.add(Arrays.asList(sc.nextInt(),sc.nextInt()));System.out.print(sol.findMinArrowShots(a));',
61:'int n=sc.nextInt(),m=sc.nextInt();List<List<Integer>>a=new ArrayList<>(),b=new ArrayList<>();for(int i=0;i<n;i++)a.add(Arrays.asList(sc.nextInt(),sc.nextInt()));for(int i=0;i<m;i++)b.add(Arrays.asList(sc.nextInt(),sc.nextInt()));List<List<Integer>>r=sol.intervalIntersection(a,b);for(int i=0;i<r.size();i++){if(i>0)System.out.println();System.out.print(r.get(i).get(0)+" "+r.get(i).get(1));}',
62:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.maxSubArray(a));',
63:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.canJump(a)?"true":"false");',
64:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.jump(a));',
65:'int n=sc.nextInt();int[]g=new int[n],c=new int[n];for(int i=0;i<n;i++)g[i]=sc.nextInt();for(int i=0;i<n;i++)c[i]=sc.nextInt();System.out.print(sol.canCompleteCircuit(g,c));',
66:'int n=sc.nextInt(),k=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.isNStraightHand(a,k)?"true":"false");',
67:'String s=sc.nextLine();int[]r=sol.partitionLabels(s);for(int i=0;i<r.length;i++){if(i>0)System.out.print(" ");System.out.print(r[i]);}',
68:"int n=sc.nextInt();int[]v=new int[n];for(int i=0;i<n;i++)v[i]=sc.nextInt();printList(sol.reverseList(buildList(v)));",
69:"int n=sc.nextInt(),m=sc.nextInt();int[]a=new int[n],b=new int[m];for(int i=0;i<n;i++)a[i]=sc.nextInt();for(int i=0;i<m;i++)b[i]=sc.nextInt();printList(sol.mergeTwoLists(buildList(a),buildList(b)));",
70:"int n=sc.nextInt(),pos=sc.nextInt();int[]v=new int[n];for(int i=0;i<n;i++)v[i]=sc.nextInt();ListNode[]nodes=new ListNode[n];for(int i=0;i<n;i++)nodes[i]=new ListNode(v[i]);for(int i=1;i<n;i++)nodes[i-1].next=nodes[i];if(n>0&&pos>=0&&pos<n)nodes[n-1].next=nodes[pos];System.out.print(sol.hasCycle(n==0?null:nodes[0])?\"true\":\"false\");",
71:"int n=sc.nextInt();int[]v=new int[n];for(int i=0;i<n;i++)v[i]=sc.nextInt();ListNode h=buildList(v);sol.reorderList(h);printList(h);",
72:"int n=sc.nextInt(),k=sc.nextInt();int[]v=new int[n];for(int i=0;i<n;i++)v[i]=sc.nextInt();printList(sol.removeNthFromEnd(buildList(v),k));",73:'int n=sc.nextInt();RandomNode[]a=new RandomNode[n];int[]p=new int[n];for(int i=0;i<n;i++){a[i]=new RandomNode(sc.nextInt());p[i]=sc.nextInt();if(i>0)a[i-1].next=a[i];}for(int i=0;i<n;i++)if(p[i]>=0&&p[i]<n)a[i].random=a[p[i]];RandomNode z=sol.copyRandomList(n>0?a[0]:null);if(n>0)a[0].val+=1000000;List<RandomNode>q=new ArrayList<>();for(RandomNode x=z;x!=null;x=x.next)q.add(x);for(int i=0;i<q.size();i++){int pidx=-1;for(int k=0;k<q.size();k++)if(q.get(i).random==q.get(k))pidx=k;if(i>0)System.out.print(" ");System.out.print(q.get(i).val+":"+pidx);}',
74:'int n=sc.nextInt(),m=sc.nextInt();int[]a=new int[n],b=new int[m];for(int i=0;i<n;i++)a[i]=sc.nextInt();for(int i=0;i<m;i++)b[i]=sc.nextInt();printList(sol.addTwoNumbers(buildList(a),buildList(b)));',
75:'int cap=sc.nextInt(),q=sc.nextInt();List<List<Integer>>ops=new ArrayList<>();for(int i=0;i<q;i++){String op=sc.next();int k=sc.nextInt(),v=op.equals("put")?sc.nextInt():0;ops.add(Arrays.asList(op.equals("put")?1:0,k,v));}int[]out=sol.lruCache(cap,ops);for(int i=0;i<out.length;i++){if(i>0)System.out.print(" ");System.out.print(out[i]);}',
76:'int k=sc.nextInt();List<ListNode>lists=new ArrayList<>();for(int i=0;i<k;i++){int n=sc.nextInt();int[]v=new int[n];for(int j=0;j<n;j++)v[j]=sc.nextInt();lists.add(buildList(v));}printList(sol.mergeKLists(lists));',
77:'int n=sc.nextInt(),k=sc.nextInt();int[]v=new int[n];for(int i=0;i<n;i++)v[i]=sc.nextInt();printList(sol.reverseKGroup(buildList(v),k));',
78:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.singleNumber(a));',
79:'System.out.print(sol.hammingWeight((int)Long.parseLong(sc.next())));',
79:'System.out.print(sol.hammingWeight(Integer.parseUnsignedInt(sc.next())));',
80:'int n=sc.nextInt();int[]r=sol.countBits(n);for(int i=0;i<r.length;i++){if(i>0)System.out.print(" ");System.out.print(r[i]);}',
81:'System.out.print(sol.getSum(sc.nextInt(),sc.nextInt()));',
82:'int n=sc.nextInt();TreeNode[]a=new TreeNode[n];for(int i=0;i<n;i++)a[i]=new TreeNode(sc.nextInt());for(int i=0;i<n;i++){if(2*i+1<n)a[i].left=a[2*i+1];if(2*i+2<n)a[i].right=a[2*i+2];}TreeNode r=sol.invertTree(n>0?a[0]:null);Queue<TreeNode>q=new LinkedList<>();if(r!=null)q.add(r);boolean first=true;while(!q.isEmpty()){TreeNode x=q.remove();if(!first)System.out.print(" ");first=false;System.out.print(x.val);if(x.left!=null)q.add(x.left);if(x.right!=null)q.add(x.right);}',

83:'String line=sc.hasNextLine()?sc.nextLine():"";System.out.print(sol.maxDepth(buildTree(line)));',
84:'String line=sc.hasNextLine()?sc.nextLine():"";System.out.print(sol.diameterOfBinaryTree(buildTree(line)));',
85:'String line=sc.hasNextLine()?sc.nextLine():"";System.out.print(sol.isBalanced(buildTree(line))?"true":"false");',
86:'String l1=sc.hasNextLine()?sc.nextLine():"",l2=sc.hasNextLine()?sc.nextLine():"";System.out.print(sol.isSameTree(buildTree(l1),buildTree(l2))?"true":"false");',
87:'String l1=sc.hasNextLine()?sc.nextLine():"",l2=sc.hasNextLine()?sc.nextLine():"";System.out.print(sol.isSubtree(buildTree(l1),buildTree(l2))?"true":"false");',

88:'String line=sc.nextLine();int pv=sc.nextInt(),qv=sc.nextInt();TreeNode root=buildTree(line),p=null,q=null;Queue<TreeNode>z=new LinkedList<>();if(root!=null)z.add(root);while(!z.isEmpty()){TreeNode n=z.remove();if(n.val==pv)p=n;if(n.val==qv)q=n;if(n.left!=null)z.add(n.left);if(n.right!=null)z.add(n.right);}TreeNode ans=sol.lowestCommonAncestor(root,p,q);if(ans!=null)System.out.print(ans.val);',
89:'String line=sc.nextLine();List<List<Integer>>r=sol.levelOrder(buildTree(line));for(List<Integer>row:r){for(int i=0;i<row.size();i++){if(i>0)System.out.print(" ");System.out.print(row.get(i));}System.out.println();}',
90:'String line=sc.nextLine();int[]r=sol.rightSideView(buildTree(line));for(int i=0;i<r.length;i++){if(i>0)System.out.print(" ");System.out.print(r[i]);}',
91:'String line=sc.nextLine();System.out.print(sol.goodNodes(buildTree(line)));',
92:'String line=sc.nextLine();System.out.print(sol.isValidBST(buildTree(line))?"true":"false");',

93:'String line=sc.nextLine();int k=sc.nextInt();TreeNode root=buildTree(line);System.out.print(sol.kthSmallest(root,k));',
94:'int n=sc.nextInt();int[]pre=new int[n],in=new int[n];for(int i=0;i<n;i++)pre[i]=sc.nextInt();for(int i=0;i<n;i++)in[i]=sc.nextInt();TreeNode root=sol.buildTree(pre,in);Queue<TreeNode>q=new LinkedList<>();if(root!=null)q.add(root);boolean first=true;while(!q.isEmpty()){TreeNode x=q.remove();if(!first)System.out.print(" ");first=false;System.out.print(x.val);if(x.left!=null)q.add(x.left);if(x.right!=null)q.add(x.right);}',
95:'String line=sc.nextLine();System.out.print(sol.maxPathSum(buildTree(line)));',
96:'String line=sc.nextLine();List<String>r=sol.serializeDeserialize(buildTree(line));for(int i=0;i<r.size();i++){if(i>0)System.out.println();System.out.print(r.get(i));}',
97:'String[]first=sc.nextLine().trim().split("\\\\s+");int k=Integer.parseInt(first[0]);int[]nums=new int[first.length-1];for(int i=1;i<first.length;i++)nums[i-1]=Integer.parseInt(first[i]);String second=sc.nextLine().trim();int[]adds=second.isEmpty()?new int[0]:Arrays.stream(second.split("\\\\s+")).mapToInt(Integer::parseInt).toArray();int[]out=sol.kthLargest(k,nums,adds);for(int i=0;i<out.length;i++){if(i>0)System.out.print(" ");System.out.print(out[i]);}',


98:'int n=sc.nextInt();int[]v=new int[n];for(int i=0;i<n;i++)v[i]=sc.nextInt();System.out.print(sol.lastStoneWeight(v));',
99:'int n=sc.nextInt();List<List<Integer>>p=new ArrayList<>();for(int i=0;i<n;i++){List<Integer>row=new ArrayList<>();row.add(sc.nextInt());row.add(sc.nextInt());p.add(row);}int k=sc.nextInt();List<List<Integer>>out=sol.kClosest(p,k);for(List<Integer>row:out){System.out.println(row.get(0)+" "+row.get(1));}',
100:'int n=sc.nextInt();int[]v=new int[n];for(int i=0;i<n;i++)v[i]=sc.nextInt();int k=sc.nextInt();System.out.print(sol.findKthLargest(v,k));',
101:'String line=sc.nextLine();List<String>tasks=new ArrayList<>(Arrays.asList(line.trim().split("\\s+")));int cooldown=sc.nextInt();System.out.print(sol.leastInterval(tasks,cooldown));',
102:'int n=sc.nextInt();List<List<Integer>>ops=new ArrayList<>();for(int i=0;i<n;i++){List<Integer>row=new ArrayList<>();for(int j=0;j<3;j++)row.add(sc.nextInt());ops.add(row);}List<List<Integer>>out=sol.designTwitter(ops);for(List<Integer>row:out){for(int j=0;j<row.size();j++){if(j>0)System.out.print(" ");System.out.print(row.get(j));}System.out.println();}',
103:'int q=sc.nextInt();List<List<Integer>>ops=new ArrayList<>();for(int i=0;i<q;i++){List<Integer>row=new ArrayList<>();row.add(sc.nextInt());row.add(sc.nextInt());ops.add(row);}List<String>out=sol.medianFinder(ops);for(int i=0;i<out.size();i++){if(i>0)System.out.println();System.out.print(out.get(i));}',
104:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();List<List<Integer>>r=sol.subsets(a);r.sort((x,y)->{int z=Math.min(x.size(),y.size());for(int i=0;i<z;i++){int c=Integer.compare(x.get(i),y.get(i));if(c!=0)return c;}return Integer.compare(x.size(),y.size());});for(int i=0;i<r.size();i++){if(i>0)System.out.println();if(r.get(i).isEmpty()){System.out.print("#");continue;}for(int j=0;j<r.get(i).size();j++){if(j>0)System.out.print(" ");System.out.print(r.get(i).get(j));}}',
105:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();int target=sc.nextInt();List<List<Integer>>r=sol.combinationSum(a,target);for(List<Integer>x:r)Collections.sort(x);r.sort((x,y)->{int z=Math.min(x.size(),y.size());for(int i=0;i<z;i++){int c=Integer.compare(x.get(i),y.get(i));if(c!=0)return c;}return Integer.compare(x.size(),y.size());});for(int i=0;i<r.size();i++){if(i>0)System.out.println();for(int j=0;j<r.get(i).size();j++){if(j>0)System.out.print(" ");System.out.print(r.get(i).get(j));}}',
106:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();List<List<Integer>>r=sol.permute(a);r.sort((x,y)->{for(int i=0;i<x.size();i++){int c=Integer.compare(x.get(i),y.get(i));if(c!=0)return c;}return 0;});for(int i=0;i<r.size();i++){if(i>0)System.out.println();for(int j=0;j<r.get(i).size();j++){if(j>0)System.out.print(" ");System.out.print(r.get(i).get(j));}}',
107:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();List<List<Integer>>r=sol.subsetsWithDup(a);r.sort((x,y)->{int z=Math.min(x.size(),y.size());for(int i=0;i<z;i++){int c=Integer.compare(x.get(i),y.get(i));if(c!=0)return c;}return Integer.compare(x.size(),y.size());});for(int i=0;i<r.size();i++){if(i>0)System.out.println();if(r.get(i).isEmpty()){System.out.print("#");continue;}for(int j=0;j<r.get(i).size();j++){if(j>0)System.out.print(" ");System.out.print(r.get(i).get(j));}}',

108:'String line=sc.nextLine();String[]p=line.trim().split("\\s+");int[]a=new int[p.length];for(int i=0;i<p.length;i++)a[i]=Integer.parseInt(p[i]);int target=sc.nextInt();List<List<Integer>>r=sol.combinationSum2(a,target);for(int i=0;i<r.size();i++){if(i>0)System.out.println();for(int j=0;j<r.get(i).size();j++){if(j>0)System.out.print(" ");System.out.print(r.get(i).get(j));}}',
109:'int m=sc.nextInt(),n=sc.nextInt();List<List<Character>>board=new ArrayList<>();for(int i=0;i<m;i++){String row=sc.next();List<Character>cells=new ArrayList<>();for(int j=0;j<n;j++)cells.add(row.charAt(j));board.add(cells);}String word=sc.next();System.out.print(sol.exist(board,word)?"true":"false");',
110:'String s=sc.next();List<List<String>>r=sol.partition(s);for(int i=0;i<r.size();i++){if(i>0)System.out.println();for(int j=0;j<r.get(i).size();j++){if(j>0)System.out.print(" ");System.out.print(r.get(i).get(j));}}',
111:'List<String>r=sol.letterCombinations(sc.next());for(int i=0;i<r.size();i++){if(i>0)System.out.println();System.out.print(r.get(i));}',
112:'List<List<String>>r=sol.solveNQueens(sc.nextInt());for(int i=0;i<r.size();i++){if(i>0)System.out.println();for(int j=0;j<r.get(i).size();j++){if(j>0)System.out.print(" ");System.out.print(r.get(i).get(j));}}',




113:'int n=sc.nextInt();List<List<String>>ops=new ArrayList<>();for(int i=0;i<n;i++){ops.add(Arrays.asList(sc.next(),sc.next()));}List<String>r=sol.trie(ops);for(int i=0;i<r.size();i++){if(i>0)System.out.println();System.out.print(r.get(i));}',
114:'int n=sc.nextInt();List<List<String>>ops=new ArrayList<>();for(int i=0;i<n;i++)ops.add(Arrays.asList(sc.next(),sc.next()));List<String>r=sol.wordDictionary(ops);for(int i=0;i<r.size();i++){if(i>0)System.out.println();System.out.print(r.get(i));}',
115:'int m=sc.nextInt(),n=sc.nextInt();List<List<Character>>b=new ArrayList<>();for(int i=0;i<m;i++){String row=sc.next();List<Character>cells=new ArrayList<>();for(int j=0;j<n;j++)cells.add(row.charAt(j));b.add(cells);}int w=sc.nextInt();List<String>words=new ArrayList<>();for(int i=0;i<w;i++)words.add(sc.next());List<String>r=sol.findWords(b,words);for(int i=0;i<r.size();i++){if(i>0)System.out.println();System.out.print(r.get(i));}',
116:'int m=sc.nextInt(),n=sc.nextInt();List<List<Character>>g=new ArrayList<>();for(int i=0;i<m;i++){String row=sc.next();List<Character>cells=new ArrayList<>();for(int j=0;j<n;j++)cells.add(row.charAt(j));g.add(cells);}System.out.print(sol.numIslands(g));',
117:'int n=sc.nextInt();Node[]nodes=new Node[n+1];for(int i=1;i<=n;i++)nodes[i]=new Node(i);for(int i=1;i<=n;i++){int d=sc.nextInt();for(int j=0;j<d;j++)nodes[i].neighbors.add(nodes[sc.nextInt()]);}Node root=n>0?sol.cloneGraph(nodes[1]):null;Node[]copy=new Node[n+1];if(root!=null){Queue<Node>q=new LinkedList<>();q.add(root);copy[root.val]=root;while(!q.isEmpty()){Node u=q.remove();for(Node v:u.neighbors)if(copy[v.val]==null){copy[v.val]=v;q.add(v);}}}for(int i=1;i<=n;i++){if(i>1)System.out.println();if(copy[i]!=null)for(int j=0;j<copy[i].neighbors.size();j++){if(j>0)System.out.print(" ");System.out.print(copy[i].neighbors.get(j).val);}}'
,
118:'int m=sc.nextInt(),n=sc.nextInt();List<List<Integer>>g=new ArrayList<>();for(int i=0;i<m;i++){List<Integer>row=new ArrayList<>();for(int j=0;j<n;j++)row.add(sc.nextInt());g.add(row);}System.out.print(sol.maxAreaOfIsland(g));',
119:'int m=sc.nextInt(),n=sc.nextInt();List<List<Integer>>g=new ArrayList<>();for(int i=0;i<m;i++){List<Integer>row=new ArrayList<>();for(int j=0;j<n;j++)row.add(sc.nextInt());g.add(row);}List<List<Integer>>a=sol.pacificAtlantic(g);a.sort((u,v)->u.get(0).equals(v.get(0))?u.get(1)-v.get(1):u.get(0)-v.get(0));for(int i=0;i<a.size();i++){if(i>0)System.out.println();System.out.print(a.get(i).get(0)+" "+a.get(i).get(1));}',
120:'int m=sc.nextInt(),n=sc.nextInt();List<List<Character>>b=new ArrayList<>();for(int i=0;i<m;i++){String row=sc.next();List<Character>x=new ArrayList<>();for(int j=0;j<n;j++)x.add(row.charAt(j));b.add(x);}List<List<Character>>a=sol.solve(b);for(int i=0;i<a.size();i++){if(i>0)System.out.println();for(int j=0;j<a.get(i).size();j++){if(j>0)System.out.print(" ");System.out.print(a.get(i).get(j));}}',
121:'int m=sc.nextInt(),n=sc.nextInt();List<List<Integer>>g=new ArrayList<>();for(int i=0;i<m;i++){List<Integer>row=new ArrayList<>();for(int j=0;j<n;j++)row.add(sc.nextInt());g.add(row);}System.out.print(sol.orangesRotting(g));',
122:'int n=sc.nextInt(),m=sc.nextInt();List<List<Integer>>p=new ArrayList<>();for(int i=0;i<m;i++){List<Integer>row=new ArrayList<>();row.add(sc.nextInt());row.add(sc.nextInt());p.add(row);}System.out.print(sol.canFinish(n,p)?"true":"false");',
123:'int n=sc.nextInt(),m=sc.nextInt();List<List<Integer>>p=new ArrayList<>();for(int i=0;i<m;i++){List<Integer>r=new ArrayList<>();r.add(sc.nextInt());r.add(sc.nextInt());p.add(r);}int[]a=sol.findOrder(n,p);for(int i=0;i<a.length;i++){if(i>0)System.out.print(" ");System.out.print(a[i]);}',
124:'String b=sc.next(),e=sc.next();int n=sc.nextInt();List<String>w=new ArrayList<>();for(int i=0;i<n;i++)w.add(sc.next());System.out.print(sol.ladderLength(b,e,w));',
125:'int n=sc.nextInt(),m=sc.nextInt(),k=sc.nextInt();List<List<Integer>>t=new ArrayList<>();for(int i=0;i<m;i++){List<Integer>r=new ArrayList<>();for(int j=0;j<3;j++)r.add(sc.nextInt());t.add(r);}System.out.print(sol.networkDelayTime(t,n,k));',
126:'int n=sc.nextInt();List<List<Integer>>p=new ArrayList<>();for(int i=0;i<n;i++){List<Integer>r=new ArrayList<>();r.add(sc.nextInt());r.add(sc.nextInt());p.add(r);}System.out.print(sol.minCostConnectPoints(p));',
127:'int n=sc.nextInt(),m=sc.nextInt(),src=sc.nextInt(),dst=sc.nextInt(),k=sc.nextInt();List<List<Integer>>f=new ArrayList<>();for(int i=0;i<m;i++){List<Integer>r=new ArrayList<>();for(int j=0;j<3;j++)r.add(sc.nextInt());f.add(r);}System.out.print(sol.findCheapestPrice(n,f,src,dst,k));',
128:'int n=sc.nextInt();List<List<Integer>>g=new ArrayList<>();for(int i=0;i<n;i++){List<Integer>r=new ArrayList<>();for(int j=0;j<n;j++)r.add(sc.nextInt());g.add(r);}System.out.print(sol.swimInWater(g));',
129:'int n=sc.nextInt();List<List<String>>t=new ArrayList<>();for(int i=0;i<n;i++){List<String>r=new ArrayList<>();r.add(sc.next());r.add(sc.next());t.add(r);}List<String>a=sol.findItinerary(t);for(int i=0;i<a.size();i++){if(i>0)System.out.print(" ");System.out.print(a.get(i));}',
130:'System.out.print(sol.climbStairs(sc.nextInt()));',
131:'int n=sc.nextInt();int[]c=new int[n];for(int i=0;i<n;i++)c[i]=sc.nextInt();System.out.print(sol.minCostClimbingStairs(c));',
132:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.rob(a));',
133:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.rob(a));',
134:'System.out.print(sol.longestPalindrome(sc.next()));',
135:'System.out.print(sol.countSubstrings(sc.next()));',
136:'System.out.print(sol.numDecodings(sc.next()));',
137:'int n=sc.nextInt();int[]c=new int[n];for(int i=0;i<n;i++)c[i]=sc.nextInt();int amount=sc.nextInt();System.out.print(sol.coinChange(c,amount));',
138:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.maxProduct(a));',
139:'String s=sc.next();int n=sc.nextInt();List<String>w=new ArrayList<>();for(int i=0;i<n;i++)w.add(sc.next());System.out.print(sol.wordBreak(s,w)?"true":"false");',
140:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.lengthOfLIS(a));',
141:'System.out.print(sol.uniquePaths(sc.nextInt(),sc.nextInt()));',
142:'String a=sc.next(),b=sc.next();System.out.print(sol.longestCommonSubsequence(a,b));',
143:'String a=sc.next(),b=sc.next();System.out.print(sol.minDistance(a,b));',
144:'int n=sc.nextInt();int[]a=new int[n];for(int i=0;i<n;i++)a[i]=sc.nextInt();System.out.print(sol.maxCoins(a));'
}

def _java_driver(problem_index: int) -> str:
    return (
        "\npublic class Main {\n"
        + (' static TreeNode buildTree(String line){String z=line.trim();if(z.isEmpty()||z.split("\\s+")[0].equalsIgnoreCase("null"))return null;String[]t=z.split("\\s+");TreeNode root=new TreeNode(Integer.parseInt(t[0]));Queue<TreeNode>q=new LinkedList<>();q.add(root);int i=1;while(!q.isEmpty()&&i<t.length){TreeNode n=q.remove();if(i<t.length&&!t[i].equalsIgnoreCase("null")){n.left=new TreeNode(Integer.parseInt(t[i]));q.add(n.left);}i++;if(i<t.length&&!t[i].equalsIgnoreCase("null")){n.right=new TreeNode(Integer.parseInt(t[i]));q.add(n.right);}i++;}return root;}\n' if problem_index >= 83 else "")
        + (" static ListNode buildList(int[] a){ListNode d=new ListNode(0),t=d;for(int v:a){t.next=new ListNode(v);t=t.next;}return d.next;}\n static void printList(ListNode h){boolean f=true;while(h!=null){if(!f)System.out.print((char)32);f=false;System.out.print(h.val);h=h.next;}}\n" if problem_index >= 68 else "")
        + " public static void main(String[] args) {\n"
        "  try {\n"
        "   Scanner sc = new Scanner(System.in); Solution sol = new Solution();\n"
        "   if (" + str(problem_index) + " == 0 || " + str(problem_index) + " == 1 || " + str(problem_index) + " == 9 || " + str(problem_index) + " == 10 || " + str(problem_index) + " == 18 || " + str(problem_index) + " == 20 || " + str(problem_index) + " == 27) { /* line-oriented input */ }\n"
        "   " + JAVA_DRIVERS[problem_index] + "\n"
        "  } catch(Exception e) { System.exit(2); }\n"
        " }\n}\n"
    )




C_DRIVERS = {
0:'char *s=read_line(); printf("%s",isPalindrome(s)?"YES":"NO");',
1:'char *s=read_line(); IntArray r=countVowelsConsonants(s); printf("%d %d",r.data[0],r.data[1]);',
2:'int n;scanf("%d",&n);printf("%lld",factorial(n));',
3:'int n;scanf("%d",&n);printf("%lld",fib(n));',
4:'int n;scanf("%d",&n);printf("%s",isPrime(n)?"YES":"NO");',
5:'long long a,b;scanf("%lld%lld",&a,&b);LongArray r=gcdLcm(a,b);printf("%lld %lld",r.data[0],r.data[1]);',
6:'long long n;scanf("%lld",&n);printf("%s",isArmstrong(n)?"YES":"NO");',
7:'long long n;scanf("%lld",&n);LongArray r=digitSumReverse(n);printf("%lld %lld",r.data[0],r.data[1]);',
8:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%d",secondLargest(a));',
9:'char *s=read_line();printf("%s",charFrequency(s));',
10:'char *a=dupstr(read_line()),*b=dupstr(read_line());printf("%s",isAnagram(a,b)?"YES":"NO");',
11:'int n,k;scanf("%d%d",&n,&k);IntArray a=read_ints(n);IntArray r=rotateLeft(a,k);print_ints(r);',
12:'int n;scanf("%d",&n);IntArray a=read_ints(n>0?n-1:0);printf("%d",missingNumber(n,a));',
13:'int n,t;scanf("%d%d",&n,&t);IntArray a=read_ints(n);printf("%s",hasPairSum(a,t)?"YES":"NO");',
14:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%lld",maxSubArray(a));',
15:'int n;scanf("%d",&n);printf("%s",toBinary(n));',
16:'int n;scanf("%d",&n);IntMatrix r=generate(n);for(int i=0;i<r.size;i++){if(i)putchar(10);print_ints(r.data[i]);}',
17:'int n;scanf("%d",&n);IntMatrix a=read_int_matrix(n,n);LongArray r=diagonalSums(a);printf("%lld %lld",r.data[0],r.data[1]);',
18:'char *s=read_line();StringArray r=wordCountLongest(s);printf("%s %s",r.data[0],r.data[1]);',
19:'int n;scanf("%d",&n);IntArray a=read_ints(n);IntArray r=removeDuplicates(a);print_ints(r);',
20:'char *s=read_line();printf("%s",isValid(s)?"YES":"NO");',
21:'char *s=read_line();printf("%d",romanToInt(s));',
22:'int n,t;scanf("%d%d",&n,&t);IntArray a=read_ints(n);printf("%d",searchPosition(a,t));',
23:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%d",bubbleSortSwaps(a));',
24:'int n;scanf("%d",&n);StringArray a=read_words(n);char *r=longestCommonPrefix(a);printf("%s",r?r:"");',
25:'int n,t;scanf("%d%d",&n,&t);IntArray a=read_ints(n);IntArray r=twoSum(a,t);print_ints(r);',
26:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%s",containsDuplicate(a)?"true":"false");',
27:'char *a=dupstr(read_line()),*b=dupstr(read_line());printf("%s",isAnagram(a,b)?"true":"false");',
28:'int n;scanf("%d",&n);StringArray a=read_words(n);StringMatrix r=groupAnagrams(a);for(int i=0;i<r.size;i++){if(i)putchar(10);print_words(r.data[i]);}',
29:'int n,k;scanf("%d%d",&n,&k);IntArray a=read_ints(n);IntArray r=topKFrequent(a,k);print_ints(r);',
30:'int n;scanf("%d",&n);IntArray a=read_ints(n);IntArray r=productExceptSelf(a);print_ints(r);',
31:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%d",longestConsecutive(a));',
32:'int n,t;scanf("%d%d",&n,&t);IntArray a=read_ints(n);printf("%d",search(a,t));',
33:'int m,n,t;scanf("%d%d%d",&m,&n,&t);IntMatrix a=read_int_matrix(m,n);printf("%s",searchMatrix(a,t)?"YES":"NO");',
34:'int n,h;scanf("%d%d",&n,&h);IntArray a=read_ints(n);printf("%d",minEatingSpeed(a,h));',
35:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%d",findMin(a));',
36:'int n,t;scanf("%d%d",&n,&t);IntArray a=read_ints(n);printf("%d",search(a,t));',
37:'int n;scanf("%d",&n);StringMatrix a=read_string_matrix(n);StringArray r=timeMap(a);for(int i=0;i<r.size;i++){if(i)putchar(10);printf("%s",r.data[i]);}',
38:'int n,m;scanf("%d%d",&n,&m);IntArray a=read_ints(n),b=read_ints(m);printf("%.12g",findMedianSortedArrays(a,b));',
39:'char *s=read_line(); printf("%s",isPalindrome(s)?"true":"false");',
40:'int n,t;scanf("%d%d",&n,&t);IntArray a=read_ints(n);IntArray r=twoSum(a,t);print_ints(r);',
41:'int n;scanf("%d",&n);IntArray a=read_ints(n);IntMatrix r=threeSum(a);for(int i=0;i<r.size;i++){if(i)putchar(10);print_ints(r.data[i]);}',
42:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%lld",maxArea(a));',
43:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%lld",trap(a));',
44:'char *s=read_line(); printf("%s",isValid(s)?"true":"false");',
45:'int q;scanf("%d",&q);IntMatrix ops={calloc((size_t)q,sizeof(IntArray)),q};for(int i=0;i<q;i++){char op[32];int code=0,value=0;scanf("%31s",op);if(!strcmp(op,"push")){code=1;scanf("%d",&value);}else if(!strcmp(op,"pop"))code=2;else if(!strcmp(op,"top"))code=3;else if(!strcmp(op,"getMin"))code=4;ops.data[i]=(IntArray){calloc(2,sizeof(int)),2};ops.data[i].data[0]=code;ops.data[i].data[1]=value;}IntArray r=minStack(ops);for(int i=0;i<r.size;i++){if(i)putchar(10);printf("%d",r.data[i]);}',
46:'int n;scanf("%d",&n);StringArray a=read_words(n);printf("%d",evalRPN(a));',
47:'int n;scanf("%d",&n);StringArray r=generateParenthesis(n);for(int i=0;i<r.size;i++){if(i)putchar(10);printf("%s",r.data[i]);}',
48:'int n;scanf("%d",&n);IntArray a=read_ints(n);IntArray r=dailyTemperatures(a);print_ints(r);',
49:'int n,target;scanf("%d%d",&n,&target);IntArray p=read_ints(n),s=read_ints(n);printf("%d",carFleet(target,p,s));',
50:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%lld",largestRectangleArea(a));',
51:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%d",maxProfit(a));',
52:'char *s=read_line();if(s&&*s&&strspn(s,"0123456789")==strlen(s))s=read_line();printf("%d",lengthOfLongestSubstring(s?s:""));',
52:'char *s=read_line();if(s&&*s&&strspn(s,"0123456789")==strlen(s)){char *rest=read_line();if(rest&&strlen(rest)==(size_t)strtoul(s,NULL,10))s=rest;}printf("%d",lengthOfLongestSubstring(s));',
53:'char *s=dupstr(read_line());int k;scanf("%d",&k);printf("%d",characterReplacement(s,k));',
54:'char *s1=dupstr(read_line()),*s2=dupstr(read_line());printf("%s",checkInclusion(s1,s2)?"true":"false");',
55:'char *s=dupstr(read_line()),*t=dupstr(read_line());char *r=minWindow(s,t);printf("%s",r?r:"");',
56:'int n,k;scanf("%d%d",&n,&k);IntArray a=read_ints(n);IntArray r=maxSlidingWindow(a,k);print_ints(r);',
57:'int n;scanf("%d",&n);IntMatrix a=read_int_matrix(n,2);IntArray b=read_ints(2);IntMatrix r=insert(a,b);for(int i=0;i<r.size;i++){if(i)putchar(10);print_ints(r.data[i]);}',
58:'int n;scanf("%d",&n);IntMatrix a=read_int_matrix(n,2);IntMatrix r=merge(a);for(int i=0;i<r.size;i++){if(i)putchar(10);print_ints(r.data[i]);}',
59:'int n;scanf("%d",&n);IntMatrix a=read_int_matrix(n,2);printf("%d",eraseOverlapIntervals(a));',
60:'int n;scanf("%d",&n);IntMatrix a=read_int_matrix(n,2);printf("%d",findMinArrowShots(a));',
61:'int n,m;scanf("%d%d",&n,&m);IntMatrix a=read_int_matrix(n,2),b=read_int_matrix(m,2);IntMatrix r=intervalIntersection(a,b);for(int i=0;i<r.size;i++){if(i)putchar(10);print_ints(r.data[i]);}',
62:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%lld",maxSubArray(a));',
63:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%s",canJump(a)?"true":"false");',
64:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%d",jump(a));',
65:'int n;scanf("%d",&n);IntArray g=read_ints(n),c=read_ints(n);printf("%d",canCompleteCircuit(g,c));',
66:'int n,k;scanf("%d%d",&n,&k);IntArray a=read_ints(n);printf("%s",isNStraightHand(a,k)?"true":"false");',
67:'char *s=read_line();IntArray r=partitionLabels(s);print_ints(r);',
68:"int n;scanf(\"%d\",&n);ListNode*h=list_from_array(read_ints(n));print_list(reverseList(h));",
69:"int n,m;scanf(\"%d%d\",&n,&m);ListNode*a=list_from_array(read_ints(n)),*b=list_from_array(read_ints(m));print_list(mergeTwoLists(a,b));",
70:"int n,pos;scanf(\"%d%d\",&n,&pos);ListNode*h=list_from_array(read_ints(n)),*tail=h,*entry=NULL;while(tail&&tail->next)tail=tail->next;if(tail&&pos>=0){entry=h;for(int i=0;i<pos&&entry;i++)entry=entry->next;if(entry)tail->next=entry;}printf(\"%s\",hasCycle(h)?\"true\":\"false\");",
71:"int n;scanf(\"%d\",&n);ListNode*h=list_from_array(read_ints(n));reorderList(h);print_list(h);",
72:"int n,k;scanf(\"%d%d\",&n,&k);ListNode*h=list_from_array(read_ints(n));print_list(removeNthFromEnd(h,k));",73:'int n;scanf("%d",&n);RandomNode**a=calloc((size_t)n,sizeof(RandomNode*));int*p=calloc((size_t)n,sizeof(int));for(int i=0;i<n;i++){a[i]=calloc(1,sizeof(RandomNode));scanf("%d%d",&a[i]->val,&p[i]);if(i)a[i-1]->next=a[i];}for(int i=0;i<n;i++)if(p[i]>=0&&p[i]<n)a[i]->random=a[p[i]];RandomNode*z=copyRandomList(n?a[0]:NULL),*head=z;if(n)a[0]->val+=1000000;for(int i=0;z;i++,z=z->next){int idx=-1,j=0;for(RandomNode*y=head;y;y=y->next,j++)if(y==z->random)idx=j;if(i)putchar(32);printf("%d:%d",z->val,idx);}',
72:"int n,k;scanf(\"%d%d\",&n,&k);ListNode*h=list_from_array(read_ints(n));print_list(removeNthFromEnd(h,k));",73:'int n;scanf("%d",&n);RandomNode**a=calloc((size_t)n,sizeof(RandomNode*));int*p=calloc((size_t)n,sizeof(int));for(int i=0;i<n;i++){a[i]=calloc(1,sizeof(RandomNode));scanf("%d%d",&a[i]->val,&p[i]);if(i)a[i-1]->next=a[i];}for(int i=0;i<n;i++)if(p[i]>=0&&p[i]<n)a[i]->random=a[p[i]];RandomNode*z=copyRandomList(n?a[0]:NULL),*copyHead=z;for(int i=0;z;i++,z=z->next){int idx=-1,j=0;for(RandomNode*y=copyHead;y;y=y->next,j++)if(y==z->random)idx=j;if(i)putchar(32);printf("%d:%d",z->val,idx);}',
74:'int n,m;scanf("%d%d",&n,&m);ListNode*a=list_from_array(read_ints(n)),*b=list_from_array(read_ints(m));print_list(addTwoNumbers(a,b));',
75:'int cap,q;scanf("%d%d",&cap,&q);IntMatrix ops={calloc((size_t)q,sizeof(IntArray)),q};for(int i=0;i<q;i++){char op[16];int k,v=0;scanf("%15s%d",op,&k);if(!strcmp(op,"put"))scanf("%d",&v);ops.data[i]=(IntArray){calloc(3,sizeof(int)),3};ops.data[i].data[0]=!strcmp(op,"put")?1:0;ops.data[i].data[1]=k;ops.data[i].data[2]=v;}IntArray z=lruCache(cap,ops);print_ints(z);',
76:'int k;scanf("%d",&k);ListNode**a=calloc((size_t)k,sizeof(ListNode*));for(int i=0;i<k;i++){int n;scanf("%d",&n);a[i]=list_from_array(read_ints(n));}ListNodeArray lists={a,k};print_list(mergeKLists(lists));',
77:'int n,k;scanf("%d%d",&n,&k);ListNode*h=list_from_array(read_ints(n));print_list(reverseKGroup(h,k));',
78:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%d",singleNumber(a));',
79:'unsigned int n;scanf("%u",&n);printf("%d",hammingWeight(n));',
80:'int n;scanf("%d",&n);IntArray r=countBits(n);print_ints(r);',
81:'int a,b;scanf("%d%d",&a,&b);printf("%d",getSum(a,b));',
82:'int n;scanf("%d",&n);TreeNode**a=calloc((size_t)n,sizeof(TreeNode*));for(int i=0;i<n;i++){a[i]=calloc(1,sizeof(TreeNode));scanf("%d",&a[i]->val);}for(int i=0;i<n;i++){if(2*i+1<n)a[i]->left=a[2*i+1];if(2*i+2<n)a[i]->right=a[2*i+2];}TreeNode*r=invertTree(n?a[0]:NULL);TreeNode**q=calloc((size_t)n,sizeof(TreeNode*));int h=0,t=0;if(r)q[t++]=r;int first=1;while(h<t){TreeNode*x=q[h++];if(!first)putchar(32);first=0;printf("%d",x->val);if(x->left)q[t++]=x->left;if(x->right)q[t++]=x->right;}',

83:'char*line=read_line();TreeNode*root=build_tree(line);printf("%d",maxDepth(root));',
84:'char*line=read_line();TreeNode*root=build_tree(line);printf("%d",diameterOfBinaryTree(root));',
85:'char*line=read_line();TreeNode*root=build_tree(line);printf("%s",isBalanced(root)?"true":"false");',
86:'char*l1=read_line();TreeNode*p=build_tree(l1);char*l2=read_line();TreeNode*q=build_tree(l2);printf("%s",isSameTree(p,q)?"true":"false");',
87:'char*l1=read_line();TreeNode*p=build_tree(l1);char*l2=read_line();TreeNode*q=build_tree(l2);printf("%s",isSubtree(p,q)?"true":"false");',

88:'char*line=read_line();TreeNode*root=build_tree(line);int pv,qv;scanf("%d%d",&pv,&qv);TreeNode*p=root,*q=root;while(p&&p->val!=pv)p=pv<p->val?p->left:p->right;while(q&&q->val!=qv)q=qv<q->val?q->left:q->right;TreeNode*ans=lowestCommonAncestor(root,p,q);if(ans)printf("%d",ans->val);',
89:'char*line=read_line();IntMatrix r=levelOrder(build_tree(line));for(int i=0;i<r.size;i++){for(int j=0;j<r.data[i].size;j++){if(j)putchar(32);printf("%d",r.data[i].data[j]);}if(i+1<r.size)putchar(10);}',
90:'char*line=read_line();IntArray r=rightSideView(build_tree(line));print_ints(r);',
91:'char*line=read_line();printf("%d",goodNodes(build_tree(line)));',
92:'char*line=read_line();printf("%s",isValidBST(build_tree(line))?"true":"false");',

93:'char*line=read_line();int k;scanf("%d",&k);TreeNode*root=build_tree(line);printf("%d",kthSmallest(root,k));',
94:'int n;scanf("%d",&n);IntArray pre=read_ints(n),in=read_ints(n);TreeNode*root=buildTree(pre,in);TreeNode**q=calloc(20000,sizeof(TreeNode*));int head=0,tail=0;if(root)q[tail++]=root;while(head<tail){TreeNode*x=q[head++];if(head>1)putchar(32);printf("%d",x->val);if(x->left)q[tail++]=x->left;if(x->right)q[tail++]=x->right;}',
95:'char*line=read_line();printf("%d",maxPathSum(build_tree(line)));',
96:'char*line=read_line();StringArray out=serializeDeserialize(build_tree(line));for(int i=0;i<out.size;i++){if(i)putchar(10);printf("%s",out.data[i]);}',
97:'char*first=read_line();int k=0;char*tok=strtok(first," \\t");if(tok)k=atoi(tok);IntArray nums={NULL,0};while((tok=strtok(NULL," \\t"))!=NULL){nums.data=realloc(nums.data,(size_t)(nums.size+1)*sizeof(int));nums.data[nums.size++]=atoi(tok);}char*second=read_line();IntArray adds={NULL,0};tok=strtok(second," \\t");while(tok){adds.data=realloc(adds.data,(size_t)(adds.size+1)*sizeof(int));adds.data[adds.size++]=atoi(tok);tok=strtok(NULL," \\t");}IntArray out=kthLargest(k,nums,adds);print_ints(out);',


98:'int n;scanf("%d",&n);IntArray v=read_ints(n);printf("%d",lastStoneWeight(v));',
99:'int n;scanf("%d",&n);IntMatrix p=read_int_matrix(n,2);int k;scanf("%d",&k);IntMatrix out=kClosest(p,k);for(int i=0;i<out.size;i++){if(i)putchar(10);print_ints(out.data[i]);}',
100:'int n;scanf("%d",&n);IntArray v=read_ints(n);int k;scanf("%d",&k);printf("%d",findKthLargest(v,k));',
101:'char *line=read_line();StringArray tasks={calloc(200000,sizeof(char*)),0};for(char *tok=strtok(line," ");tok;tok=strtok(NULL," "))tasks.data[tasks.size++]=dupstr(tok);int cooldown;scanf("%d",&cooldown);printf("%d",leastInterval(tasks,cooldown));',
101:'char *line=read_line();StringArray tasks={NULL,0};for(char *tok=strtok(line," ");tok;tok=strtok(NULL," ")){tasks.data=realloc(tasks.data,(size_t)(tasks.size+1)*sizeof(char*));tasks.data[tasks.size++]=dupstr(tok);}int cooldown;scanf("%d",&cooldown);printf("%d",leastInterval(tasks,cooldown));',
102:'int n;scanf("%d",&n);IntMatrix ops=read_int_matrix(n,3);IntMatrix out=designTwitter(ops);for(int i=0;i<out.size;i++){if(i)putchar(10);print_ints(out.data[i]);}',
103:'int q;scanf("%d",&q);IntMatrix ops=read_int_matrix(q,2);StringArray out=medianFinder(ops);for(int i=0;i<out.size;i++){if(i)putchar(10);printf("%s",out.data[i]);}',
104:'int n;scanf("%d",&n);IntArray a=read_ints(n);IntMatrix r=subsets(a);for(int i=0;i<r.size;i++){if(i)putchar(10);if(r.data[i].size==0){putchar(35);continue;}print_ints(r.data[i]);}',
105:'int n;scanf("%d",&n);IntArray a=read_ints(n);int target;scanf("%d",&target);IntMatrix r=combinationSum(a,target);for(int i=0;i<r.size;i++){if(i)putchar(10);print_ints(r.data[i]);}',
106:'int n;scanf("%d",&n);IntArray a=read_ints(n);IntMatrix r=permute(a);for(int i=0;i<r.size;i++){if(i)putchar(10);print_ints(r.data[i]);}',
107:'int n;scanf("%d",&n);IntArray a=read_ints(n);IntMatrix r=subsetsWithDup(a);for(int i=0;i<r.size;i++){if(i)putchar(10);if(r.data[i].size==0){putchar(35);continue;}print_ints(r.data[i]);}',

108:'char *line=read_line();IntArray a={calloc(256,sizeof(int)),0};for(char *tok=strtok(line," ");tok;tok=strtok(NULL," "))a.data[a.size++]=atoi(tok);int target;scanf("%d",&target);IntMatrix r=combinationSum2(a,target);for(int i=0;i<r.size;i++){if(i)putchar(10);print_ints(r.data[i]);}',
109:'int m,n;scanf("%d%d",&m,&n);CharMatrix board={calloc((size_t)m,sizeof(CharArray)),m};for(int i=0;i<m;i++){char row[4096];scanf("%4095s",row);board.data[i].size=n;board.data[i].data=calloc((size_t)n,sizeof(char));for(int j=0;j<n;j++)board.data[i].data[j]=row[j];}char word[4096];scanf("%4095s",word);printf("%s",exist(board,word)?"true":"false");',
110:'char s[10005];scanf("%10000s",s);StringMatrix r=partition(s);for(int i=0;i<r.size;i++){if(i)putchar(10);print_words(r.data[i]);}',
111:'char digits[10005];scanf("%10000s",digits);StringArray r=letterCombinations(digits);for(int i=0;i<r.size;i++){if(i)putchar(10);printf("%s",r.data[i]);}',
112:'int n;scanf("%d",&n);StringMatrix r=solveNQueens(n);for(int i=0;i<r.size;i++){if(i)putchar(10);print_words(r.data[i]);}',




113:'int n;scanf("%d",&n);StringMatrix ops={calloc((size_t)n,sizeof(StringArray)),n};for(int i=0;i<n;i++){char op[64],word[256];scanf("%63s%255s",op,word);ops.data[i].size=2;ops.data[i].data=calloc(2,sizeof(char*));ops.data[i].data[0]=dupstr(op);ops.data[i].data[1]=dupstr(word);}StringArray r=trie(ops);for(int i=0;i<r.size;i++){if(i)putchar(10);printf("%s",r.data[i]);}',
114:'int n;scanf("%d",&n);StringMatrix ops={calloc((size_t)n,sizeof(StringArray)),n};for(int i=0;i<n;i++){char op[64],word[256];scanf("%63s%255s",op,word);ops.data[i].size=2;ops.data[i].data=calloc(2,sizeof(char*));ops.data[i].data[0]=dupstr(op);ops.data[i].data[1]=dupstr(word);}StringArray r=wordDictionary(ops);for(int i=0;i<r.size;i++){if(i)putchar(10);printf("%s",r.data[i]);}',
115:'int m,n;scanf("%d%d",&m,&n);CharMatrix board={calloc((size_t)m,sizeof(CharArray)),m};for(int i=0;i<m;i++){char row[4096];scanf("%4095s",row);board.data[i].size=n;board.data[i].data=calloc((size_t)n,sizeof(char));for(int j=0;j<n;j++)board.data[i].data[j]=row[j];}int w;scanf("%d",&w);StringArray words=read_words(w);StringArray r=findWords(board,words);print_words(r);',
116:'int m,n;scanf("%d%d",&m,&n);CharMatrix grid={calloc((size_t)m,sizeof(CharArray)),m};for(int i=0;i<m;i++){char row[4096];scanf("%4095s",row);grid.data[i].size=n;grid.data[i].data=calloc((size_t)n,sizeof(char));for(int j=0;j<n;j++)grid.data[i].data[j]=row[j];}printf("%d",numIslands(grid));',
117:'int n;scanf("%d",&n);Node **nodes=calloc((size_t)n+1,sizeof(Node*));for(int i=1;i<=n;i++){nodes[i]=calloc(1,sizeof(Node));nodes[i]->val=i;}for(int i=1;i<=n;i++){int d;scanf("%d",&d);nodes[i]->neighbors=calloc((size_t)d,sizeof(Node*));nodes[i]->neighborsSize=d;for(int j=0;j<d;j++){int v;scanf("%d",&v);nodes[i]->neighbors[j]=nodes[v];}}Node*root=n?cloneGraph(nodes[1]):NULL;Node**copy=calloc((size_t)n+1,sizeof(Node*));if(root){Node**q=calloc((size_t)n+1,sizeof(Node*));int head=0,tail=0;q[tail++]=root;copy[root->val]=root;while(head<tail){Node*u=q[head++];for(int j=0;j<u->neighborsSize;j++){Node*v=u->neighbors[j];if(!copy[v->val]){copy[v->val]=v;q[tail++]=v;}}}}for(int i=1;i<=n;i++){if(i>1)putchar(10);if(copy[i])for(int j=0;j<copy[i]->neighborsSize;j++){if(j)putchar(32);printf("%d",copy[i]->neighbors[j]->val);}}'
,
118:'int m,n;scanf("%d%d",&m,&n);IntMatrix g=read_int_matrix(m,n);printf("%d",maxAreaOfIsland(g));',
119:'int m,n;scanf("%d%d",&m,&n);IntMatrix g=read_int_matrix(m,n);IntMatrix a=pacificAtlantic(g);for(int i=0;i<a.size;i++)for(int j=i+1;j<a.size;j++)if(a.data[i].data[0]>a.data[j].data[0]||(a.data[i].data[0]==a.data[j].data[0]&&a.data[i].data[1]>a.data[j].data[1])){IntArray z=a.data[i];a.data[i]=a.data[j];a.data[j]=z;}for(int i=0;i<a.size;i++){if(i)putchar(10);print_ints(a.data[i]);}',
120:'int m,n;scanf("%d%d",&m,&n);CharMatrix b={calloc((size_t)m,sizeof(CharArray)),m};for(int i=0;i<m;i++){b.data[i].size=n;b.data[i].data=calloc((size_t)n,sizeof(char));for(int j=0;j<n;j++)scanf(" %c",&b.data[i].data[j]);}CharMatrix a=solve(b);for(int i=0;i<a.size;i++){if(i)putchar(10);for(int j=0;j<a.data[i].size;j++){if(j)putchar(32);putchar(a.data[i].data[j]);}}',
121:'int m,n;scanf("%d%d",&m,&n);IntMatrix g=read_int_matrix(m,n);printf("%d",orangesRotting(g));',
122:'int n,m;scanf("%d%d",&n,&m);IntMatrix p=read_int_matrix(m,2);printf("%s",canFinish(n,p)?"true":"false");',
123:'int n,m;scanf("%d%d",&n,&m);IntMatrix p=read_int_matrix(m,2);IntArray a=findOrder(n,p);print_ints(a);',
124:'char b[256],e[256];int n;scanf("%255s%255s%d",b,e,&n);StringArray w=read_words(n);printf("%d",ladderLength(b,e,w));',
125:'int n,m,k;scanf("%d%d%d",&n,&m,&k);IntMatrix t=read_int_matrix(m,3);printf("%d",networkDelayTime(t,n,k));',
126:'int n;scanf("%d",&n);IntMatrix p=read_int_matrix(n,2);printf("%d",minCostConnectPoints(p));',
127:'int n,m,s,d,k;scanf("%d%d%d%d%d",&n,&m,&s,&d,&k);IntMatrix f=read_int_matrix(m,3);printf("%d",findCheapestPrice(n,f,s,d,k));',
128:'int n;scanf("%d",&n);IntMatrix g=read_int_matrix(n,n);printf("%d",swimInWater(g));',
129:'int n;scanf("%d",&n);StringMatrix t={calloc((size_t)n,sizeof(StringArray)),n};for(int i=0;i<n;i++){char from[256],to[256];scanf("%255s%255s",from,to);t.data[i].size=2;t.data[i].data=calloc(2,sizeof(char*));t.data[i].data[0]=dupstr(from);t.data[i].data[1]=dupstr(to);}StringArray a=findItinerary(t);for(int i=0;i<a.size;i++){if(i)putchar(32);printf("%s",a.data[i]);}',
129:'int n;scanf("%d",&n);StringMatrix t={calloc((size_t)n,sizeof(StringArray)),n};for(int i=0;i<n;i++){char from[4096],to[4096];scanf("%4095s%4095s",from,to);t.data[i].size=2;t.data[i].data=calloc(2,sizeof(char*));t.data[i].data[0]=dupstr(from);t.data[i].data[1]=dupstr(to);}StringArray a=findItinerary(t);for(int i=0;i<a.size;i++){if(i)putchar(32);printf("%s",a.data[i]);}',
130:'int n;scanf("%d",&n);printf("%d",climbStairs(n));',
131:'int n;scanf("%d",&n);IntArray c=read_ints(n);printf("%d",minCostClimbingStairs(c));',
132:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%d",rob(a));',
133:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%d",rob(a));',
134:'char *s=read_line();char *a=longestPalindrome(s);printf("%s",a);',
135:'char *s=read_line();printf("%d",countSubstrings(s));',
136:'char *s=read_line();printf("%d",numDecodings(s));',
137:'int n,amount;scanf("%d",&n);IntArray c=read_ints(n);scanf("%d",&amount);printf("%d",coinChange(c,amount));',
138:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%d",maxProduct(a));',
139:'char s[10000];int n;scanf("%9999s%d",s,&n);StringArray w=read_words(n);printf("%s",wordBreak(s,w)?"true":"false");',
140:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%d",lengthOfLIS(a));',
141:'int m,n;scanf("%d%d",&m,&n);printf("%d",uniquePaths(m,n));',
142:'char *a=read_line();char *b=read_line();printf("%d",longestCommonSubsequence(a,b));',
143:'char *a=read_line();char *b=read_line();printf("%d",minDistance(a,b));',
144:'int n;scanf("%d",&n);IntArray a=read_ints(n);printf("%d",maxCoins(a));'
}

def _c_driver(problem_index: int) -> str:
    helper = r"""
static char *dupstr(const char *s){size_t n=strlen(s)+1;char *p=malloc(n);if(p)memcpy(p,s,n);return p;}
static char *read_line(void){char b[65536];if(!fgets(b,sizeof b,stdin))b[0]=0;b[strcspn(b,"\r\n")]=0;return dupstr(b);}
static IntArray read_ints(int n){IntArray a={NULL,n};if(n>0)a.data=calloc((size_t)n,sizeof(int));for(int i=0;i<n;i++)scanf("%d",&a.data[i]);return a;}
static IntMatrix read_int_matrix(int m,int n){IntMatrix a={NULL,m};if(m>0)a.data=calloc((size_t)m,sizeof(IntArray));for(int i=0;i<m;i++)a.data[i]=read_ints(n);return a;}
static StringArray read_words(int n){StringArray a={NULL,n};if(n>0)a.data=calloc((size_t)n,sizeof(char*));for(int i=0;i<n;i++){char b[4096];scanf("%4095s",b);a.data[i]=dupstr(b);}return a;}
static StringMatrix read_string_matrix(int n){StringMatrix a={NULL,n};if(n>0)a.data=calloc((size_t)n,sizeof(StringArray));for(int i=0;i<n;i++){char op[32],key[256],val[4096],ts[64];scanf("%31s%255s",op,key);a.data[i].size=!strcmp(op,"set")?4:3;a.data[i].data=calloc((size_t)a.data[i].size,sizeof(char*));a.data[i].data[0]=dupstr(op);a.data[i].data[1]=dupstr(key);if(!strcmp(op,"set")){scanf("%4095s%63s",val,ts);a.data[i].data[2]=dupstr(val);a.data[i].data[3]=dupstr(ts);}else{scanf("%63s",ts);a.data[i].data[2]=dupstr(ts);}}return a;}
static void print_ints(IntArray a){for(int i=0;i<a.size;i++){if(i)putchar(' ');printf("%d",a.data[i]);}}
static void print_words(StringArray a){for(int i=0;i<a.size;i++){if(i)putchar(' ');printf("%s",a.data[i]);}}
static ListNode* list_from_array(IntArray a){ListNode d={0,NULL},*t=&d;for(int i=0;i<a.size;i++){t->next=calloc(1,sizeof(ListNode));t=t->next;t->val=a.data[i];}return d.next;}

static TreeNode* build_tree(char *line){
    char *copy=dupstr(line),*tok=strtok(copy," \t\r\n");
    if(!tok||!strcmp(tok,"null")||!strcmp(tok,"#"))return NULL;
    TreeNode *root=calloc(1,sizeof(TreeNode));root->val=atoi(tok);
    TreeNode **q=calloc(10000,sizeof(TreeNode*));int head=0,tail=0;q[tail++]=root;
    while((tok=strtok(NULL," \t\r\n"))!=NULL&&head<tail){TreeNode*n=q[head++];if(strcmp(tok,"null")&&strcmp(tok,"#")){n->left=calloc(1,sizeof(TreeNode));n->left->val=atoi(tok);q[tail++]=n->left;}
      tok=strtok(NULL," \t\r\n");if(!tok)break;if(strcmp(tok,"null")&&strcmp(tok,"#")){n->right=calloc(1,sizeof(TreeNode));n->right->val=atoi(tok);q[tail++]=n->right;}}
    return root;
}

static void print_list(ListNode*h){int f=1;while(h){if(!f)putchar(' ');f=0;printf("%d",h->val);h=h->next;}}
"""
    body = C_DRIVERS[problem_index]
    if problem_index == 24:
        body = 'int n;scanf("%d",&n);StringArray a=read_words(n);char *r=longestCommonPrefix(a);printf("%s",(r && r[0])?r:"-1");'
    return (
        "\n#include <stdio.h>\n#include <stdlib.h>\n#include <string.h>\n#include <stdbool.h>\n#include <math.h>\n#include <limits.h>\n"
        + helper + "\nint main(void){" + body + "return 0;}\n"
    )


def wrap_source(language: str, source: str, problem_index: int | None = None) -> str:
    if not isinstance(source, str) or not source.strip():
        raise AdvancedRunnerError("Write your Solution method before running tests.")
    if len(source) > 64_000:
        raise AdvancedRunnerError("Code exceeds the 64 KB limit.")
    if problem_index not in CPP:
        raise AdvancedRunnerError("Typed function runner is not available for this problem.")
    if language == "cpp":
        driver = "\nint main(){ios::sync_with_stdio(false);cin.tie(nullptr);\n" + CPP[problem_index][1] + "\nreturn 0;\n}\n"
        return source.rstrip() + driver
    if language == "python":
        return source.rstrip() + _python_driver(problem_index)
    if language == "java":
        return source.rstrip() + _java_driver(problem_index)
    if language == "c":
        return source.rstrip() + _c_driver(problem_index)
    raise AdvancedRunnerError("Typed execution drivers for this language are not yet available.")
