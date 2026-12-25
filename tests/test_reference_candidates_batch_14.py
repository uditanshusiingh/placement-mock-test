"""Four-language reference candidates for Advanced Coding 130-139."""
import json, re, shutil, unittest
from pathlib import Path
from advanced_function_runner import starter, wrap_source, _c_default, _split_signature, CPP
from runner import Handler

ROOT=Path(__file__).resolve().parents[1]
BANK=json.loads((ROOT/"advanced_hidden_cases.json").read_text(encoding="utf-8"))
LANGUAGES=("c","cpp","java","python")

PY={
130:"        if n<=2: return n\n        a,b=1,2\n        for _ in range(3,n+1): a,b=b,a+b\n        return b",
131:"""        n=len(cost)\n        if n<=1: return 0\n        if n==2: return min(cost)\n        a,b=cost[0],cost[1]\n        for i in range(2,n): a,b=b,cost[i]+min(a,b)\n        return min(a,b)""",
132:"        a=b=0\n        for x in nums: a,b=b,max(b,a+x)\n        return b",
133:"        n=len(nums)\n        if n==0: return 0\n        if n==1: return nums[0]\n        def linear(a):\n            x=y=0\n            for v in a: x,y=y,max(y,x+v)\n            return y\n        return max(linear(nums[:-1]),linear(nums[1:]))",
134:"        if not s: return ''\n        t='^#'+'#'.join(s)+'#$'; p=[0]*len(t); center=right=0\n        for i in range(1,len(t)-1):\n            mirror=2*center-i\n            if i<right: p[i]=min(right-i,p[mirror])\n            while t[i+1+p[i]]==t[i-1-p[i]]: p[i]+=1\n            if i+p[i]>right: center=i; right=i+p[i]\n        best=max(range(1,len(t)-1),key=lambda i:p[i]); start=(best-p[best])//2\n        return s[start:start+p[best]]",
134:"        if not s: return ''\n        t='^#'+'#'.join(s)+'#$'; p=[0]*len(t); center=right=0; best_center=best_len=0\n        for i in range(1,len(t)-1):\n            mirror=2*center-i\n            if i<right: p[i]=min(right-i,p[mirror])\n            while t[i+1+p[i]]==t[i-1-p[i]]: p[i]+=1\n            if i+p[i]>right: center=i; right=i+p[i]\n            if p[i]>best_len: best_center=i; best_len=p[i]\n        start=(best_center-best_len)//2\n        return s[start:start+best_len]",
135:"        ans=0\n        for i in range(len(s)):\n            for l,r in ((i,i),(i,i+1)):\n                while l>=0 and r<len(s) and s[l]==s[r]: ans+=1; l-=1; r+=1\n        return ans",
136:"        if not s or s[0]=='0': return 0\n        a,b=1,1\n        for i in range(1,len(s)):\n            cur=0\n            if s[i]!='0': cur+=b\n            v=int(s[i-1:i+1])\n            if 10<=v<=26: cur+=a\n            a,b=b,cur\n        return b",
137:"        inf=amount+1\n        dp=[0]+[inf]*amount\n        for x in range(1,amount+1):\n            for c in coins:\n                if c<=x: dp[x]=min(dp[x],dp[x-c]+1)\n        return -1 if dp[amount]==inf else dp[amount]",
138:"        if not nums: return 0\n        hi=lo=ans=nums[0]\n        for x in nums[1:]:\n            if x<0: hi,lo=lo,hi\n            hi=max(x,hi*x); lo=min(x,lo*x); ans=max(ans,hi)\n        return ans",
139:"        words=set(wordDict); max_len=max((len(w) for w in words),default=0)\n        dp=[False]*(len(s)+1); dp[0]=True\n        for i in range(1,len(s)+1):\n            for j in range(max(0,i-max_len),i):\n                if dp[j] and s[j:i] in words: dp[i]=True; break\n        return dp[-1]"
139:"        words=set(wordDict); max_len=max((len(w) for w in words),default=0); dp=[False]*(len(s)+1); dp[0]=True\n        for i in range(1,len(s)+1):\n            for j in range(max(0,i-max_len),i):\n                if dp[j] and s[j:i] in words: dp[i]=True; break\n        return dp[-1]"
}
CPP_BODY={
130:"if(n<=2)return n;int a=1,b=2;for(int i=3;i<=n;i++){int c=a+b;a=b;b=c;}return b;",
131:"int n=cost.size();if(n<=1)return 0;if(n==2)return min(cost[0],cost[1]);int a=cost[0],b=cost[1];for(int i=2;i<n;i++){int c=cost[i]+min(a,b);a=b;b=c;}return min(a,b);",
132:"long long a=0,b=0;for(int x:nums){long long c=max(b,a+x);a=b;b=c;}return (int)b;",
133:"int n=nums.size();if(!n)return 0;if(n==1)return nums[0];auto f=[&](int l,int r){long long a=0,b=0;for(int i=l;i<r;i++){long long c=max(b,a+nums[i]);a=b;b=c;}return b;};return (int)max(f(0,n-1),f(1,n));",
134:"if(s.empty())return \"\";int best=0,len=1;auto ex=[&](int l,int r){while(l>=0&&r<(int)s.size()&&s[l]==s[r]){if(r-l+1>len){best=l;len=r-l+1;}--l;++r;}};for(int i=0;i<(int)s.size();i++){ex(i,i);ex(i,i+1);}return s.substr(best,len);",
135:"int ans=0;for(int i=0;i<(int)s.size();i++)for(int k=0;k<2;k++){int l=i,r=i+k;while(l>=0&&r<(int)s.size()&&s[l]==s[r]){ans++;--l;++r;}}return ans;",
136:"if(s.empty()||s[0]=='0')return 0;int a=1,b=1;for(int i=1;i<(int)s.size();i++){int c=0;if(s[i]!='0')c+=b;int v=(s[i-1]-'0')*10+s[i]-'0';if(v>=10&&v<=26)c+=a;a=b;b=c;}return b;",
137:"vector<int>dp(amount+1,amount+1);dp[0]=0;for(int x=1;x<=amount;x++)for(int c:coins)if(c<=x)dp[x]=min(dp[x],dp[x-c]+1);return dp[amount]>amount?-1:dp[amount];",
138:"if(nums.empty())return 0;int hi=nums[0],lo=nums[0],ans=nums[0];for(size_t i=1;i<nums.size();i++){int x=nums[i];if(x<0)swap(hi,lo);hi=max(x,hi*x);lo=min(x,lo*x);ans=max(ans,hi);}return ans;",
139:"vector<bool>dp(s.size()+1,false);dp[0]=true;for(int i=1;i<=s.size();i++)for(int j=0;j<i;j++)if(dp[j]&&find(wordDict.begin(),wordDict.end(),s.substr(j,i-j))!=wordDict.end()){dp[i]=true;break;}return dp.back();"
}
JAVA_BODY={
130:"if(n<=2)return n;int a=1,b=2;for(int i=3;i<=n;i++){int c=a+b;a=b;b=c;}return b;",
131:"int n=cost.length;if(n<=1)return 0;if(n==2)return Math.min(cost[0],cost[1]);int a=cost[0],b=cost[1];for(int i=2;i<n;i++){int c=cost[i]+Math.min(a,b);a=b;b=c;}return Math.min(a,b);",
132:"long a=0,b=0;for(int x:nums){long c=Math.max(b,a+x);a=b;b=c;}return (int)b;",
133:"int n=nums.length;if(n==0)return 0;if(n==1)return nums[0];long a=0,b=0;for(int i=0;i<n-1;i++){long c=Math.max(b,a+nums[i]);a=b;b=c;}long x=b;a=0;b=0;for(int i=1;i<n;i++){long c=Math.max(b,a+nums[i]);a=b;b=c;}return (int)Math.max(x,b);",
134:"if(s.isEmpty())return \"\";int best=0,len=1;for(int i=0;i<s.length();i++)for(int k=0;k<2;k++){int l=i,r=i+k;while(l>=0&&r<s.length()&&s.charAt(l)==s.charAt(r)){if(r-l+1>len){best=l;len=r-l+1;}l--;r++;}}return s.substring(best,best+len);",
135:"int ans=0;for(int i=0;i<s.length();i++)for(int k=0;k<2;k++){int l=i,r=i+k;while(l>=0&&r<s.length()&&s.charAt(l)==s.charAt(r)){ans++;l--;r++;}}return ans;",
136:"if(s.isEmpty()||s.charAt(0)=='0')return 0;int a=1,b=1;for(int i=1;i<s.length();i++){int c=0;if(s.charAt(i)!='0')c+=b;int v=(s.charAt(i-1)-'0')*10+s.charAt(i)-'0';if(v>=10&&v<=26)c+=a;a=b;b=c;}return b;",
137:"int[]dp=new int[amount+1];Arrays.fill(dp,amount+1);dp[0]=0;for(int x=1;x<=amount;x++)for(int c:coins)if(c<=x)dp[x]=Math.min(dp[x],dp[x-c]+1);return dp[amount]>amount?-1:dp[amount];",
138:"if(nums.length==0)return 0;int hi=nums[0],lo=nums[0],ans=nums[0];for(int i=1;i<nums.length;i++){int x=nums[i];if(x<0){int t=hi;hi=lo;lo=t;}hi=Math.max(x,hi*x);lo=Math.min(x,lo*x);ans=Math.max(ans,hi);}return ans;",
139:"Set<String>w=new HashSet<>(wordDict);int max=0;for(String x:w)max=Math.max(max,x.length());boolean[]dp=new boolean[s.length()+1];dp[0]=true;for(int i=1;i<=s.length();i++)for(int j=Math.max(0,i-max);j<i;j++)if(dp[j]&&w.contains(s.substring(j,i))){dp[i]=true;break;}return dp[s.length()];"
139:"Set<String>w=new HashSet<>(wordDict);int max=0;for(String z:w)max=Math.max(max,z.length());boolean[]dp=new boolean[s.length()+1];dp[0]=true;for(int i=1;i<=s.length();i++)for(int j=Math.max(0,i-max);j<i;j++)if(dp[j]&&w.contains(s.substring(j,i))){dp[i]=true;break;}return dp[s.length()];",
}
C_BODY={
130:"if(n<=2)return n;int a=1,b=2;for(int i=3;i<=n;i++){int c=a+b;a=b;b=c;}return b;",
131:"int n=cost.size;if(n<=1)return 0;if(n==2)return cost.data[0]<cost.data[1]?cost.data[0]:cost.data[1];int a=cost.data[0],b=cost.data[1];for(int i=2;i<n;i++){int c=cost.data[i]+(a<b?a:b);a=b;b=c;}return a<b?a:b;",
132:"long long a=0,b=0;for(int i=0;i<nums.size;i++){long long c=b>a+nums.data[i]?b:a+nums.data[i];a=b;b=c;}return (int)b;",
133:"int n=nums.size;if(!n)return 0;if(n==1)return nums.data[0];long long a=0,b=0;for(int i=0;i<n-1;i++){long long c=b>a+nums.data[i]?b:a+nums.data[i];a=b;b=c;}long long x=b;a=b=0;for(int i=1;i<n;i++){long long c=b>a+nums.data[i]?b:a+nums.data[i];a=b;b=c;}return (int)(x>b?x:b);",
134:"if(!s||!s[0]){char*z=malloc(1);z[0]=0;return z;}int best=0,len=1,n=strlen(s);for(int i=0;i<n;i++)for(int k=0;k<2;k++){int l=i,r=i+k;while(l>=0&&r<n&&s[l]==s[r]){if(r-l+1>len){best=l;len=r-l+1;}l--;r++;}}char*out=malloc((size_t)len+1);memcpy(out,s+best,(size_t)len);out[len]=0;return out;",
135:"int n=strlen(s),ans=0;for(int i=0;i<n;i++)for(int k=0;k<2;k++){int l=i,r=i+k;while(l>=0&&r<n&&s[l]==s[r]){ans++;l--;r++;}}return ans;",
136:"if(!s||!s[0]||s[0]=='0')return 0;int a=1,b=1;for(int i=1;s[i];i++){int c=0;if(s[i]!='0')c+=b;int v=(s[i-1]-'0')*10+s[i]-'0';if(v>=10&&v<=26)c+=a;a=b;b=c;}return b;",
137:"int *dp=malloc((size_t)(amount+1)*sizeof(int));for(int i=0;i<=amount;i++)dp[i]=amount+1;dp[0]=0;for(int x=1;x<=amount;x++)for(int j=0;j<coins.size;j++){int c=coins.data[j];if(c<=x&&dp[x-c]+1<dp[x])dp[x]=dp[x-c]+1;}int ans=dp[amount]>amount?-1:dp[amount];free(dp);return ans;",
138:"if(!nums.size)return 0;int hi=nums.data[0],lo=nums.data[0],ans=nums.data[0];for(int i=1;i<nums.size;i++){int x=nums.data[i];if(x<0){int t=hi;hi=lo;lo=t;}int p=hi*x,q=lo*x;hi=p>x?p:x;lo=q<x?q:x;if(hi>ans)ans=hi;}return ans;",
139:"int n=strlen(s);char **dp=calloc((size_t)n+1,sizeof(char*));dp[0]=(char*)1;for(int i=1;i<=n;i++)for(int j=0;j<i;j++)if(dp[j]){int k;for(k=0;k<wordDict.size;k++)if((int)strlen(wordDict.data[k])==i-j&&!strncmp(s+j,wordDict.data[k],(size_t)(i-j)))break;if(k<wordDict.size){dp[i]=(char*)1;break;}}int ans=dp[n]!=NULL;free(dp);return ans;"
}
WRONG={
"python":{130:"        return 0",131:"        return 0",132:"        return 0",133:"        return 0",134:"        return ''",135:"        return 0",136:"        return 0",137:"        return -1",138:"        return 0",139:"        return False"},
"cpp":{130:"return 0;",131:"return 0;",132:"return 0;",133:"return 0;",134:"return \"\";",135:"return 0;",136:"return 0;",137:"return -1;",138:"return 0;",139:"return false;"},
"java":{130:"return 0;",131:"return 0;",132:"return 0;",133:"return 0;",134:"return \"\";",135:"return 0;",136:"return 0;",137:"return -1;",138:"return 0;",139:"return false;"},
"c":{130:"return 0;",131:"return 0;",132:"return 0;",133:"return 0;",134:"return (char*)calloc(1,1);",135:"return 0;",136:"return 0;",137:"return -1;",138:"return 0;",139:"return 0;"}
}
def _candidate_source(language,problem,wrong=False):
    source=starter(language,problem)
    if language=="python":
        body=WRONG["python"][problem] if wrong else PY[problem]
        source=re.sub(r"        # TODO: implement this method\n        [^\n]+",body,source,count=1)
    elif language=="c":
        body=WRONG["c"][problem] if wrong else C_BODY[problem]
        ret=_split_signature(CPP[problem][0])[0]
        source=re.sub(re.escape(_c_default(ret)),lambda _:body,source,count=1)
    else:
        body=WRONG[language][problem] if wrong else (CPP_BODY if language=="cpp" else JAVA_BODY)[problem]
        source=re.sub(r"// TODO: implement this method\n\s*[^}\n]+",body,source,count=1)
    return wrap_source(language,source,problem)

