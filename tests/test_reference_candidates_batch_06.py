"""Independent four-language reference candidates for Advanced Coding 50-59."""
import json
import re
import shutil
import unittest
from pathlib import Path

from advanced_function_runner import starter, wrap_source, _c_default, _split_signature
from runner import Handler

ROOT = Path(__file__).resolve().parents[1]
BANK = json.loads((ROOT / "advanced_hidden_cases.json").read_text(encoding="utf-8"))
LANGUAGES = ("c", "cpp", "java", "python")

PY = {
50: "        st=[]\n        best=0\n        for i,h in enumerate(heights+[0]):\n            start=i\n            while st and st[-1][1]>h:\n                j,v=st.pop(); best=max(best,v*(i-j)); start=j\n            st.append((start,h))\n        return best",
51: "        low=float('inf'); best=0\n        for p in prices:\n            low=min(low,p); best=max(best,p-low)\n        return best",
52: "        last={}; left=best=0\n        for right,ch in enumerate(s):\n            if ch in last: left=max(left,last[ch]+1)\n            last[ch]=right; best=max(best,right-left+1)\n        return best",
53: "        count={}; left=best=0; most=0\n        for right,ch in enumerate(s):\n            count[ch]=count.get(ch,0)+1; most=max(most,count[ch])\n            while right-left+1-most>k:\n                count[s[left]]-=1; left+=1\n            best=max(best,right-left+1)\n        return best",
54: "        from collections import Counter\n        need=Counter(s1); have=Counter(); left=0\n        for right,ch in enumerate(s2):\n            have[ch]+=1\n            if right-left+1>len(s1):\n                have[s2[left]]-=1; left+=1\n            if right-left+1==len(s1) and have==need: return True\n        return len(s1)==0",
55: "        from collections import Counter\n        need=Counter(t); missing=len(t); left=0; best=(10**9,0,0)\n        for right,ch in enumerate(s):\n            if need[ch]>0: missing-=1\n            need[ch]-=1\n            while missing==0:\n                if right-left+1<best[0]: best=(right-left+1,left,right+1)\n                need[s[left]]+=1\n                if need[s[left]]>0: missing+=1\n                left+=1\n        return s[best[1]:best[2]] if best[0]!=10**9 else ''",
56: "        from collections import deque\n        q=deque(); out=[]\n        for i,x in enumerate(nums):\n            while q and q[0]<=i-k: q.popleft()\n            while q and nums[q[-1]]<=x: q.pop()\n            q.append(i)\n            if i>=k-1: out.append(nums[q[0]])\n        return out",
57: "        out=[]\n        for a,b in intervals:\n            if b<newInterval[0]: out.append([a,b])\n            elif newInterval[1]<a: out.append(newInterval); newInterval=[a,b]\n            else: newInterval=[min(newInterval[0],a),max(newInterval[1],b)]\n        out.append(newInterval); return out",
58: "        intervals.sort(); out=[]\n        for a,b in intervals:\n            if not out or a>out[-1][1]: out.append([a,b])\n            else: out[-1][1]=max(out[-1][1],b)\n        return out",
59: "        intervals.sort(key=lambda x:x[1]); end=float('-inf'); removed=0\n        for a,b in intervals:\n            if a<end: removed+=1\n            else: end=b\n        return removed"
}

