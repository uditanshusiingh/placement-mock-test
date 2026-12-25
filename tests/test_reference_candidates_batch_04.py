"""Independent reference candidates for Advanced Coding problems 30-39.

Forty hand-authored candidates are executed through the production submission runner.
All hidden fixtures must produce Accepted; deliberate mutants must produce Wrong Answer.
"""
import json
import shutil
import unittest
from pathlib import Path

from advanced_function_runner import starter, wrap_source, _c_default, _split_signature
from runner import Handler

ROOT = Path(__file__).resolve().parents[1]
BANK = json.loads((ROOT / "advanced_hidden_cases.json").read_text(encoding="utf-8"))
LANGUAGES = ("c", "cpp", "java", "python")

CORRECT = {
"c": {
30: "int n=nums.size;int*out=calloc((size_t)n,sizeof(int));long long p=1;for(int i=0;i<n;i++){out[i]=(int)p;p*=nums.data[i];}p=1;for(int i=n-1;i>=0;i--){out[i]=(int)(out[i]*p);p*=nums.data[i];}return (IntArray){out,n};",
31: "if(nums.size==0)return 0;int*a=malloc((size_t)nums.size*sizeof(int));memcpy(a,nums.data,(size_t)nums.size*sizeof(int));for(int i=1;i<nums.size;i++){int v=a[i],j=i-1;while(j>=0&&a[j]>v){a[j+1]=a[j];j--;}a[j+1]=v;}int best=1,cur=1;for(int i=1;i<nums.size;i++){if((long long)a[i]==(long long)a[i-1]+1){cur++;if(cur>best)best=cur;}else if(a[i]!=a[i-1])cur=1;}free(a);return best;",
32: "int lo=0,hi=nums.size-1;while(lo<=hi){int mid=lo+(hi-lo)/2;if(nums.data[mid]==target)return mid;if(nums.data[mid]<target)lo=mid+1;else hi=mid-1;}return -1;",
33: "int m=matrix.size;if(!m)return 0;int n=matrix.data[0].size;int lo=0,hi=m*n-1;while(lo<=hi){int mid=lo+(hi-lo)/2,v=matrix.data[mid/n].data[mid%n];if(v==target)return 1;if(v<target)lo=mid+1;else hi=mid-1;}return 0;",
34: "if(piles.size==0)return 0;int lo=1,hi=0;for(int i=0;i<piles.size;i++)if(piles.data[i]>hi)hi=piles.data[i];while(lo<hi){int mid=lo+(hi-lo)/2;long long hours=0;for(int i=0;i<piles.size;i++)hours+=(piles.data[i]+(long long)mid-1)/mid;if(hours<=h)hi=mid;else lo=mid+1;}return lo;",
35: "int lo=0,hi=nums.size-1;while(lo<hi){int mid=lo+(hi-lo)/2;if(nums.data[mid]>nums.data[hi])lo=mid+1;else hi=mid;}return nums.data[lo];",
36: "int lo=0,hi=nums.size-1;while(lo<=hi){int mid=lo+(hi-lo)/2;if(nums.data[mid]==target)return mid;if(nums.data[lo]<=nums.data[mid]){if(nums.data[lo]<=target&&target<nums.data[mid])hi=mid-1;else lo=mid+1;}else{if(nums.data[mid]<target&&target<=nums.data[hi])lo=mid+1;else hi=mid-1;}}return -1;",
37: "char**out=calloc((size_t)operations.size,sizeof(char*));int count=0;for(int i=0;i<operations.size;i++){char**op=operations.data[i].data;if(strcmp(op[0],\"get\")!=0)continue;int query=atoi(op[2]),best=-2147483647;const char*value=\"-1\";for(int j=0;j<=i;j++){char**s=operations.data[j].data;if(strcmp(s[0],\"set\")==0&&strcmp(s[1],op[1])==0){int ts=atoi(s[3]);if(ts<=query&&ts>best){best=ts;value=s[2];}}}out[count]=malloc(strlen(value)+1);strcpy(out[count++],value);}return (StringArray){out,count};",
38: "if(nums1.size>nums2.size)return findMedianSortedArrays(nums2,nums1);int n=nums1.size,m=nums2.size,lo=0,hi=n;while(lo<=hi){int i=(lo+hi)/2,j=(n+m+1)/2-i;int al=i?nums1.data[i-1]:-2147483647,ar=i<n?nums1.data[i]:2147483647,bl=j?nums2.data[j-1]:-2147483647,br=j<m?nums2.data[j]:2147483647;if(al<=br&&bl<=ar){int left=al>bl?al:bl;if((n+m)%2)return left;int right=ar<br?ar:br;return ((double)left+(double)right)/2.0;}if(al>br)hi=i-1;else lo=i+1;}return 0.0;",
39: "int l=0,r=(int)strlen(s)-1;while(l<r){while(l<r&&!isalnum((unsigned char)s[l]))l++;while(l<r&&!isalnum((unsigned char)s[r]))r--;if(tolower((unsigned char)s[l])!=tolower((unsigned char)s[r]))return 0;l++;r--;}return 1;"
},
"cpp": {
30: "int n=nums.size();vector<int> out(n,1);long long p=1;for(int i=0;i<n;i++){out[i]=(int)p;p*=nums[i];}p=1;for(int i=n-1;i>=0;i--){out[i]=(int)(out[i]*p);p*=nums[i];}return out;",
31: "unordered_set<int>s(nums.begin(),nums.end());int best=0;for(int x:s)if(x==INT_MIN||!s.count(x-1)){int len=1;long long y=(long long)x+1;while(y<=INT_MAX&&s.count((int)y)){len++;y++;}best=max(best,len);}return best;",
32: "auto it=lower_bound(nums.begin(),nums.end(),target);return it!=nums.end()&&*it==target?(int)(it-nums.begin()):-1;",
33: "if(matrix.empty()||matrix[0].empty())return false;int m=matrix.size(),n=matrix[0].size(),lo=0,hi=m*n-1;while(lo<=hi){int mid=lo+(hi-lo)/2,v=matrix[mid/n][mid%n];if(v==target)return true;if(v<target)lo=mid+1;else hi=mid-1;}return false;",
34: "int lo=1,hi=*max_element(piles.begin(),piles.end());while(lo<hi){int mid=lo+(hi-lo)/2;long long hours=0;for(int p:piles)hours+=(p+(long long)mid-1)/mid;if(hours<=h)hi=mid;else lo=mid+1;}return lo;",
35: "int lo=0,hi=(int)nums.size()-1;while(lo<hi){int mid=lo+(hi-lo)/2;if(nums[mid]>nums[hi])lo=mid+1;else hi=mid;}return nums[lo];",
36: "int lo=0,hi=(int)nums.size()-1;while(lo<=hi){int mid=lo+(hi-lo)/2;if(nums[mid]==target)return mid;if(nums[lo]<=nums[mid]){if(nums[lo]<=target&&target<nums[mid])hi=mid-1;else lo=mid+1;}else{if(nums[mid]<target&&target<=nums[hi])lo=mid+1;else hi=mid-1;}}return -1;",
37: "map<string,map<int,string>> store;vector<string>out;for(auto &op:operations){if(op[0]==\"set\")store[op[1]][stoi(op[3])]=op[2];else{auto &v=store[op[1]];auto it=v.upper_bound(stoi(op[2]));out.push_back(it==v.begin()?\"-1\":prev(it)->second);}}return out;",
38: "if(nums1.size()>nums2.size())return findMedianSortedArrays(nums2,nums1);int n=nums1.size(),m=nums2.size(),lo=0,hi=n;while(lo<=hi){int i=(lo+hi)/2,j=(n+m+1)/2-i;int al=i?nums1[i-1]:INT_MIN,ar=i<n?nums1[i]:INT_MAX,bl=j?nums2[j-1]:INT_MIN,br=j<m?nums2[j]:INT_MAX;if(al<=br&&bl<=ar){int left=max(al,bl);if((n+m)%2)return left;return ((double)left+min(ar,br))/2.0;}if(al>br)hi=i-1;else lo=i+1;}return 0.0;",
39: "int l=0,r=(int)s.size()-1;while(l<r){while(l<r&&!isalnum((unsigned char)s[l]))l++;while(l<r&&!isalnum((unsigned char)s[r]))r--;if(tolower((unsigned char)s[l])!=tolower((unsigned char)s[r]))return false;l++;r--;}return true;"
},
"java": {
30: "int n=nums.size();int[]out=new int[n];Arrays.fill(out,1);long p=1;for(int i=0;i<n;i++){out[i]=(int)p;p*=nums.get(i);}p=1;for(int i=n-1;i>=0;i--){out[i]=(int)(out[i]*p);p*=nums.get(i);}return out;",
31: "Set<Integer>s=new HashSet<>(nums);int best=0;for(int x:s)if(x==Integer.MIN_VALUE||!s.contains(x-1)){int len=1;long y=(long)x+1;while(y<=Integer.MAX_VALUE&&s.contains((int)y)){len++;y++;}best=Math.max(best,len);}return best;",
32: "int lo=0,hi=nums.size()-1;while(lo<=hi){int mid=lo+(hi-lo)/2;if(nums.get(mid)==target)return mid;if(nums.get(mid)<target)lo=mid+1;else hi=mid-1;}return -1;",
33: "if(matrix.isEmpty()||matrix.get(0).isEmpty())return false;int m=matrix.size(),n=matrix.get(0).size(),lo=0,hi=m*n-1;while(lo<=hi){int mid=lo+(hi-lo)/2,v=matrix.get(mid/n).get(mid%n);if(v==target)return true;if(v<target)lo=mid+1;else hi=mid-1;}return false;",
34: "int lo=1,hi=Collections.max(piles);while(lo<hi){int mid=lo+(hi-lo)/2;long hours=0;for(int p:piles)hours+=(p+(long)mid-1)/mid;if(hours<=h)hi=mid;else lo=mid+1;}return lo;",
35: "int lo=0,hi=nums.size()-1;while(lo<hi){int mid=lo+(hi-lo)/2;if(nums.get(mid)>nums.get(hi))lo=mid+1;else hi=mid;}return nums.get(lo);",
36: "int lo=0,hi=nums.size()-1;while(lo<=hi){int mid=lo+(hi-lo)/2;if(nums.get(mid)==target)return mid;if(nums.get(lo)<=nums.get(mid)){if(nums.get(lo)<=target&&target<nums.get(mid))hi=mid-1;else lo=mid+1;}else{if(nums.get(mid)<target&&target<=nums.get(hi))lo=mid+1;else hi=mid-1;}}return -1;",
37: "Map<String,TreeMap<Integer,String>>store=new HashMap<>();List<String>out=new ArrayList<>();for(List<String>op:operations){if(op.get(0).equals(\"set\"))store.computeIfAbsent(op.get(1),z->new TreeMap<>()).put(Integer.parseInt(op.get(3)),op.get(2));else{TreeMap<Integer,String>v=store.get(op.get(1));Map.Entry<Integer,String>e=v==null?null:v.floorEntry(Integer.parseInt(op.get(2)));out.add(e==null?\"-1\":e.getValue());}}return out;",
38: "if(nums1.size()>nums2.size())return findMedianSortedArrays(nums2,nums1);int n=nums1.size(),m=nums2.size(),lo=0,hi=n;while(lo<=hi){int i=(lo+hi)/2,j=(n+m+1)/2-i;int al=i>0?nums1.get(i-1):Integer.MIN_VALUE,ar=i<n?nums1.get(i):Integer.MAX_VALUE,bl=j>0?nums2.get(j-1):Integer.MIN_VALUE,br=j<m?nums2.get(j):Integer.MAX_VALUE;if(al<=br&&bl<=ar){int left=Math.max(al,bl);if((n+m)%2==1)return left;return ((double)left+Math.min(ar,br))/2.0;}if(al>br)hi=i-1;else lo=i+1;}return 0.0;",
39: "int l=0,r=s.length()-1;while(l<r){while(l<r&&!Character.isLetterOrDigit(s.charAt(l)))l++;while(l<r&&!Character.isLetterOrDigit(s.charAt(r)))r--;if(Character.toLowerCase(s.charAt(l))!=Character.toLowerCase(s.charAt(r)))return false;l++;r--;}return true;"
},
"python": {
30: "        n = len(nums)\n        out = [1] * n\n        p = 1\n        for i in range(n): out[i] = p; p *= nums[i]\n        p = 1\n        for i in range(n - 1, -1, -1): out[i] *= p; p *= nums[i]\n        return out",
31: "        values = set(nums)\n        best = 0\n        for x in values:\n            if x - 1 not in values:\n                y = x\n                while y in values: y += 1\n                best = max(best, y - x)\n        return best",
32: "        lo, hi = 0, len(nums) - 1\n        while lo <= hi:\n            mid = (lo + hi) // 2\n            if nums[mid] == target: return mid\n            if nums[mid] < target: lo = mid + 1\n            else: hi = mid - 1\n        return -1",
33: "        if not matrix or not matrix[0]: return False\n        m, n = len(matrix), len(matrix[0])\n        lo, hi = 0, m * n - 1\n        while lo <= hi:\n            mid = (lo + hi) // 2\n            value = matrix[mid // n][mid % n]\n            if value == target: return True\n            if value < target: lo = mid + 1\n            else: hi = mid - 1\n        return False",
34: "        lo, hi = 1, max(piles)\n        while lo < hi:\n            mid = (lo + hi) // 2\n            if sum((p + mid - 1) // mid for p in piles) <= h: hi = mid\n            else: lo = mid + 1\n        return lo",
35: "        lo, hi = 0, len(nums) - 1\n        while lo < hi:\n            mid = (lo + hi) // 2\n            if nums[mid] > nums[hi]: lo = mid + 1\n            else: hi = mid\n        return nums[lo]",
36: "        lo, hi = 0, len(nums) - 1\n        while lo <= hi:\n            mid = (lo + hi) // 2\n            if nums[mid] == target: return mid\n            if nums[lo] <= nums[mid]:\n                if nums[lo] <= target < nums[mid]: hi = mid - 1\n                else: lo = mid + 1\n            else:\n                if nums[mid] < target <= nums[hi]: lo = mid + 1\n                else: hi = mid - 1\n        return -1",
37: "        store = {}\n        out = []\n        for op in operations:\n            if op[0] == 'set': store.setdefault(op[1], {})[int(op[3])] = op[2]\n            else:\n                values = store.get(op[1], {})\n                eligible = [ts for ts in values if ts <= int(op[2])]\n                out.append(values[max(eligible)] if eligible else '-1')\n        return out",
38: "        if len(nums1) > len(nums2): nums1, nums2 = nums2, nums1\n        n, m = len(nums1), len(nums2)\n        lo, hi = 0, n\n        while lo <= hi:\n            i = (lo + hi) // 2\n            j = (n + m + 1) // 2 - i\n            al = nums1[i - 1] if i else float('-inf')\n            ar = nums1[i] if i < n else float('inf')\n            bl = nums2[j - 1] if j else float('-inf')\n            br = nums2[j] if j < m else float('inf')\n            if al <= br and bl <= ar:\n                left = max(al, bl)\n                return left if (n + m) % 2 else (left + min(ar, br)) / 2\n            if al > br: hi = i - 1\n            else: lo = i + 1\n        return 0.0",
39: "        left, right = 0, len(s) - 1\n        while left < right:\n            while left < right and not s[left].isalnum(): left += 1\n            while left < right and not s[right].isalnum(): right -= 1\n            if s[left].lower() != s[right].lower(): return False\n            left += 1; right -= 1\n        return True"
}
}

