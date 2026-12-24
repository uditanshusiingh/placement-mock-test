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
}

def starter(language: str, problem_index: int) -> str:
    if language != "cpp":
        raise AdvancedRunnerError("Typed LeetCode-style editor is currently available in C++ only. Select C++.")
    if problem_index not in CPP:
        raise AdvancedRunnerError("Typed method template is not available for this problem.")
    signature = CPP[problem_index][0]
    return "#include <bits/stdc++.h>\nusing namespace std;\n\nclass Solution {\npublic:\n    " + signature + " {\n        // TODO: implement this method\n    }\n};"

def wrap_source(language: str, source: str, problem_index: int | None = None) -> str:
    if not isinstance(source, str) or not source.strip():
        raise AdvancedRunnerError("Write your Solution method before running tests.")
    if len(source) > 64_000:
        raise AdvancedRunnerError("Code exceeds the 64 KB limit.")
    if language != "cpp":
        raise AdvancedRunnerError("Typed LeetCode-style execution is currently available in C++ only. Select C++.")
    if problem_index not in CPP:
        raise AdvancedRunnerError("Typed function runner is not available for this problem.")
    driver = "\nint main(){ios::sync_with_stdio(false);cin.tie(nullptr);Solution x;\n" + CPP[problem_index][1] + "\nreturn 0;\n}\n"
    return source.rstrip() + "\n" + driver