CPP = {
50: "vector<pair<int,int>> st; long long best=0; for(int i=0;i<=(int)heights.size();i++){int h=i==(int)heights.size()?0:heights[i],start=i;while(!st.empty()&&st.back().second>h){auto [j,v]=st.back();st.pop_back();best=max(best,(long long)v*(i-j));start=j;}st.push_back({start,h});}return best;",
51: "int low=INT_MAX,best=0;for(int p:prices){low=min(low,p);best=max(best,p-low);}return best;",
52: "vector<int> last(256,-1);int left=0,best=0;for(int i=0;i<(int)s.size();i++){unsigned char c=s[i];left=max(left,last[c]+1);last[c]=i;best=max(best,i-left+1);}return best;",
53: "vector<int> cnt(256);int left=0,best=0,mx=0;for(int r=0;r<(int)s.size();r++){mx=max(mx,++cnt[(unsigned char)s[r]]);while(r-left+1-mx>k)cnt[(unsigned char)s[left++]]--;best=max(best,r-left+1);}return best;",
54: "if(s1.empty())return true;if(s1.size()>s2.size())return false;vector<int>a(256),b(256);for(unsigned char c:s1)a[c]++;for(int i=0;i<(int)s2.size();i++){b[(unsigned char)s2[i]]++;if(i>=(int)s1.size())b[(unsigned char)s2[i-s1.size()]]--;if(b==a)return true;}return false;",
55: "if(t.empty())return string();vector<int> need(256);for(unsigned char c:t)need[c]++;int missing=t.size(),left=0,best=INT_MAX,bs=0;for(int r=0;r<(int)s.size();r++){if(need[(unsigned char)s[r]]-->0)missing--;while(!missing){if(r-left+1<best){best=r-left+1;bs=left;}if(++need[(unsigned char)s[left++]]>0)missing++;}}return best==INT_MAX?string():s.substr(bs,best);",
56: "deque<int> q;vector<int> out;for(int i=0;i<(int)nums.size();i++){while(!q.empty()&&q.front()<=i-k)q.pop_front();while(!q.empty()&&nums[q.back()]<=nums[i])q.pop_back();q.push_back(i);if(i>=k-1)out.push_back(nums[q.front()]);}return out;",
57: "vector<vector<int>> out;for(auto x:intervals){if(x[1]<newInterval[0])out.push_back(x);else if(newInterval[1]<x[0]){out.push_back(newInterval);newInterval=x;}else{newInterval[0]=min(newInterval[0],x[0]);newInterval[1]=max(newInterval[1],x[1]);}}out.push_back(newInterval);return out;",
58: "sort(intervals.begin(),intervals.end());vector<vector<int>> out;for(auto x:intervals){if(out.empty()||x[0]>out.back()[1])out.push_back(x);else out.back()[1]=max(out.back()[1],x[1]);}return out;",
59: "sort(intervals.begin(),intervals.end(),[](auto&a,auto&b){return a[1]<b[1];});int end=INT_MIN,removed=0;for(auto x:intervals){if(x[0]<end)removed++;else end=x[1];}return removed;"
}
JAVA = {
50: "        int[] st=new int[heights.length+1]; int top=0; long best=0; for(int i=0;i<=heights.length;i++){int h=i==heights.length?0:heights[i],start=i;while(top>0&&heights[st[top-1]]>h){int j=st[--top];best=Math.max(best,(long)heights[j]*(i-j));start=j;}st[top++]=start;}return best;",
51: "        int low=Integer.MAX_VALUE,best=0;for(int p:prices){low=Math.min(low,p);best=Math.max(best,p-low);}return best;",
52: "        int[] last=new int[65536];Arrays.fill(last,-1);int left=0,best=0;for(int i=0;i<s.length();i++){char c=s.charAt(i);left=Math.max(left,last[c]+1);last[c]=i;best=Math.max(best,i-left+1);}return best;",
53: "        int[] cnt=new int[65536];int left=0,best=0,mx=0;for(int r=0;r<s.length();r++){mx=Math.max(mx,++cnt[s.charAt(r)]);while(r-left+1-mx>k)cnt[s.charAt(left++)]--;best=Math.max(best,r-left+1);}return best;",
54: "        if(s1.length()==0)return true;if(s1.length()>s2.length())return false;int[]a=new int[65536],b=new int[65536];for(char c:s1.toCharArray())a[c]++;for(int i=0;i<s2.length();i++){b[s2.charAt(i)]++;if(i>=s1.length())b[s2.charAt(i-s1.length())]--;if(Arrays.equals(a,b))return true;}return false;",
55: "        if(t.isEmpty())return \"\";int[] need=new int[65536];for(char c:t.toCharArray())need[c]++;int missing=t.length(),left=0,best=Integer.MAX_VALUE,start=0;for(int r=0;r<s.length();r++){if(need[s.charAt(r)]-->0)missing--;while(missing==0){if(r-left+1<best){best=r-left+1;start=left;}if(++need[s.charAt(left++)]>0)missing++;}}return best==Integer.MAX_VALUE?\"\":s.substring(start,start+best);",
56: "        Deque<Integer>q=new ArrayDeque<>();List<Integer>out=new ArrayList<>();for(int i=0;i<nums.length;i++){while(!q.isEmpty()&&q.peekFirst()<=i-k)q.removeFirst();while(!q.isEmpty()&&nums[q.peekLast()]<=nums[i])q.removeLast();q.addLast(i);if(i>=k-1)out.add(nums[q.peekFirst()]);}return out.stream().mapToInt(Integer::intValue).toArray();",
57: "        List<List<Integer>>out=new ArrayList<>();for(List<Integer>x:intervals){if(x.get(1)<newInterval[0])out.add(x);else if(newInterval[1]<x.get(0)){out.add(Arrays.asList(newInterval[0],newInterval[1]));newInterval=new int[]{x.get(0),x.get(1)};}else{newInterval[0]=Math.min(newInterval[0],x.get(0));newInterval[1]=Math.max(newInterval[1],x.get(1));}}out.add(Arrays.asList(newInterval[0],newInterval[1]));return out;",
58: "        intervals.sort((a,b)->Integer.compare(a.get(0),b.get(0)));List<List<Integer>>out=new ArrayList<>();for(List<Integer>x:intervals){if(out.isEmpty()||x.get(0)>out.get(out.size()-1).get(1))out.add(new ArrayList<>(x));else{List<Integer>z=out.get(out.size()-1);z.set(1,Math.max(z.get(1),x.get(1)));}}return out;",
59: "        intervals.sort((a,b)->Integer.compare(a.get(1),b.get(1)));int end=Integer.MIN_VALUE,removed=0;for(List<Integer>x:intervals){if(x.get(0)<end)removed++;else end=x.get(1);}return removed;"
}
C = {
50: "int top=0;int*idx=malloc((size_t)(heights.size+1)*sizeof(int));long long best=0;for(int i=0;i<=heights.size;i++){int h=i==heights.size?0:heights.data[i],start=i;while(top&&heights.data[idx[top-1]]>h){int j=idx[--top];long long area=(long long)heights.data[j]*(i-j);if(area>best)best=area;start=j;}idx[top++]=start;}return best;",
51: "int low=INT_MAX,best=0;for(int i=0;i<prices.size;i++){if(prices.data[i]<low)low=prices.data[i];if(prices.data[i]-low>best)best=prices.data[i]-low;}return best;",
52: "int last[256];for(int i=0;i<256;i++)last[i]=-1;int left=0,best=0;for(int i=0;s[i];i++){unsigned char c=s[i];if(last[c]+1>left)left=last[c]+1;last[c]=i;if(i-left+1>best)best=i-left+1;}return best;",
53: "int cnt[256]={0},left=0,best=0,mx=0;for(int r=0;s[r];r++){int c=(unsigned char)s[r];if(++cnt[c]>mx)mx=cnt[c];while(r-left+1-mx>k)cnt[(unsigned char)s[left++]]--;if(r-left+1>best)best=r-left+1;}return best;",
54: "int a[256]={0},b[256]={0};for(int i=0;s1[i];i++)a[(unsigned char)s1[i]]++;int n=strlen(s1),m=strlen(s2);if(n>m)return 0;for(int i=0;i<m;i++){b[(unsigned char)s2[i]]++;if(i>=n)b[(unsigned char)s2[i-n]]--;if(i>=n-1&&memcmp(a,b,sizeof(a))==0)return 1;}return n==0;",
55: "int need[256]={0};for(int i=0;t[i];i++)need[(unsigned char)t[i]]++;int missing=strlen(t),left=0,best=INT_MAX,start=0;for(int r=0;s[r];r++){if(need[(unsigned char)s[r]]-->0)missing--;while(!missing){if(r-left+1<best){best=r-left+1;start=left;}if(++need[(unsigned char)s[left++]]>0)missing++;}}char*out=calloc((size_t)(best==INT_MAX?1:best+1),1);if(best!=INT_MAX)memcpy(out,s+start,(size_t)best);return out;",
56: "int n=nums.size;int*q=malloc((size_t)n*sizeof(int));int head=0,tail=0;int*out=malloc((size_t)n*sizeof(int));int count=0;for(int i=0;i<n;i++){while(head<tail&&q[head]<=i-k)head++;while(head<tail&&nums.data[q[tail-1]]<=nums.data[i])tail--;q[tail++]=i;if(i>=k-1)out[count++]=nums.data[q[head]];}return (IntArray){out,count};",
57: "IntArray*tmp=malloc((size_t)(intervals.size+1)*sizeof(IntArray));int count=0;int a=newInterval.data[0],b=newInterval.data[1],i=0;while(i<intervals.size&&intervals.data[i].data[1]<a)tmp[count++]=intervals.data[i++];while(i<intervals.size&&intervals.data[i].data[0]<=b){if(intervals.data[i].data[0]<a)a=intervals.data[i].data[0];if(intervals.data[i].data[1]>b)b=intervals.data[i].data[1];i++;}int*v=malloc(2*sizeof(int));v[0]=a;v[1]=b;tmp[count++]=(IntArray){v,2};while(i<intervals.size)tmp[count++]=intervals.data[i++];return (IntMatrix){tmp,count};",
58: "for(int i=0;i<intervals.size;i++)for(int j=i+1;j<intervals.size;j++)if(intervals.data[j].data[0]<intervals.data[i].data[0]){IntArray t=intervals.data[i];intervals.data[i]=intervals.data[j];intervals.data[j]=t;}IntArray*out=malloc((size_t)intervals.size*sizeof(IntArray));int count=0;for(int i=0;i<intervals.size;i++){int a=intervals.data[i].data[0],b=intervals.data[i].data[1];if(!count||a>out[count-1].data[1]){int*v=malloc(2*sizeof(int));v[0]=a;v[1]=b;out[count++]=(IntArray){v,2};}else if(b>out[count-1].data[1])out[count-1].data[1]=b;}return (IntMatrix){out,count};",
59: "for(int i=0;i<intervals.size;i++)for(int j=i+1;j<intervals.size;j++)if(intervals.data[j].data[1]<intervals.data[i].data[1]){IntArray t=intervals.data[i];intervals.data[i]=intervals.data[j];intervals.data[j]=t;}int end=INT_MIN,removed=0;for(int i=0;i<intervals.size;i++){int a=intervals.data[i].data[0],b=intervals.data[i].data[1];if(a<end)removed++;else end=b;}return removed;"
}

