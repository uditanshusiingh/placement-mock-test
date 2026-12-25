"""Four-language reference candidates for Advanced Coding 140-144."""
import json, re, shutil, unittest
from pathlib import Path
from advanced_function_runner import starter, wrap_source, _c_default, _split_signature, CPP
from runner import Handler

ROOT = Path(__file__).resolve().parents[1]
BANK = json.loads((ROOT / "advanced_hidden_cases.json").read_text(encoding="utf-8"))
LANGUAGES = ("c", "cpp", "java", "python")

PY = {
140: """        if not nums: return 0
        tails=[]
        import bisect
        for x in nums:
            i=bisect.bisect_left(tails,x)
            if i==len(tails): tails.append(x)
            else: tails[i]=x
        return len(tails)""",
141: """        if m<=0 or n<=0: return 0
        dp=[1]*n
        for _ in range(1,m):
            for j in range(1,n): dp[j]+=dp[j-1]
        return dp[-1]""",
142: """        if len(text1)<len(text2): text1,text2=text2,text1
        dp=[0]*(len(text2)+1)
        for a in text1:
            prev=0
            for j,b in enumerate(text2,1):
                old=dp[j]
                dp[j]=prev+1 if a==b else max(dp[j],dp[j-1])
                prev=old
        return dp[-1]""",
143: """        if len(word1)<len(word2): word1,word2=word2,word1
        dp=list(range(len(word2)+1))
        for i,a in enumerate(word1,1):
            prev=dp[0]; dp[0]=i
            for j,b in enumerate(word2,1):
                old=dp[j]
                dp[j]=prev if a==b else 1+min(prev,dp[j],dp[j-1])
                prev=old
        return dp[-1]""",
144: """        a=[1]+nums+[1]
        n=len(nums)
        dp=[[0]*(n+2) for _ in range(n+2)]
        for length in range(1,n+1):
            for left in range(1,n-length+2):
                right=left+length-1
                for k in range(left,right+1):
                    dp[left][right]=max(dp[left][right],a[left-1]*a[k]*a[right+1]+dp[left][k-1]+dp[k+1][right])
        return dp[1][n] if n else 0"""
}

CPP_BODY = {
140: "vector<int> t;for(int x:nums){auto it=lower_bound(t.begin(),t.end(),x);if(it==t.end())t.push_back(x);else *it=x;}return (int)t.size();",
141: "if(m<=0||n<=0)return 0;vector<int>d(n,1);for(int i=1;i<m;i++)for(int j=1;j<n;j++)d[j]+=d[j-1];return d[n-1];",
142: "if(text1.size()<text2.size())swap(text1,text2);vector<int>d(text2.size()+1);for(char a:text1){int prev=0;for(int j=1;j<=text2.size();j++){int old=d[j];d[j]=a==text2[j-1]?prev+1:max(d[j],d[j-1]);prev=old;}}return d.back();",
143: "if(word1.size()<word2.size())swap(word1,word2);vector<int>d(word2.size()+1);iota(d.begin(),d.end(),0);for(int i=1;i<=word1.size();i++){int prev=d[0];d[0]=i;for(int j=1;j<=word2.size();j++){int old=d[j];d[j]=word1[i-1]==word2[j-1]?prev:1+min({prev,d[j],d[j-1]});prev=old;}}return d.back();",
144: "int n=nums.size();vector<long long>a(n+2,1);for(int i=0;i<n;i++)a[i+1]=nums[i];vector<vector<long long>>d(n+2,vector<long long>(n+2));for(int len=1;len<=n;len++)for(int l=1;l+len-1<=n;l++){int r=l+len-1;for(int k=l;k<=r;k++)d[l][r]=max(d[l][r],a[l-1]*a[k]*a[r+1]+d[l][k-1]+d[k+1][r]);}return (int)d[1][n];"
}
JAVA_BODY = {
140: "int[]t=new int[nums.length];int size=0;for(int x:nums){int l=0,r=size;while(l<r){int m=(l+r)/2;if(t[m]<x)l=m+1;else r=m;}t[l]=x;if(l==size)size++;}return size;",
141: "if(m<=0||n<=0)return 0;int[]d=new int[n];Arrays.fill(d,1);for(int i=1;i<m;i++)for(int j=1;j<n;j++)d[j]+=d[j-1];return d[n-1];",
142: "if(text1.length()<text2.length()){String z=text1;text1=text2;text2=z;}int[]d=new int[text2.length()+1];for(int i=0;i<text1.length();i++){int prev=0;for(int j=1;j<=text2.length();j++){int old=d[j];d[j]=text1.charAt(i)==text2.charAt(j-1)?prev+1:Math.max(d[j],d[j-1]);prev=old;}}return d[text2.length()];",
143: "if(word1.length()<word2.length()){String z=word1;word1=word2;word2=z;}int[]d=new int[word2.length()+1];for(int j=0;j<d.length;j++)d[j]=j;for(int i=1;i<=word1.length();i++){int prev=d[0];d[0]=i;for(int j=1;j<=word2.length();j++){int old=d[j];d[j]=word1.charAt(i-1)==word2.charAt(j-1)?prev:1+Math.min(prev,Math.min(d[j],d[j-1]));prev=old;}}return d[word2.length()];",
144: "int n=nums.length;long[]a=new long[n+2];Arrays.fill(a,1);for(int i=0;i<n;i++)a[i+1]=nums[i];long[][]d=new long[n+2][n+2];for(int len=1;len<=n;len++)for(int l=1;l+len-1<=n;l++){int r=l+len-1;for(int k=l;k<=r;k++)d[l][r]=Math.max(d[l][r],a[l-1]*a[k]*a[r+1]+d[l][k-1]+d[k+1][r]);}return (int)d[1][n];"
}
C_BODY = {
140: "int *t=malloc((size_t)nums.size*sizeof(int));int z=0;for(int i=0;i<nums.size;i++){int l=0,r=z;while(l<r){int m=(l+r)/2;if(t[m]<nums.data[i])l=m+1;else r=m;}t[l]=nums.data[i];if(l==z)z++;}free(t);return z;",
141: "if(m<=0||n<=0)return 0;int*d=malloc((size_t)n*sizeof(int));for(int j=0;j<n;j++)d[j]=1;for(int i=1;i<m;i++)for(int j=1;j<n;j++)d[j]+=d[j-1];int ans=d[n-1];free(d);return ans;",
142: "int n=strlen(text1),m=strlen(text2);if(n<m){char*z=text1;text1=text2;text2=z;int q=n;n=m;m=q;}int*d=calloc((size_t)m+1,sizeof(int));for(int i=0;i<n;i++){int prev=0;for(int j=1;j<=m;j++){int old=d[j];d[j]=text1[i]==text2[j-1]?prev+1:(d[j]>d[j-1]?d[j]:d[j-1]);prev=old;}}int ans=d[m];free(d);return ans;",
143: "int n=strlen(word1),m=strlen(word2);if(n<m){char*z=word1;word1=word2;word2=z;int q=n;n=m;m=q;}int*d=malloc(((size_t)m+1)*sizeof(int));for(int j=0;j<=m;j++)d[j]=j;for(int i=1;i<=n;i++){int prev=d[0];d[0]=i;for(int j=1;j<=m;j++){int old=d[j];if(word1[i-1]==word2[j-1])d[j]=prev;else{int x=prev<d[j]?prev:d[j];if(d[j-1]<x)x=d[j-1];d[j]=x+1;}prev=old;}}int ans=d[m];free(d);return ans;",
144: "int n=nums.size;long long*a=malloc(((size_t)n+2)*sizeof(long long));long long*d=calloc(((size_t)n+2)*((size_t)n+2),sizeof(long long));for(int i=0;i<n+2;i++)a[i]=1;for(int i=0;i<n;i++)a[i+1]=nums.data[i];for(int len=1;len<=n;len++)for(int l=1;l+len-1<=n;l++){int r=l+len-1;for(int k=l;k<=r;k++){long long v=a[l-1]*a[k]*a[r+1]+d[l*(n+2)+(k-1)]+d[(k+1)*(n+2)+r];if(v>d[l*(n+2)+r])d[l*(n+2)+r]=v;}}int ans=(int)d[1*(n+2)+n];free(a);free(d);return ans;"
}
WRONG = {
"python": {140:"        return 0",141:"        return 0",142:"        return 0",143:"        return 0",144:"        return 0"},
"cpp": {140:"return 0;",141:"return 0;",142:"return 0;",143:"return 0;",144:"return 0;"},
"java": {140:"return 0;",141:"return 0;",142:"return 0;",143:"return 0;",144:"return 0;"},
"c": {140:"return 0;",141:"return 0;",142:"return 0;",143:"return 0;",144:"return 0;"}
}

