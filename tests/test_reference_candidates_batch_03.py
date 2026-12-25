"""Independent reference candidates for Advanced Coding problems 20-29.

Forty hand-authored candidates are run through the production submission runner.
All fixtures must produce Accepted; deliberate mutants must produce Wrong Answer.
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
20: "char *st=malloc(strlen(s)+1);int top=0;for(int i=0;s[i];i++){char c=s[i];if(c=='('||c=='['||c=='{')st[top++]=c;else if(c==')'||c==']'||c=='}'){if(!top)return 0;char o=st[--top];if(!((o=='('&&c==')')||(o=='['&&c==']')||(o=='{'&&c=='}')))return 0;}else return 0;}return top==0;",
21: "int total=0;for(int i=0;s[i];i++){int a=s[i]=='I'?1:s[i]=='V'?5:s[i]=='X'?10:s[i]=='L'?50:s[i]=='C'?100:s[i]=='D'?500:s[i]=='M'?1000:0;int b=s[i+1]=='I'?1:s[i+1]=='V'?5:s[i+1]=='X'?10:s[i+1]=='L'?50:s[i+1]=='C'?100:s[i+1]=='D'?500:s[i+1]=='M'?1000:0;total+=(a<b?-a:a);}return total;",
22: "int lo=0,hi=nums.size;while(lo<hi){int mid=lo+(hi-lo)/2;if(nums.data[mid]<target)lo=mid+1;else hi=mid;}return lo+1;",
23: "long long swaps=0;for(int i=0;i<nums.size;i++){int changed=0;for(int j=0;j+1<nums.size-i;j++)if(nums.data[j]>nums.data[j+1]){int t=nums.data[j];nums.data[j]=nums.data[j+1];nums.data[j+1]=t;swaps++;changed=1;}if(!changed)break;}return (int)swaps;",
24: "if(strs.size==0)return \"\";int len=(int)strlen(strs.data[0]);for(int i=1;i<strs.size;i++){int j=0;while(j<len&&strs.data[i][j]&&strs.data[i][j]==strs.data[0][j])j++;len=j;}char*out=malloc((size_t)len+1);memcpy(out,strs.data[0],(size_t)len);out[len]=0;return out;",
25: "for(int i=0;i<nums.size;i++)for(int j=i+1;j<nums.size;j++)if(nums.data[i]+nums.data[j]==target){int*out=malloc(2*sizeof(int));out[0]=i;out[1]=j;return (IntArray){out,2};}return (IntArray){NULL,0};",
26: "for(int i=0;i<nums.size;i++)for(int j=0;j<i;j++)if(nums.data[i]==nums.data[j])return 1;return 0;",
27: "int f[256]={0};if(strlen(s)!=strlen(t))return 0;for(const unsigned char*p=(const unsigned char*)s;*p;p++)f[*p]++;for(const unsigned char*p=(const unsigned char*)t;*p;p++)f[*p]--;for(int i=0;i<256;i++)if(f[i])return 0;return 1;",
28: "StringArray *groups=calloc((size_t)strs.size,sizeof(StringArray));int (*freq)[256]=calloc((size_t)strs.size,sizeof(*freq));int gcount=0;for(int i=0;i<strs.size;i++){int f[256]={0};for(const unsigned char*p=(const unsigned char*)strs.data[i];*p;p++)f[*p]++;int g=0;for(;g<gcount;g++){int same=1;for(int c=0;c<256;c++)if(freq[g][c]!=f[c]){same=0;break;}if(same)break;}if(g==gcount){memcpy(freq[g],f,sizeof(f));groups[g].data=calloc((size_t)strs.size,sizeof(char*));groups[g].size=0;gcount++;}int n=groups[g].size++;groups[g].data[n]=malloc(strlen(strs.data[i])+1);strcpy(groups[g].data[n],strs.data[i]);}return (StringMatrix){groups,gcount};",
29: "int *vals=calloc((size_t)nums.size,sizeof(int)),*counts=calloc((size_t)nums.size,sizeof(int)),*first=calloc((size_t)nums.size,sizeof(int)),*used=calloc((size_t)nums.size,sizeof(int));int m=0;for(int i=0;i<nums.size;i++){int j=0;while(j<m&&vals[j]!=nums.data[i])j++;if(j==m){vals[m]=nums.data[i];counts[m]=0;first[m]=i;m++;}counts[j]++;}int k2=k<m?k:m;int*out=calloc((size_t)k2,sizeof(int));for(int z=0;z<k2;z++){int best=-1;for(int j=0;j<m;j++)if(!used[j]&&(best<0||counts[j]>counts[best]||(counts[j]==counts[best]&&first[j]<first[best])))best=j;used[best]=1;out[z]=vals[best];}return (IntArray){out,k2};"
},
"cpp": {
20: "stack<char> st;for(char c:s){if(c=='('||c=='['||c=='{')st.push(c);else{if(st.empty())return false;char o=st.top();st.pop();if(!((o=='('&&c==')')||(o=='['&&c==']')||(o=='{'&&c=='}')))return false;}}return st.empty();",
21: "unordered_map<char,int> v={{'I',1},{'V',5},{'X',10},{'L',50},{'C',100},{'D',500},{'M',1000}};int total=0;for(int i=0;i<(int)s.size();i++){int x=v[s[i]];if(i+1<(int)s.size()&&x<v[s[i+1]])total-=x;else total+=x;}return total;",
22: "return (int)(lower_bound(nums.begin(),nums.end(),target)-nums.begin())+1;",
23: "long long swaps=0;for(int i=0;i<(int)nums.size();i++){bool changed=false;for(int j=0;j+1<(int)nums.size()-i;j++)if(nums[j]>nums[j+1]){swap(nums[j],nums[j+1]);swaps++;changed=true;}if(!changed)break;}return (int)swaps;",
24: "if(strs.empty())return string();string p=strs[0];for(int i=1;i<(int)strs.size();i++){size_t j=0;while(j<p.size()&&j<strs[i].size()&&p[j]==strs[i][j])j++;p.resize(j);}return p;",
25: "unordered_map<int,int> next;int bi=-1,bj=-1;for(int i=(int)nums.size()-1;i>=0;i--){auto it=next.find(target-nums[i]);if(it!=next.end()){bi=i;bj=it->second;}next[nums[i]]=i;}return bi<0?vector<int>{}:vector<int>{bi,bj};",
26: "unordered_set<int> seen;for(int x:nums)if(!seen.insert(x).second)return true;return false;",
27: "if(s.size()!=t.size())return false;int f[256]={0};for(unsigned char c:s)f[c]++;for(unsigned char c:t)f[c]--;for(int x:f)if(x)return false;return true;",
28: "map<string,vector<string>> buckets;for(const string&w:strs){string key=w;sort(key.begin(),key.end());buckets[key].push_back(w);}vector<vector<string>> out;unordered_set<string> emitted;for(const string&w:strs){string key=w;sort(key.begin(),key.end());if(emitted.insert(key).second)out.push_back(buckets[key]);}return out;",
29: "unordered_map<int,int> freq,first;for(int i=0;i<(int)nums.size();i++){freq[nums[i]]++;if(!first.count(nums[i]))first[nums[i]]=i;}vector<int> vals;for(auto &p:freq)vals.push_back(p.first);sort(vals.begin(),vals.end(),[&](int a,int b){return freq[a]!=freq[b]?freq[a]>freq[b]:first[a]<first[b];});if(k<(int)vals.size())vals.resize(k);return vals;"
},
"java": {
20: "Deque<Character> st=new ArrayDeque<>();for(char c:s.toCharArray()){if(c=='('||c=='['||c=='{')st.push(c);else{if(st.isEmpty())return false;char o=st.pop();if(!((o=='('&&c==')')||(o=='['&&c==']')||(o=='{'&&c=='}')))return false;}}return st.isEmpty();",
21: "Map<Character,Integer> v=Map.of('I',1,'V',5,'X',10,'L',50,'C',100,'D',500,'M',1000);int total=0;for(int i=0;i<s.length();i++){int x=v.get(s.charAt(i));if(i+1<s.length()&&x<v.get(s.charAt(i+1)))total-=x;else total+=x;}return total;",
22: "int lo=0,hi=nums.length;while(lo<hi){int mid=lo+(hi-lo)/2;if(nums[mid]<target)lo=mid+1;else hi=mid;}return lo+1;",
23: "int[]a=nums.clone();int swaps=0;for(int i=0;i<a.length;i++){boolean changed=false;for(int j=0;j+1<a.length-i;j++)if(a[j]>a[j+1]){int t=a[j];a[j]=a[j+1];a[j+1]=t;swaps++;changed=true;}if(!changed)break;}return swaps;",
24: "if(strs.isEmpty())return \"\";String p=strs.get(0);for(int i=1;i<strs.size();i++){int j=0;while(j<p.length()&&j<strs.get(i).length()&&p.charAt(j)==strs.get(i).charAt(j))j++;p=p.substring(0,j);}return p;",
25: "Map<Integer,Integer>next=new HashMap<>();int bi=-1,bj=-1;for(int i=nums.length-1;i>=0;i--){Integer j=next.get(target-nums[i]);if(j!=null){bi=i;bj=j;}next.put(nums[i],i);}return bi<0?new int[0]:new int[]{bi,bj};",
26: "Set<Integer> seen=new HashSet<>();for(int x:nums)if(!seen.add(x))return true;return false;",
27: "if(s.length()!=t.length())return false;int[] f=new int[65536];for(char c:s.toCharArray())f[c]++;for(char c:t.toCharArray())f[c]--;for(int x:f)if(x!=0)return false;return true;",
28: "Map<String,List<String>> buckets=new LinkedHashMap<>();for(String w:strs){char[] a=w.toCharArray();Arrays.sort(a);String key=new String(a);buckets.computeIfAbsent(key,z->new ArrayList<>()).add(w);}return new ArrayList<>(buckets.values());",
29: "Map<Integer,Integer>freq=new HashMap<>(),first=new HashMap<>();for(int i=0;i<nums.length;i++){int x=nums[i];freq.put(x,freq.getOrDefault(x,0)+1);first.putIfAbsent(x,i);}List<Integer>out=new ArrayList<>(freq.keySet());out.sort((a,b)->freq.get(a).equals(freq.get(b))?Integer.compare(first.get(a),first.get(b)):Integer.compare(freq.get(b),freq.get(a)));int z=Math.min(k,out.size());int[]r=new int[z];for(int i=0;i<z;i++)r[i]=out.get(i);return r;"
},
"python": {
20: "        pairs = {')': '(', ']': '[', '}': '{'}\n        stack = []\n        for ch in s:\n            if ch in '([{': stack.append(ch)\n            elif ch in pairs:\n                if not stack or stack.pop() != pairs[ch]: return False\n            else: return False\n        return not stack",
21: "        values = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}\n        total = 0\n        for i, ch in enumerate(s):\n            value = values[ch]\n            total += -value if i + 1 < len(s) and value < values[s[i + 1]] else value\n        return total",
22: "        lo, hi = 0, len(nums)\n        while lo < hi:\n            mid = (lo + hi) // 2\n            if nums[mid] < target: lo = mid + 1\n            else: hi = mid\n        return lo + 1",
23: "        swaps = 0\n        a = list(nums)\n        for end in range(len(a) - 1, 0, -1):\n            changed = False\n            for i in range(end):\n                if a[i] > a[i + 1]: a[i], a[i + 1] = a[i + 1], a[i]; swaps += 1; changed = True\n            if not changed: break\n        return swaps",
24: "        if not strs: return ''\n        prefix = strs[0]\n        for word in strs[1:]:\n            i = 0\n            while i < len(prefix) and i < len(word) and prefix[i] == word[i]: i += 1\n            prefix = prefix[:i]\n        return prefix",
25: "        next_index={}; bi=bj=-1\n        for i in range(len(nums)-1,-1,-1):\n            j=next_index.get(target-nums[i])\n            if j is not None: bi,bj=i,j\n            next_index[nums[i]]=i\n        return [bi,bj] if bi>=0 else []",
26: "        return len(set(nums)) != len(nums)",
27: "        from collections import Counter\n        return Counter(s) == Counter(t)",
28: "        from collections import defaultdict\n        groups = defaultdict(list)\n        for word in strs: groups[''.join(sorted(word))].append(word)\n        return list(groups.values())",
29: "        from collections import Counter\n        freq = Counter(nums)\n        first = {}\n        for i, value in enumerate(nums): first.setdefault(value, i)\n        return sorted(freq, key=lambda x: (-freq[x], first[x]))[:k]"
}
}

WRONG = {
"c": {20:"return 0;",21:"return 0;",22:"return 0;",23:"return 0;",24:"return \"\";",25:"return (IntArray){NULL,0};",26:"return 0;",27:"return 0;",28:"return (StringMatrix){NULL,0};",29:"return (IntArray){NULL,0};"},
"cpp": {20:"return false;",21:"return 0;",22:"return 0;",23:"return 0;",24:"return string();",25:"return {};",26:"return false;",27:"return false;",28:"return {};",29:"return {};"},
"java": {20:"return false;",21:"return 0;",22:"return 0;",23:"return 0;",24:"return \"\";",25:"return new int[0];",26:"return false;",27:"return false;",28:"return new ArrayList<>();",29:"return new int[0];"},
"java": {20:"return false;",21:"return 0;",22:"return 0;",23:"return 0;",24:"return \"\";",25:"return new int[]{-1,-1};",26:"return false;",27:"return false;",28:"return new ArrayList<>();",29:"return new int[0];"},
"python": {20:"        return False",21:"        return 0",22:"        return 0",23:"        return 0",24:"        return ''",25:"        return []",26:"        return False",27:"        return False",28:"        return []",29:"        return []"}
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
    else:
        source = __import__("re").sub(r"// TODO: implement this method(?:\n[ \t]*return [^;\n]+;)?", body, source, count=1)
    return wrap_source(language, source, problem)


def _execute(language, problem, source):
    capture = _Capture()
    Handler.run_solution(capture, language, problem, source,
                         [(c["input"], c["output"]) for c in BANK[problem]],
                         visible_count=(len(BANK[problem]) if problem==25 else 0), submit_mode=True)
    if capture.status != 200:
        raise AssertionError((language, problem, capture.status, capture.payload))
    return capture.payload


class ReferenceCandidateBatch03Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing = [name for name in ("gcc", "g++", "javac", "java") if not shutil.which(name)]
        if missing:
            raise unittest.SkipTest("Missing required language toolchains: " + ", ".join(missing))

    def test_correct_candidates_accepted_for_problems_20_through_29(self):
        for problem in range(20, 30):
            self.assertTrue(BANK[problem], f"missing fixtures for {problem}")
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, CORRECT[language][problem]))
                    self.assertEqual(result["verdict"], "Accepted", result)
                    self.assertEqual(result["passed"], result["total"])
                    self.assertEqual(result["total"], len(BANK[problem]))

    def test_wrong_candidates_rejected_for_problems_20_through_29(self):
        for problem in range(20, 30):
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, WRONG[language][problem]))
                    self.assertEqual(result["verdict"], "Wrong Answer", result)
                    self.assertLess(result["passed"], result["total"])


if __name__ == "__main__":
    unittest.main()