WRONG = {
"c": {30:"return (IntArray){NULL,0};",31:"return 0;",32:"return -1;",33:"return 0;",34:"return 1;",35:"return 0;",36:"return -1;",37:"return (StringArray){NULL,0};",38:"return 0.0;",39:"return 0;"},
"cpp": {30:"return {};",31:"return 0;",32:"return -1;",33:"return false;",34:"return 1;",35:"return 0;",36:"return -1;",37:"return {};",38:"return 0.0;",39:"return false;"},
"java": {30:"return new int[0];",31:"return 0;",32:"return -1;",33:"return false;",34:"return 1;",35:"return 0;",36:"return -1;",37:"return new ArrayList<>();",38:"return 0.0;",39:"return false;"},
"python": {30:"        return []",31:"        return 0",32:"        return -1",33:"        return False",34:"        return 1",35:"        return 0",36:"        return -1",37:"        return []",38:"        return 0.0",39:"        return False"}
}

def _candidate_source(language, problem, body):
    source = starter(language, problem)
    if language == "python":
        import re
        source = re.sub(r"        # TODO: implement this method\n        [^\n]+", body, source, count=1)
    elif language == "c":
        ret = _split_signature(__import__("advanced_function_runner").CPP[problem][0])[0]
        source = source.replace(_c_default(ret), body, 1)
    else:
        source = __import__("re").sub(r"// TODO: implement this method(?:\\n[ \\t]*return [^;\\n]+;)?", body, source, count=1)
    return wrap_source(language, source, problem)