class _Capture:
    def send_json(self,status,payload): self.status,self.payload=status,payload

def _execute(language,problem,source):
    cap=_Capture()
    Handler.run_solution(cap,language,problem,source,
        [(x["input"],x["output"]) for x in BANK[problem]],visible_count=0,submit_mode=True)
    if cap.status!=200: raise AssertionError((language,problem,cap.status,cap.payload))
    return cap.payload

class ReferenceCandidateBatch14Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing=[x for x in ("gcc","g++","javac","java") if not shutil.which(x)]
        if missing: raise unittest.SkipTest("Missing required toolchains: "+", ".join(missing))
    def test_correct_candidates_accepted_for_130_through_139(self):
        for p in range(130,140):
            self.assertTrue(BANK[p],f"missing fixtures for {p}")
            for lang in LANGUAGES:
                with self.subTest(problem=p,language=lang):
                    result=_execute(lang,p,_candidate_source(lang,p))
                    self.assertEqual(result["verdict"],"Accepted",result)
                    self.assertEqual(result["passed"],result["total"])
                    self.assertEqual(result["total"],len(BANK[p]))
    def test_wrong_candidates_rejected_for_130_through_139(self):
        for p in range(130,140):
            for lang in LANGUAGES:
                with self.subTest(problem=p,language=lang):
                    result=_execute(lang,p,_candidate_source(lang,p,True))
                    self.assertEqual(result["verdict"],"Wrong Answer",result)
                    self.assertLess(result["passed"],result["total"])
if __name__=="__main__": unittest.main()
