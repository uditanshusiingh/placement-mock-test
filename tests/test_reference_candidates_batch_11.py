"""Independent four-language reference candidates for Advanced Coding 100-109."""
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

CORRECT = {
"python": {
100: "        import heapq\n        return heapq.nlargest(k, nums)[-1]",
101: "        from collections import Counter\n        c=Counter(tasks); m=max(c.values()); tied=sum(v==m for v in c.values())\n        return max(len(tasks),(m-1)*(n+1)+tied)",
102: "        from collections import defaultdict\n        posts=defaultdict(list); follows=defaultdict(set); tick=0; out=[]\n        for op,u,v in operations:\n            if op==1:\n                posts[u].append((tick,v)); tick+=1\n            elif op==2:\n                users=follows[u]|{u}; feed=[]\n                for who in users: feed.extend(posts[who])\n                feed.sort(reverse=True); out.append([tweet for _,tweet in feed[:10]])\n            elif op==3: follows[u].add(v)\n            elif op==4: follows[u].discard(v)\n        return out",
103: "        import heapq\n        lo=[]; hi=[]; out=[]\n        for op,val in operations:\n            if op==1:\n                heapq.heappush(lo,-val)\n                heapq.heappush(hi,-heapq.heappop(lo))\n                if len(hi)>len(lo): heapq.heappush(lo,-heapq.heappop(hi))\n            elif op==2:\n                if len(lo)>len(hi): x=-lo[0]; out.append(str(x))\n                else:\n                    x=-lo[0]+hi[0]\n                    out.append(str(x//2)+(\".5\" if x%2 else \"\"))\n        return out",
104: "        out=[]\n        def dfs(i,path):\n            out.append(path[:])\n            for j in range(i,len(nums)):\n                path.append(nums[j]); dfs(j+1,path); path.pop()\n        dfs(0,[])\n        return sorted(out)",
105: "        nums=sorted(set(candidates)); out=[]\n        def dfs(i,rem,path):\n            if rem==0: out.append(path[:]); return\n            for j in range(i,len(nums)):\n                x=nums[j]\n                if x>rem: break\n                path.append(x); dfs(j,rem-x,path); path.pop()\n        dfs(0,target,[])\n        return sorted(out)",
106: "        return sorted([list(p) for p in __import__('itertools').permutations(nums)])",
107: "        nums=sorted(nums); out=[]\n        def dfs(i,path):\n            out.append(path[:])\n            for j in range(i,len(nums)):\n                if j>i and nums[j]==nums[j-1]: continue\n                path.append(nums[j]); dfs(j+1,path); path.pop()\n        dfs(0,[])\n        return sorted(out)",
108: "        nums=sorted(candidates); out=[]\n        def dfs(i,rem,path):\n            if rem==0: out.append(path[:]); return\n            for j in range(i,len(nums)):\n                if j>i and nums[j]==nums[j-1]: continue\n                x=nums[j]\n                if x>rem: break\n                path.append(x); dfs(j+1,rem-x,path); path.pop()\n        dfs(0,target,[])\n        return out",
109: "        m=len(board); n=len(board[0]) if m else 0\n        if len(word)>m*n: return False\n        def dfs(r,c,i):\n            if i==len(word): return True\n            if r<0 or r>=m or c<0 or c>=n or board[r][c]!=word[i]: return False\n            ch=board[r][c]; board[r][c]='#'\n            ok=dfs(r+1,c,i+1) or dfs(r-1,c,i+1) or dfs(r,c+1,i+1) or dfs(r,c-1,i+1)\n            board[r][c]=ch\n            return ok\n        return any(dfs(r,c,0) for r in range(m) for c in range(n))"
},
"cpp": {
100: "if(k<1||k>(int)nums.size())return -1; nth_element(nums.begin(),nums.begin()+k-1,nums.end(),greater<int>()); return nums[k-1];",
101: "unordered_map<string,int> f; int mx=0,t=0; for(auto &x:tasks)mx=max(mx,++f[x]); for(auto &x:f)if(x.second==mx)t++; return max((int)tasks.size(),(mx-1)*(n+1)+t);",
102: "unordered_map<int,vector<pair<int,int>>> posts; unordered_map<int,unordered_set<int>> follows; vector<vector<int>> out; int tick=0; for(auto &op:operations){int a=op[0],u=op[1],v=op[2]; if(a==1)posts[u].push_back({tick++,v}); else if(a==3)follows[u].insert(v); else if(a==4)follows[u].erase(v); else if(a==2){vector<pair<int,int>> all=posts[u]; for(int f:follows[u]){auto &p=posts[f];all.insert(all.end(),p.begin(),p.end());} sort(all.rbegin(),all.rend()); vector<int> row; for(int i=0;i<(int)all.size()&&i<10;i++)row.push_back(all[i].second); out.push_back(row);}} return out;",
103: "priority_queue<int> lo; priority_queue<int,vector<int>,greater<int>> hi; vector<string> out; for(auto &op:operations){if(op[0]==1){lo.push(op[1]);hi.push(lo.top());lo.pop();if(hi.size()>lo.size()){lo.push(hi.top());hi.pop();}}else if(op[0]==2){if(lo.size()>hi.size())out.push_back(to_string(lo.top()));else{int sum=lo.top()+hi.top();out.push_back(to_string(sum/2)+(sum%2?\".5\":\"\"));}}}return out;",
104: "vector<vector<int>> out; vector<int> path; function<void(int)> dfs=[&](int i){out.push_back(path);for(int j=i;j<(int)nums.size();j++){path.push_back(nums[j]);dfs(j+1);path.pop_back();}};dfs(0);sort(out.begin(),out.end());return out;",
105: "sort(candidates.begin(),candidates.end());candidates.erase(unique(candidates.begin(),candidates.end()),candidates.end());vector<vector<int>>out;vector<int>path;function<void(int,int)>dfs=[&](int i,int rem){if(rem==0){out.push_back(path);return;}for(int j=i;j<(int)candidates.size()&&candidates[j]<=rem;j++){path.push_back(candidates[j]);dfs(j,rem-candidates[j]);path.pop_back();}};dfs(0,target);sort(out.begin(),out.end());return out;",
106: "sort(nums.begin(),nums.end());vector<vector<int>>out;do{out.push_back(nums);}while(next_permutation(nums.begin(),nums.end()));return out;",
107: "sort(nums.begin(),nums.end());vector<vector<int>>out;vector<int>path;function<void(int)>dfs=[&](int i){out.push_back(path);for(int j=i;j<(int)nums.size();j++){if(j>i&&nums[j]==nums[j-1])continue;path.push_back(nums[j]);dfs(j+1);path.pop_back();}};dfs(0);sort(out.begin(),out.end());return out;",
108: "sort(candidates.begin(),candidates.end());vector<vector<int>>out;vector<int>path;function<void(int,int)>dfs=[&](int i,int rem){if(rem==0){out.push_back(path);return;}for(int j=i;j<(int)candidates.size()&&candidates[j]<=rem;j++){if(j>i&&candidates[j]==candidates[j-1])continue;path.push_back(candidates[j]);dfs(j+1,rem-candidates[j]);path.pop_back();}};dfs(0,target);return out;",
109: "int m=board.size(),n=m?board[0].size():0;if(word.size()>m*n)return false;function<bool(int,int,int)>dfs=[&](int r,int c,int i){if(i==(int)word.size())return true;if(r<0||r>=m||c<0||c>=n||board[r][c]!=word[i])return false;char ch=board[r][c];board[r][c]='#';bool ok=dfs(r+1,c,i+1)||dfs(r-1,c,i+1)||dfs(r,c+1,i+1)||dfs(r,c-1,i+1);board[r][c]=ch;return ok;};for(int r=0;r<m;r++)for(int c=0;c<n;c++)if(dfs(r,c,0))return true;return false;"
},
"java": {
100: "if(k<1||k>nums.length)return -1;Arrays.sort(nums);return nums[nums.length-k];",
101: "Map<String,Integer>f=new HashMap<>();int mx=0,t=0;for(String x:tasks)mx=Math.max(mx,f.merge(x,1,Integer::sum));for(int v:f.values())if(v==mx)t++;return Math.max(tasks.size(),(mx-1)*(n+1)+t);",
102: "Map<Integer,List<int[]>>posts=new HashMap<>();Map<Integer,Set<Integer>>follows=new HashMap<>();List<List<Integer>>out=new ArrayList<>();int tick=0;for(List<Integer>op:operations){int a=op.get(0),u=op.get(1),v=op.get(2);if(a==1)posts.computeIfAbsent(u,z->new ArrayList<>()).add(new int[]{tick++,v});else if(a==3)follows.computeIfAbsent(u,z->new HashSet<>()).add(v);else if(a==4){if(follows.containsKey(u))follows.get(u).remove(v);}else if(a==2){List<int[]>all=new ArrayList<>(posts.getOrDefault(u,Collections.emptyList()));for(int f:follows.getOrDefault(u,Collections.emptySet()))all.addAll(posts.getOrDefault(f,Collections.emptyList()));all.sort((x,y)->Integer.compare(y[0],x[0]));List<Integer>row=new ArrayList<>();for(int i=0;i<Math.min(10,all.size());i++)row.add(all.get(i)[1]);out.add(row);}}return out;",
103: "PriorityQueue<Integer>lo=new PriorityQueue<>(Collections.reverseOrder()),hi=new PriorityQueue<>();List<String>out=new ArrayList<>();for(List<Integer>op:operations){if(op.get(0)==1){lo.add(op.get(1));hi.add(lo.poll());if(hi.size()>lo.size())lo.add(hi.poll());}else if(op.get(0)==2){if(lo.size()>hi.size())out.add(String.valueOf(lo.peek()));else{int sum=lo.peek()+hi.peek();out.add(String.valueOf(sum/2)+(sum%2==0?\"\":\".5\"));}}}return out;",
104: "List<List<Integer>>out=new ArrayList<>();List<Integer>path=new ArrayList<>();subsetsDfs(nums,0,path,out);return out;",
105: "Arrays.sort(candidates);List<List<Integer>>out=new ArrayList<>();combinationDfs(candidates,0,target,new ArrayList<>(),out);out.sort((a,b)->{for(int i=0;i<Math.min(a.size(),b.size());i++){int c=Integer.compare(a.get(i),b.get(i));if(c!=0)return c;}return Integer.compare(a.size(),b.size());});return out;",
106: "Arrays.sort(nums);List<List<Integer>>out=new ArrayList<>();do{List<Integer>row=new ArrayList<>();for(int x:nums)row.add(x);out.add(row);}while(nextPermutation(nums));return out;",
107: "Arrays.sort(nums);List<List<Integer>>out=new ArrayList<>();subsetsDupDfs(nums,0,new ArrayList<>(),out);return out;",
108: "Arrays.sort(candidates);List<List<Integer>>out=new ArrayList<>();combination2Dfs(candidates,0,target,new ArrayList<>(),out);return out;",
109: "int m=board.size(),n=m==0?0:board.get(0).size();if(word.length()>m*n)return false;char[][]a=new char[m][n];for(int i=0;i<m;i++)for(int j=0;j<n;j++)a[i][j]=board.get(i).get(j);for(int i=0;i<m;i++)for(int j=0;j<n;j++)if(wordDfs(a,word,i,j,0))return true;return false;"
},
"c": {
100: "if(k<1||k>nums.size)return -1;for(int i=0;i<k;i++)for(int j=i+1;j<nums.size;j++)if(nums.data[j]>nums.data[i]){int z=nums.data[i];nums.data[i]=nums.data[j];nums.data[j]=z;}return nums.data[k-1];",
101: "int f[256]={0},mx=0,t=0;for(int i=0;i<tasks.size;i++){unsigned char x=tasks.data[i][0];if(++f[x]>mx)mx=f[x];}for(int i=0;i<256;i++)if(f[i]==mx)t++;int z=(mx-1)*(n+1)+t;return z>tasks.size?z:tasks.size;",
102: "IntMatrix out={calloc((size_t)operations.size,sizeof(IntArray)),0};int pu[2048],pt[2048],pc=0,fu[256][256]={0};for(int u=0;u<256;u++)fu[u][u]=1;for(int z=0;z<operations.size;z++){int op=operations.data[z].data[0],u=operations.data[z].data[1],v=operations.data[z].data[2];if(u<0||u>=256||v<0||v>=256)continue;if(op==1){pu[pc]=u;pt[pc++]=v;}else if(op==3)fu[u][v]=1;else if(op==4)fu[u][v]=0;else if(op==2){int ids[2048],cnt=0;for(int i=0;i<pc;i++)if(fu[u][pu[i]])ids[cnt++]=i;for(int i=1;i<cnt;i++){int x=ids[i],j=i;while(j>0&&ids[j-1]<x){ids[j]=ids[j-1];j--;}ids[j]=x;}IntArray row={calloc(10,sizeof(int)),0};for(int i=0;i<cnt&&i<10;i++)row.data[row.size++]=pt[ids[i]];out.data[out.size++]=row;}}return out;",
103: "IntArray vals={calloc((size_t)operations.size,sizeof(int)),0};StringArray out={calloc((size_t)operations.size,sizeof(char*)),0};for(int z=0;z<operations.size;z++){int op=operations.data[z].data[0],v=operations.data[z].data[1];if(op==1){int j=vals.size++;while(j>0&&vals.data[j-1]>v){vals.data[j]=vals.data[j-1];j--;}vals.data[j]=v;}else if(op==2&&vals.size){char buf[64];if(vals.size%2)snprintf(buf,sizeof(buf),\"%d\",vals.data[vals.size/2]);else{int sum=vals.data[vals.size/2-1]+vals.data[vals.size/2];snprintf(buf,sizeof(buf),\"%d%s\",sum/2,(sum%2)?\".5\":\"\");}out.data[out.size++]=dupstr(buf);}}return out;",
104: "IntMatrix out={calloc((size_t)(1<<nums.size),sizeof(IntArray)),0};int path[32],len=0;void dfs(int i){IntArray row={calloc((size_t)len,sizeof(int)),len};memcpy(row.data,path,(size_t)len*sizeof(int));out.data[out.size++]=row;for(int j=i;j<nums.size;j++){path[len++]=nums.data[j];dfs(j+1);len--;}}dfs(0);return out;",
105: "IntMatrix out={calloc(256,sizeof(IntArray)),0};int *a=calloc((size_t)candidates.size,sizeof(int));memcpy(a,candidates.data,(size_t)candidates.size*sizeof(int));for(int i=0;i<candidates.size;i++)for(int j=i+1;j<candidates.size;j++)if(a[j]<a[i]){int z=a[i];a[i]=a[j];a[j]=z;}int path[256],len=0;void dfs(int start,int rem){if(rem==0){IntArray row={calloc((size_t)len,sizeof(int)),len};memcpy(row.data,path,(size_t)len*sizeof(int));out.data[out.size++]=row;return;}for(int j=start;j<candidates.size&&a[j]<=rem;j++){if(j>start&&a[j]==a[j-1])continue;path[len++]=a[j];dfs(j,rem-a[j]);len--;}}dfs(0,target);for(int i=1;i<out.size;i++){IntArray x=out.data[i];int j=i;while(j>0){IntArray y=out.data[j-1];int cmp=0,n=y.size<x.size?y.size:x.size;for(int k=0;k<n&&!cmp;k++)cmp=(y.data[k]>x.data[k])-(y.data[k]<x.data[k]);if(!cmp)cmp=(y.size>x.size)-(y.size<x.size);if(cmp<=0)break;out.data[j]=out.data[j-1];j--;}out.data[j]=x;}return out;",
106: "IntMatrix out={calloc(720,sizeof(IntArray)),0};int*a=calloc((size_t)nums.size,sizeof(int));memcpy(a,nums.data,(size_t)nums.size*sizeof(int));for(int i=0;i<nums.size;i++)for(int j=i+1;j<nums.size;j++)if(a[j]<a[i]){int z=a[i];a[i]=a[j];a[j]=z;}int more=1;while(more){IntArray row={calloc((size_t)nums.size,sizeof(int)),nums.size};memcpy(row.data,a,(size_t)nums.size*sizeof(int));out.data[out.size++]=row;int i=nums.size-2;while(i>=0&&a[i]>=a[i+1])i--;if(i<0)more=0;else{int j=nums.size-1;while(a[j]<=a[i])j--;int z=a[i];a[i]=a[j];a[j]=z;for(int l=i+1,r=nums.size-1;l<r;l++,r--){z=a[l];a[l]=a[r];a[r]=z;}}}return out;",
107: "IntMatrix out={calloc((size_t)(1<<nums.size),sizeof(IntArray)),0};int a[32],path[32],len=0;memcpy(a,nums.data,(size_t)nums.size*sizeof(int));for(int i=0;i<nums.size;i++)for(int j=i+1;j<nums.size;j++)if(a[j]<a[i]){int z=a[i];a[i]=a[j];a[j]=z;}void dfs(int i){IntArray row={calloc((size_t)len,sizeof(int)),len};memcpy(row.data,path,(size_t)len*sizeof(int));out.data[out.size++]=row;for(int j=i;j<nums.size;j++){if(j>i&&a[j]==a[j-1])continue;path[len++]=a[j];dfs(j+1);len--;}}dfs(0);return out;",
108: "IntMatrix out={calloc(256,sizeof(IntArray)),0};int *a=calloc((size_t)candidates.size,sizeof(int));memcpy(a,candidates.data,(size_t)candidates.size*sizeof(int));for(int i=0;i<candidates.size;i++)for(int j=i+1;j<candidates.size;j++)if(a[j]<a[i]){int z=a[i];a[i]=a[j];a[j]=z;}int path[256],len=0;void dfs(int start,int rem){if(rem==0){IntArray row={calloc((size_t)len,sizeof(int)),len};memcpy(row.data,path,(size_t)len*sizeof(int));out.data[out.size++]=row;return;}for(int j=start;j<candidates.size&&a[j]<=rem;j++){if(j>start&&a[j]==a[j-1])continue;path[len++]=a[j];dfs(j+1,rem-a[j]);len--;}}dfs(0,target);return out;",
109: "int m=board.size,n=m?board.data[0].size:0;int dfs(int r,int col,int i){if(i==(int)strlen(word))return 1;if(r<0||r>=m||col<0||col>=n||board.data[r].data[col]!=word[i])return 0;char ch=board.data[r].data[col];board.data[r].data[col]='#';int ok=dfs(r+1,col,i+1)||dfs(r-1,col,i+1)||dfs(r,col+1,i+1)||dfs(r,col-1,i+1);board.data[r].data[col]=ch;return ok;}for(int r=0;r<m;r++)for(int j=0;j<n;j++)if(dfs(r,j,0))return 1;return 0;"
}
}
JAVA_HELPERS = {
104: "private void subsetsDfs(int[]a,int i,List<Integer>p,List<List<Integer>>o){o.add(new ArrayList<>(p));for(int j=i;j<a.length;j++){p.add(a[j]);subsetsDfs(a,j+1,p,o);p.remove(p.size()-1);}}",
105: "private void combinationDfs(int[]a,int i,int rem,List<Integer>p,List<List<Integer>>o){if(rem==0){o.add(new ArrayList<>(p));return;}for(int j=i;j<a.length&&a[j]<=rem;j++){p.add(a[j]);combinationDfs(a,j,rem-a[j],p,o);p.remove(p.size()-1);}}",
106: "private boolean nextPermutation(int[]a){int i=a.length-2;while(i>=0&&a[i]>=a[i+1])i--;if(i<0)return false;int j=a.length-1;while(a[j]<=a[i])j--;int t=a[i];a[i]=a[j];a[j]=t;for(int l=i+1,r=a.length-1;l<r;l++,r--){t=a[l];a[l]=a[r];a[r]=t;}return true;}",
107: "private void subsetsDupDfs(int[]a,int i,List<Integer>p,List<List<Integer>>o){o.add(new ArrayList<>(p));for(int j=i;j<a.length;j++){if(j>i&&a[j]==a[j-1])continue;p.add(a[j]);subsetsDupDfs(a,j+1,p,o);p.remove(p.size()-1);}}",
108: "private void combination2Dfs(int[]a,int i,int rem,List<Integer>p,List<List<Integer>>o){if(rem==0){o.add(new ArrayList<>(p));return;}for(int j=i;j<a.length&&a[j]<=rem;j++){if(j>i&&a[j]==a[j-1])continue;p.add(a[j]);combination2Dfs(a,j+1,rem-a[j],p,o);p.remove(p.size()-1);}}",
109: "private boolean wordDfs(char[][]a,String w,int r,int c,int i){if(i==w.length())return true;if(r<0||r>=a.length||c<0||c>=a[0].length||a[r][c]!=w.charAt(i))return false;char x=a[r][c];a[r][c]='#';boolean ok=wordDfs(a,w,r+1,c,i+1)||wordDfs(a,w,r-1,c,i+1)||wordDfs(a,w,r,c+1,i+1)||wordDfs(a,w,r,c-1,i+1);a[r][c]=x;return ok;}"
}
WRONG = {
"cpp": {
100: "return -1;",
101: "return -1;",
102: "return {};",
103: "return {};",
104: "return {};",
105: "return {};",
106: "return {};",
107: "return {};",
108: "return {};",
109: "return false;"
},
"python": {
100: "        return -1",
101: "        return -1",
102: "        return []",
103: "        return []",
104: "        return []",
105: "        return []",
106: "        return []",
107: "        return []",
108: "        return []",
109: "        return False"
},
"java": {
100: "return -1;",
101: "return -1;",
102: "return new ArrayList<>();",
103: "return new ArrayList<>();",
104: "return new ArrayList<>();",
105: "return new ArrayList<>();",
106: "return new ArrayList<>();",
107: "return new ArrayList<>();",
108: "return new ArrayList<>();",
109: "return false;"
},
"c": {
100: "return -1;",
101: "return -1;",
102: "return (IntMatrix){NULL,0};",
103: "return (StringArray){NULL,0};",
104: "return (IntMatrix){NULL,0};",
105: "return (IntMatrix){NULL,0};",
106: "return (IntMatrix){NULL,0};",
107: "return (IntMatrix){NULL,0};",
108: "return (IntMatrix){NULL,0};",
109: "return 0;"
}
}