class _Capture:
    def send_json(self, status, payload):
        self.status, self.payload = status, payload


def _execute(language, problem, source):
    capture = _Capture()
    Handler.run_solution(capture, language, problem, source,
                         [(c["input"], c["output"]) for c in BANK[problem]],
                         visible_count=0, submit_mode=True)
    if capture.status != 200:
        raise AssertionError((language, problem, capture.status, capture.payload))
    return capture.payload


class ReferenceCandidateBatch04Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing = [name for name in ("gcc", "g++", "javac", "java") if not shutil.which(name)]
        if missing:
            raise unittest.SkipTest("Missing required language toolchains: " + ", ".join(missing))

    def test_correct_candidates_accepted_for_problems_30_through_39(self):
        for problem in range(30, 40):
            self.assertTrue(BANK[problem], f"missing fixtures for {problem}")
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, CORRECT[language][problem]))
                    self.assertEqual(result["verdict"], "Accepted", result)
                    self.assertEqual(result["passed"], result["total"])
                    self.assertEqual(result["total"], len(BANK[problem]))

    def test_wrong_candidates_rejected_for_problems_30_through_39(self):
        for problem in range(30, 40):
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, WRONG[language][problem]))
                    self.assertEqual(result["verdict"], "Wrong Answer", result)
                    self.assertLess(result["passed"], result["total"])


if __name__ == "__main__":
    unittest.main()