WRONG = {
"c": {50:"return 0;",51:"return 0;",52:"return 0;",53:"return 0;",54:"return 0;",55:"return dupstr(\"\");",56:"return (IntArray){NULL,0};",57:"return (IntMatrix){NULL,0};",58:"return (IntMatrix){NULL,0};",59:"return 0;"},
"cpp": {50:"return 0;",51:"return 0;",52:"return 0;",53:"return 0;",54:"return false;",55:"return string();",56:"return {};",57:"return {};",58:"return {};",59:"return 0;"},
"java": {50:"return 0L;",51:"return 0;",52:"return 0;",53:"return 0;",54:"return false;",55:"return \"\";",56:"return new int[0];",57:"return new ArrayList<>();",58:"return new ArrayList<>();",59:"return 0;"},
"python": {50:"        return 0",51:"        return 0",52:"        return 0",53:"        return 0",54:"        return False",55:"        return ''",56:"        return []",57:"        return []",58:"        return []",59:"        return 0"}
}

def _candidate_source(language, problem, body):
    source = starter(language, problem)
    if language == "python":
        source = re.sub(r"        # TODO: implement this method\n        [^\n]+", body, source, count=1)
    elif language == "c":
        import advanced_function_runner as afr
        ret = _split_signature(afr.CPP[problem][0])[0]
        source = re.sub(re.escape(_c_default(ret)), lambda _: body, source, count=1)
        source = source.replace("#include <ctype.h>", "#include <ctype.h>\n#include <limits.h>\nstatic char *dupstr(const char *s);", 1)
    else:
        source = __import__("re").sub(r"// TODO: implement this method(?:\n[ \t]*return [^;\n]+;)?", body, source, count=1)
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

class ReferenceCandidateBatch06Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing = [name for name in ("gcc", "g++", "javac", "java") if not shutil.which(name)]
        if missing:
            raise unittest.SkipTest("Missing required language toolchains: " + ", ".join(missing))

    def test_correct_candidates_accepted_for_problems_50_through_59(self):
        for problem in range(50, 60):
            self.assertTrue(BANK[problem], f"missing fixtures for {problem}")
            for language, bodies in (("c", C), ("cpp", CPP), ("java", JAVA), ("python", PY)):
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, bodies[problem]))
                    self.assertEqual(result["verdict"], "Accepted", result)
                    self.assertEqual(result["passed"], result["total"])
                    self.assertEqual(result["total"], len(BANK[problem]))

    def test_wrong_candidates_rejected_for_problems_50_through_59(self):
        for problem in range(50, 60):
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, WRONG[language][problem]))
                    self.assertEqual(result["verdict"], "Wrong Answer", result)
                    self.assertLess(result["passed"], result["total"])

if __name__ == "__main__":
    unittest.main()
