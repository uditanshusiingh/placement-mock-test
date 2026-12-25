"""Independent reference candidates for Advanced Coding problems 10-19.

Forty language-specific solutions are executed through the production runner.
Every fixture must be Accepted; a type-correct mutant for every pair must be
classified Wrong Answer.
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
10: "int f[256]={0}; for(const unsigned char*p=(const unsigned char*)s;*p;p++)f[*p]++; for(const unsigned char*p=(const unsigned char*)t;*p;p++)f[*p]--; for(int i=0;i<256;i++)if(f[i])return 0; return 1;",
11: "if(nums.size==0)return (IntArray){NULL,0}; int shift=((k%nums.size)+nums.size)%nums.size; int*out=calloc((size_t)nums.size,sizeof(int)); for(int i=0;i<nums.size;i++)out[i]=nums.data[(i+shift)%nums.size]; return (IntArray){out,nums.size};",
12: "long long expected=(long long)n*(n+1)/2,actual=0; for(int i=0;i<nums.size;i++)actual+=nums.data[i]; return (int)(expected-actual);",
13: "for(int i=0;i<nums.size;i++)for(int j=i+1;j<nums.size;j++)if(nums.data[i]+nums.data[j]==target)return 1; return 0;",
14: "if(nums.size==0)return 0; long long best=nums.data[0],cur=best; for(int i=1;i<nums.size;i++){cur=cur>0?cur+nums.data[i]:nums.data[i];if(cur>best)best=cur;} return best;",
15: "static char out[40]; int i=0; unsigned int x=(unsigned int)n; do{out[i++]=(char)('0'+(x&1u));x>>=1;}while(x); for(int j=0;j<i/2;j++){char c=out[j];out[j]=out[i-1-j];out[i-1-j]=c;}out[i]=0;return out;",
16: "IntArray *rows=calloc((size_t)numRows,sizeof(IntArray)); for(int i=0;i<numRows;i++){rows[i].size=i+1;rows[i].data=calloc((size_t)(i+1),sizeof(int));rows[i].data[0]=rows[i].data[i]=1;for(int j=1;j<i;j++)rows[i].data[j]=rows[i-1].data[j-1]+rows[i-1].data[j];} return (IntMatrix){rows,numRows};",
17: "static long long sums[2];sums[0]=sums[1]=0;for(int i=0;i<matrix.size;i++)for(int j=0;j<matrix.data[i].size;j++){if(i==j)sums[0]+=matrix.data[i].data[j];if(i+j==matrix.size-1)sums[1]+=matrix.data[i].data[j];}return (LongArray){sums,2};",
18: "static char countbuf[32],longest[4096];static char*parts[2];char *copy=dupstr(s);int count=0,best=0;longest[0]=0;char *tok=strtok(copy,\" \\t\\r\\n\");while(tok){count++;int len=(int)strlen(tok);if(len>best){best=len;strncpy(longest,tok,sizeof(longest)-1);longest[sizeof(longest)-1]=0;}tok=strtok(NULL,\" \\t\\r\\n\");}snprintf(countbuf,sizeof(countbuf),\"%d\",count);parts[0]=countbuf;parts[1]=longest;return (StringArray){parts,2};",
19: "int *out=calloc((size_t)nums.size,sizeof(int));int n=0;for(int i=0;i<nums.size;i++){int seen=0;for(int j=0;j<n;j++)if(out[j]==nums.data[i]){seen=1;break;}if(!seen)out[n++]=nums.data[i];}return (IntArray){out,n};"
},
"cpp": {
10: "if(s.size()!=t.size())return false; int f[256]={0};for(unsigned char c:s)f[c]++;for(unsigned char c:t)f[c]--;for(int x:f)if(x)return false;return true;",
11: "if(nums.empty())return {};k=((k%(int)nums.size())+(int)nums.size())%(int)nums.size();rotate(nums.begin(),nums.begin()+k,nums.end());return nums;",
12: "long long sum=(long long)n*(n+1)/2;for(int x:nums)sum-=x;return (int)sum;",
13: "unordered_set<int> seen;for(int x:nums){if(seen.count(target-x))return true;seen.insert(x);}return false;",
14: "long long best=LLONG_MIN,cur=0;for(int x:nums){cur=max((long long)x,cur+x);best=max(best,cur);}return best;",
15: "if(n==0)return string(\"0\");string out;unsigned int x=(unsigned int)n;while(x){out.push_back(char('0'+(x&1u)));x>>=1;}reverse(out.begin(),out.end());return out;",
16: "vector<vector<int>> r;for(int i=0;i<numRows;i++){r.push_back(vector<int>(i+1,1));for(int j=1;j<i;j++)r[i][j]=r[i-1][j-1]+r[i-1][j];}return r;",
17: "long long a=0,b=0;for(int i=0;i<(int)matrix.size();i++)for(int j=0;j<(int)matrix[i].size();j++){if(i==j)a+=matrix[i][j];if(i+j==(int)matrix.size()-1)b+=matrix[i][j];}return {a,b};",
18: "istringstream in(s);string word,longest;int count=0;while(in>>word){count++;if(word.size()>longest.size())longest=word;}return {to_string(count),longest};",
19: "vector<int> out;unordered_set<int> seen;for(int x:nums)if(seen.insert(x).second)out.push_back(x);return out;"
},
"java": {
10: "if(s.length()!=t.length())return false;int[] f=new int[65536];for(char c:s.toCharArray())f[c]++;for(char c:t.toCharArray())f[c]--;for(int x:f)if(x!=0)return false;return true;",
11: "int n=nums.length;if(n==0)return new int[0];int shift=((k%n)+n)%n;int[]out=new int[n];for(int i=0;i<n;i++)out[i]=nums[(i+shift)%n];return out;",
12: "long sum=(long)n*(n+1)/2;for(int x:nums)sum-=x;return (int)sum;",
13: "Set<Integer> seen=new HashSet<>();for(int x:nums){if(seen.contains(target-x))return true;seen.add(x);}return false;",
14: "long best=Long.MIN_VALUE,cur=0;for(int x:nums){cur=Math.max((long)x,cur+x);best=Math.max(best,cur);}return best;",
15: "return Integer.toBinaryString(n);",
16: "List<List<Integer>> out=new ArrayList<>();for(int i=0;i<numRows;i++){List<Integer> row=new ArrayList<>(Collections.nCopies(i+1,1));for(int j=1;j<i;j++)row.set(j,out.get(i-1).get(j-1)+out.get(i-1).get(j));out.add(row);}return out;",
17: "long a=0,b=0;for(int i=0;i<matrix.size();i++)for(int j=0;j<matrix.get(i).size();j++){if(i==j)a+=matrix.get(i).get(j);if(i+j==matrix.size()-1)b+=matrix.get(i).get(j);}return Arrays.asList(a,b);",
18: "String[] words=s.trim().isEmpty()?new String[0]:s.trim().split(\"\\\\s+\");String longest=\"\";for(String w:words)if(w.length()>longest.length())longest=w;return Arrays.asList(Integer.toString(words.length),longest);",
19: "int[]out=new int[nums.length];Set<Integer>seen=new HashSet<>();int z=0;for(int x:nums)if(seen.add(x))out[z++]=x;return Arrays.copyOf(out,z);"
},
"python": {
10: "        if len(s) != len(t): return False\n        from collections import Counter\n        return Counter(s) == Counter(t)",
11: "        if not nums: return []\n        k %= len(nums)\n        return nums[k:] + nums[:k]",
12: "        return n * (n + 1) // 2 - sum(nums)",
13: "        seen = set()\n        for value in nums:\n            if target - value in seen: return True\n            seen.add(value)\n        return False",
14: "        best = current = nums[0]\n        for value in nums[1:]:\n            current = max(value, current + value)\n            best = max(best, current)\n        return best",
15: "        return bin(n)[2:]",
16: "        rows = []\n        for i in range(numRows):\n            row = [1] * (i + 1)\n            for j in range(1, i): row[j] = rows[i - 1][j - 1] + rows[i - 1][j]\n            rows.append(row)\n        return rows",
17: "        n = len(matrix)\n        return [sum(matrix[i][i] for i in range(n)), sum(matrix[i][n - 1 - i] for i in range(n))]",
18: "        words = s.split()\n        return [str(len(words)), max(words, key=len, default='')]",
19: "        result = []\n        seen = set()\n        for value in nums:\n            if value not in seen: result.append(value); seen.add(value)\n        return result"
}
}

WRONG = {
"c": {
10:"return 0;",11:"return (IntArray){NULL,0};",12:"return 0;",13:"return 0;",14:"return 0;",15:"return \"0\";",16:"return (IntMatrix){NULL,0};",17:"static long long z[2]={0,0};return (LongArray){z,2};",18:"static char *z[2]={\"0\",\"\"};return (StringArray){z,2};",19:"return (IntArray){NULL,0};"
},
"cpp": {
10:"return false;",11:"return {};",12:"return 0;",13:"return false;",14:"return 0;",15:"return string();",16:"return {};",17:"return {0,0};",18:"return {\"0\",\"\"};",19:"return {};"
},
"java": {
10:"return false;",11:"return new int[0];",12:"return 0;",13:"return false;",14:"return 0L;",15:"return \"0\";",16:"return new ArrayList<>();",17:"return Arrays.asList(0L,0L);",18:"return Arrays.asList(\"0\",\"\");",19:"return new int[0];"
},
"python": {
10:"        return False",11:"        return []",12:"        return 0",13:"        return False",14:"        return 0",15:"        return '0'",16:"        return []",17:"        return [0, 0]",18:"        return ['0', '']",19:"        return []"
}
}

class _Capture:
    def send_json(self, status, payload):
        self.status, self.payload = status, payload


def _candidate_source(language, problem, body):
    source = starter(language, problem)
    if language == "python":
        import re
        source = re.sub(r"        # TODO: implement this method\n        [^\n]+", body, source, count=1)
    elif language == "c":
        ret = _split_signature(__import__("advanced_function_runner").CPP[problem][0])[0]
        source = source.replace(_c_default(ret), body, 1)
        source = source.replace("#include <ctype.h>", "#include <ctype.h>\nstatic char *dupstr(const char *s);", 1)
        if problem == 18:
            source = source.replace("#include <ctype.h>", "#include <ctype.h>\n#include <stdio.h>", 1)
        source = source.replace("#include <ctype.h>", "#include <ctype.h>\n#include <stdio.h>\nstatic char *dupstr(const char *s);", 1)
    else:
        source = __import__("re").sub(r"// TODO: implement this method(?:\n[ \t]*return [^;\n]+;)?", body, source, count=1)
    return wrap_source(language, source, problem)


def _execute(language, problem, source):
    capture = _Capture()
    Handler.run_solution(capture, language, problem, source,
                         [(c["input"], c["output"]) for c in BANK[problem]],
                         visible_count=0, submit_mode=True)
    if capture.status != 200:
        raise AssertionError((language, problem, capture.status, capture.payload))
    return capture.payload


class ReferenceCandidateBatch02Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing = [name for name in ("gcc", "g++", "javac", "java") if not shutil.which(name)]
        if missing:
            raise unittest.SkipTest("Missing required language toolchains: " + ", ".join(missing))

    def test_correct_candidates_accepted_for_problems_10_through_19(self):
        for problem in range(10, 20):
            self.assertTrue(BANK[problem], f"missing fixtures for {problem}")
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, CORRECT[language][problem]))
                    self.assertEqual(result["verdict"], "Accepted", result)
                    self.assertEqual(result["passed"], result["total"])
                    self.assertEqual(result["total"], len(BANK[problem]))

    def test_wrong_candidates_rejected_for_problems_10_through_19(self):
        for problem in range(10, 20):
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, WRONG[language][problem]))
                    self.assertEqual(result["verdict"], "Wrong Answer", result)
                    self.assertLess(result["passed"], result["total"])


if __name__ == "__main__":
    unittest.main()