def _candidate_source(language, problem, body):
    source = starter(language, problem)
    if language == "python":
        source = re.sub(r"        # TODO: implement this method\n        [^\n]+", body, source, count=1)
    elif language == "c":
        ret = _split_signature(__import__("advanced_function_runner").CPP[problem][0])[0]
        source = re.sub(re.escape(_c_default(ret)), lambda _: body, source, count=1)
        source = source.replace("#include <ctype.h>", "#include <ctype.h>\n#include <limits.h>\nstatic char *dupstr(const char *s);", 1)
        if problem == 103:
            source = source.replace("#include <ctype.h>", "#include <ctype.h>\n#include <stdio.h>", 1)
        source = source.replace("#include <ctype.h>", "#include <ctype.h>\n#include <limits.h>\n#include <stdio.h>\nstatic char *dupstr(const char *s);", 1)
    else:
        source = __import__("re").sub(r"// TODO: implement this method(?:\n[ \t]*return [^;\n]+;)?", body, source, count=1)
        if language == "java" and problem in JAVA_HELPERS:
            marker = "\n}\n"
            pos = source.rfind(marker)
            source = source[:pos] + "\n    " + JAVA_HELPERS[problem] + source[pos:]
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

class ReferenceCandidateBatch11Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing = [name for name in ("gcc", "g++", "javac", "java") if not shutil.which(name)]
        if missing:
            raise unittest.SkipTest("Missing required language toolchains: " + ", ".join(missing))

    def test_correct_candidates_accepted_for_problems_100_through_109(self):
        for problem in range(100, 110):
            self.assertTrue(BANK[problem], f"missing fixtures for {problem}")
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, CORRECT[language][problem]))
                    self.assertEqual(result["verdict"], "Accepted", result)
                    self.assertEqual(result["passed"], result["total"])
                    self.assertEqual(result["total"], len(BANK[problem]))

    def test_wrong_candidates_rejected_for_problems_100_through_109(self):
        for problem in range(100, 110):
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, WRONG[language][problem]))
                    self.assertEqual(result["verdict"], "Wrong Answer", result)
                    self.assertLess(result["passed"], result["total"])

if __name__ == "__main__":
    unittest.main()
