(()=>{'use strict';
// Removed redundant dashboard cards: analytics, topic arena and mock archive.
})();

(()=>{'use strict';
const typedMethods=[
'bool isPalindrome(string s)',
'vector<int> countVowelsConsonants(string s)',
'long long factorial(int n)',
'long long fib(int n)',
'bool isPrime(int n)',
'vector<long long> gcdLcm(long long a, long long b)',
'bool isArmstrong(long long n)',
'vector<long long> digitSumReverse(long long n)',
'int secondLargest(vector<int> nums)',
'string charFrequency(string s)',
'bool isAnagram(string s, string t)',
'vector<int> rotateLeft(vector<int> nums, int k)',
'int missingNumber(int n, vector<int> nums)',
'bool hasPairSum(vector<int> nums, int target)',
'long long maxSubArray(vector<int> nums)',
'string toBinary(int n)',
'vector<vector<int>> generate(int numRows)',
'vector<long long> diagonalSums(vector<vector<int>> matrix)',
'vector<string> wordCountLongest(string s)',
'vector<int> removeDuplicates(vector<int> nums)',
'bool isValid(string s)',
'int romanToInt(string s)',
'int searchPosition(vector<int> nums, int target)',
'int bubbleSortSwaps(vector<int> nums)',
'string longestCommonPrefix(vector<string> strs)',
'vector<int> twoSum(vector<int> nums, int target)',
'bool containsDuplicate(vector<int> nums)',
'bool isAnagram(string s, string t)',
'vector<vector<string>> groupAnagrams(vector<string> strs)',
'vector<int> topKFrequent(vector<int> nums, int k)',
'vector<int> productExceptSelf(vector<int> nums)',
'int longestConsecutive(vector<int> nums)',
'int search(vector<int> nums, int target)',
'bool searchMatrix(vector<vector<int>> matrix, int target)',
'int minEatingSpeed(vector<int> piles, int h)',
'int findMin(vector<int> nums)',
'int search(vector<int> nums, int target)',
'vector<string> timeMap(vector<vector<string>> operations)',
'double findMedianSortedArrays(vector<int> nums1, vector<int> nums2)'
];
const typedStarter=i=>'#include <bits/stdc++.h>\nusing namespace std;\n\nclass Solution {\npublic:\n    '+typedMethods[i]+' {\n        // TODO: implement this method\n    }\n};';
const original=window.drawPracticeCoding;
if(typeof original!=='function')return;
window.drawPracticeCoding=function(problemIndex){
 if(window.advancedCodingReturn){
  if(problemIndex<0||problemIndex>=typedMethods.length){
   alert('Typed LeetCode-style interface is not available for this problem yet.');
   return;
  }
  window.editorLanguage='cpp';
  const starter=typedStarter(problemIndex);
  const drafts=window.advancedFunctionDrafts||{};
  const saved=drafts[problemIndex]||{};
  if(!saved.cpp||saved.cpp.includes('solve(')){
   saved.cpp=starter;
   drafts[problemIndex]=saved;
   window.advancedFunctionDrafts=drafts;
   try{window.saveAdvancedFunctionDrafts&&window.saveAdvancedFunctionDrafts()}catch(e){}
  }
  window.ADVANCED_PRACTICE_STARTERS.cpp=starter;
 }
 const result=original.apply(this,arguments);
 if(window.advancedCodingReturn){
  document.querySelectorAll('[data-practice-lang]').forEach(button=>{
   if(button.dataset.practiceLang!=='cpp')button.hidden=true;
  });
  const note=document.querySelector('.practice-editor-note');
  if(note)note.innerHTML='Implement the typed <code>Solution</code> method shown below. The runner generates <code>main()</code>, parses each test input, calls your method and checks its returned value. Do not write <code>main()</code> or use standard input/output.';
  const heading=document.querySelector('.practice-editor-panel h2');
  if(heading)heading.textContent='C++ · LeetCode-style Solution';
 }
 return result;
};
})();