def _candidate_source(language, problem, wrong=False):
    source = starter(language, problem)
    if language == "python":
        body = WRONG["python"][problem] if wrong else PY[problem]
        source = re.sub(r"        # TODO: implement this method\n        return [^\n]+", body, source, count=1)
    elif language == "c":
        body = WRONG["c"][problem] if wrong else C_BODY[problem]
        ret = _split_signature(CPP[problem][0])[0]
        source = re.sub(re.escape(_c_default(ret)), lambda _: body, source, count=1)
    else:
        body = WRONG[language][problem] if wrong else (CPP_BODY if language == "cpp" else JAVA_BODY)[problem]
        source = re.sub(r"// TODO: implement this method(?:\n\s*return [^;]+;)?", body, source, count=1)
    return wrap_source(language, source, problem)

class _Capture:
    def send_json(self, status, payload):
        self.status, self.payload = status, payload

def _execute(language, problem, source):
    cap = _Capture()
    Handler.run_solution(cap, language, problem, source,
        [(x["input"], x["output"]) for x in BANK[problem]],
        visible_count=0, submit_mode=True)
    if cap.status != 200:
        raise AssertionError((language, problem, cap.status, cap.payload))
    return cap.payload

class ReferenceCandidateBatch15Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing = [x for x in ("gcc", "g++", "javac", "java") if not shutil.which(x)]
        if missing:
            raise unittest.SkipTest("Missing required toolchains: " + ", ".join(missing))

    def test_correct_candidates_accepted_for_140_through_144(self):
        for problem in range(140, 145):
            self.assertTrue(BANK[problem], f"missing fixtures for {problem}")
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem))
                    self.assertEqual(result["verdict"], "Accepted", result)
                    self.assertEqual(result["passed"], result["total"])
                    self.assertEqual(result["total"], len(BANK[problem]))

    def test_wrong_candidates_rejected_for_140_through_144(self):
        for problem in range(140, 145):
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, True))
                    self.assertEqual(result["verdict"], "Wrong Answer", result)
                    self.assertLess(result["passed"], result["total"])

if __name__ == "__main__":
    unittest.main()
# Phase 4 rerun trigger: execute all 140-144 candidates against the fixture bank.
