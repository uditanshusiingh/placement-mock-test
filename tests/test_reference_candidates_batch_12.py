"""Four-language reference candidates for Advanced Coding 110-119."""
import json, re, shutil, unittest
from pathlib import Path
from advanced_function_runner import starter, wrap_source, _c_default, _split_signature, CPP
from runner import Handler

ROOT=Path(__file__).resolve().parents[1]
BANK=json.loads((ROOT/"advanced_hidden_cases.json").read_text(encoding="utf-8"))
LANGUAGES=("c","cpp","java","python")
CORRECT={
"python":{
110: "        out=[]\n        def dfs(i,path):\n            if i==len(s): out.append(path[:]); return\n            for j in range(i,len(s)):\n                if s[i:j+1]==s[i:j+1][::-1]:\n                    path.append(s[i:j+1]); dfs(j+1,path); path.pop()\n        dfs(0,[])\n        return out",
111: "        if not digits: return []\n        mp=[\"\",\"\",\"abc\",\"def\",\"ghi\",\"jkl\",\"mno\",\"pqrs\",\"tuv\",\"wxyz\"]\n        out=[\"\"]\n        for d in digits: out=[p+c for p in out for c in mp[int(d)]]\n        return out",
112: "        cols=set(); d1=set(); d2=set(); board=[\".\"*n for _ in range(n)]; out=[]\n        a=[list(r) for r in board]\n        def dfs(r):\n            if r==n: out.append([\"\".join(x) for x in a]); return\n            for c in range(n):\n                if c in cols or r-c in d1 or r+c in d2: continue\n                cols.add(c); d1.add(r-c); d2.add(r+c); a[r][c]=\"Q\"\n                dfs(r+1)\n                a[r][c]=\".\"; cols.remove(c); d1.remove(r-c); d2.remove(r+c)\n        dfs(0)\n        return out",
113: "        words=set(); out=[]\n        for op,w in operations:\n            if op==\"insert\": words.add(w)\n            elif op==\"search\": out.append(\"true\" if w in words else \"false\")\n            elif op==\"startsWith\": out.append(\"true\" if any(x.startswith(w) for x in words) else \"false\")\n        return out",
114: "        words=set(); out=[]\n        for op,w in operations:\n            if op==\"addWord\": words.add(w)\n            elif op==\"search\":\n                ok=any(len(x)==len(w) and all(a==\".\" or a==b for a,b in zip(w,x)) for x in words)\n                out.append(\"true\" if ok else \"false\")\n        return out",
115: "        m=len(board); n=len(board[0]) if m else 0; found=set()\n        def exists(word):\n            def dfs(r,c,i):\n                if i==len(word): return True\n                if r<0 or r>=m or c<0 or c>=n or board[r][c]!=word[i]: return False\n                ch=board[r][c]; board[r][c]=\"#\"\n                ok=dfs(r+1,c,i+1) or dfs(r-1,c,i+1) or dfs(r,c+1,i+1) or dfs(r,c-1,i+1)\n                board[r][c]=ch\n                return ok\n            return any(dfs(r,c,0) for r in range(m) for c in range(n))\n        for w in words:\n            if w not in found and exists(w): found.add(w)\n        return sorted(found)",
116: "        m=len(grid); n=len(grid[0]) if m else 0; seen=set(); ans=0\n        for r in range(m):\n            for c in range(n):\n                if grid[r][c]==\"1\" and (r,c) not in seen:\n                    ans+=1; stack=[(r,c)]; seen.add((r,c))\n                    while stack:\n                        x,y=stack.pop()\n                        for a,b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):\n                            if 0<=a<m and 0<=b<n and grid[a][b]==\"1\" and (a,b) not in seen:\n                                seen.add((a,b)); stack.append((a,b))\n        return ans",
117: "        if not node: return None\n        copies={node:Node(node.val)}\n        q=[node]\n        for u in q:\n            for v in u.neighbors:\n                if v not in copies:\n                    copies[v]=Node(v.val); q.append(v)\n                copies[u].neighbors.append(copies[v])\n        return copies[node]",
118: "        m=len(grid); n=len(grid[0]) if m else 0; seen=set(); best=0\n        for r in range(m):\n            for c in range(n):\n                if grid[r][c] and (r,c) not in seen:\n                    stack=[(r,c)]; seen.add((r,c)); size=0\n                    while stack:\n                        x,y=stack.pop(); size+=1\n                        for a,b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):\n                            if 0<=a<m and 0<=b<n and grid[a][b] and (a,b) not in seen:\n                                seen.add((a,b)); stack.append((a,b))\n                    best=max(best,size)\n        return best",
119: "        m=len(heights); n=len(heights[0]) if m else 0\n        def reach(starts):\n            seen=set(starts); stack=list(starts)\n            while stack:\n                r,c=stack.pop()\n                for a,b in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):\n                    if 0<=a<m and 0<=b<n and (a,b) not in seen and heights[a][b]>=heights[r][c]:\n                        seen.add((a,b)); stack.append((a,b))\n            return seen\n        p=reach([(0,c) for c in range(n)]+[(r,0) for r in range(m)])\n        a=reach([(m-1,c) for c in range(n)]+[(r,n-1) for r in range(m)])\n        return [list(x) for x in sorted(p&a)]"
},
"cpp":{
110: "vector<vector<string>>out;vector<string>path;function<void(int)>dfs=[&](int i){if(i==(int)s.size()){out.push_back(path);return;}for(int j=i;j<(int)s.size();j++){bool ok=1;for(int l=i,r=j;l<r;l++,r--)if(s[l]!=s[r]){ok=0;break;}if(ok){path.push_back(s.substr(i,j-i+1));dfs(j+1);path.pop_back();}}};dfs(0);return out;",
111: "if(digits.empty())return {};vector<string>mp={\"\",\"\",\"abc\",\"def\",\"ghi\",\"jkl\",\"mno\",\"pqrs\",\"tuv\",\"wxyz\"},out={\"\"};for(char d:digits){vector<string>next;for(auto&p:out)for(char c:mp[d-'0'])next.push_back(p+c);out.swap(next);}return out;",
112: "vector<vector<string>>out;vector<string>b(n,string(n,'.'));vector<int>col(n),d1(2*n),d2(2*n);function<void(int)>dfs=[&](int r){if(r==n){out.push_back(b);return;}for(int c=0;c<n;c++)if(!col[c]&&!d1[r-c+n]&&!d2[r+c]){col[c]=d1[r-c+n]=d2[r+c]=1;b[r][c]='Q';dfs(r+1);b[r][c]='.';col[c]=d1[r-c+n]=d2[r+c]=0;}};dfs(0);return out;",
113: "unordered_set<string>w;vector<string>out;for(auto&o:operations){if(o[0]==\"insert\")w.insert(o[1]);else if(o[0]==\"search\")out.push_back(w.count(o[1])?\"true\":\"false\");else if(o[0]==\"startsWith\"){bool ok=0;for(auto&s:w)if(s.rfind(o[1],0)==0){ok=1;break;}out.push_back(ok?\"true\":\"false\");}}return out;",
114: "unordered_set<string>w;vector<string>out;for(auto&o:operations){if(o[0]==\"addWord\")w.insert(o[1]);else if(o[0]==\"search\"){bool ok=0;for(auto&s:w)if(s.size()==o[1].size()){int j=0;while(j<(int)s.size()&&(o[1][j]=='.'||o[1][j]==s[j]))j++;if(j==(int)s.size()){ok=1;break;}}out.push_back(ok?\"true\":\"false\");}}return out;",
115: "int m=board.size(),n=m?board[0].size():0;set<string>found;for(auto&w:words){function<bool(int,int,int)>dfs=[&](int r,int c,int i){if(i==(int)w.size())return true;if(r<0||r>=m||c<0||c>=n||board[r][c]!=w[i])return false;char ch=board[r][c];board[r][c]='#';bool ok=dfs(r+1,c,i+1)||dfs(r-1,c,i+1)||dfs(r,c+1,i+1)||dfs(r,c-1,i+1);board[r][c]=ch;return ok;};bool ok=0;for(int r=0;r<m&&!ok;r++)for(int c=0;c<n&&!ok;c++)ok=dfs(r,c,0);if(ok)found.insert(w);}return vector<string>(found.begin(),found.end());",
116: "int m=grid.size(),n=m?grid[0].size():0,ans=0;vector<vector<int>>vis(m,vector<int>(n));int dr[4]={1,-1,0,0},dc[4]={0,0,1,-1};for(int r=0;r<m;r++)for(int c=0;c<n;c++)if(grid[r][c]=='1'&&!vis[r][c]){ans++;queue<pair<int,int>>q;q.push({r,c});vis[r][c]=1;while(!q.empty()){auto [x,y]=q.front();q.pop();for(int k=0;k<4;k++){int a=x+dr[k],b=y+dc[k];if(a>=0&&a<m&&b>=0&&b<n&&!vis[a][b]&&grid[a][b]=='1'){vis[a][b]=1;q.push({a,b});}}}}return ans;",
117: "if(!node)return nullptr;unordered_map<Node*,Node*>mp;queue<Node*>q;mp[node]=new Node(node->val);q.push(node);while(!q.empty()){Node*u=q.front();q.pop();for(Node*v:u->neighbors){if(!mp.count(v)){mp[v]=new Node(v->val);q.push(v);}mp[u]->neighbors.push_back(mp[v]);}}return mp[node];",
118: "int m=grid.size(),n=m?grid[0].size():0,best=0;vector<vector<int>>vis(m,vector<int>(n));int dr[4]={1,-1,0,0},dc[4]={0,0,1,-1};for(int r=0;r<m;r++)for(int c=0;c<n;c++)if(grid[r][c]&&!vis[r][c]){int z=0;queue<pair<int,int>>q;q.push({r,c});vis[r][c]=1;while(!q.empty()){auto [x,y]=q.front();q.pop();z++;for(int k=0;k<4;k++){int a=x+dr[k],b=y+dc[k];if(a>=0&&a<m&&b>=0&&b<n&&grid[a][b]&&!vis[a][b]){vis[a][b]=1;q.push({a,b});}}}best=max(best,z);}return best;",
119: "int m=heights.size(),n=m?heights[0].size():0;vector<vector<int>>p(m,vector<int>(n)),a=p;queue<pair<int,int>>q;for(int c=0;c<n;c++){p[0][c]=1;q.push({0,c});a[m-1][c]=1;q.push({m-1,c});}for(int r=0;r<m;r++){p[r][0]=1;q.push({r,0});a[r][n-1]=1;q.push({r,n-1});}int dr[4]={1,-1,0,0},dc[4]={0,0,1,-1};auto bfs=[&](vector<vector<int>>&v){queue<pair<int,int>>z;for(int r=0;r<m;r++)for(int c=0;c<n;c++)if(v[r][c])z.push({r,c});while(!z.empty()){auto [x,y]=z.front();z.pop();for(int k=0;k<4;k++){int u=x+dr[k],w=y+dc[k];if(u>=0&&u<m&&w>=0&&w<n&&!v[u][w]&&heights[u][w]>=heights[x][y]){v[u][w]=1;z.push({u,w});}}}};bfs(p);bfs(a);vector<vector<int>>out;for(int r=0;r<m;r++)for(int c=0;c<n;c++)if(p[r][c]&&a[r][c])out.push_back({r,c});return out;"
},
"java":{
110: "List<List<String>>out=new ArrayList<>();palDfs(s,0,new ArrayList<>(),out);return out;",
111: "if(digits.length()==0)return new ArrayList<>();String[]mp={\"\",\"\",\"abc\",\"def\",\"ghi\",\"jkl\",\"mno\",\"pqrs\",\"tuv\",\"wxyz\"};List<String>out=new ArrayList<>();out.add(\"\");for(char d:digits.toCharArray()){List<String>next=new ArrayList<>();for(String p:out)for(char c:mp[d-'0'].toCharArray())next.add(p+c);out=next;}return out;",
112: "List<List<String>>out=new ArrayList<>();char[][]b=new char[n][n];for(char[]r:b)Arrays.fill(r,'.');nqDfs(0,b,new boolean[n],new boolean[2*n],new boolean[2*n],out);return out;",
113: "Set<String>w=new HashSet<>();List<String>out=new ArrayList<>();for(List<String>o:operations){String op=o.get(0),s=o.get(1);if(op.equals(\"insert\"))w.add(s);else if(op.equals(\"search\"))out.add(w.contains(s)?\"true\":\"false\");else if(op.equals(\"startsWith\")){boolean ok=false;for(String x:w)if(x.startsWith(s)){ok=true;break;}out.add(ok?\"true\":\"false\");}}return out;",
114: "Set<String>w=new HashSet<>();List<String>out=new ArrayList<>();for(List<String>o:operations){String op=o.get(0),s=o.get(1);if(op.equals(\"addWord\"))w.add(s);else if(op.equals(\"search\")){boolean ok=false;for(String x:w)if(x.length()==s.length()){int j=0;while(j<x.length()&&(s.charAt(j)=='.'||s.charAt(j)==x.charAt(j)))j++;if(j==x.length()){ok=true;break;}}out.add(ok?\"true\":\"false\");}}return out;",
115: "int m=board.size(),n=m==0?0:board.get(0).size();Set<String>found=new TreeSet<>();for(String w:words){boolean ok=false;for(int r=0;r<m&&!ok;r++)for(int c=0;c<n&&!ok;c++)ok=wordFind(board,w,r,c,0);if(ok)found.add(w);}return new ArrayList<>(found);",
116: "int m=grid.size(),n=m==0?0:grid.get(0).size(),ans=0;boolean[][]v=new boolean[m][n];int[]dr={1,-1,0,0},dc={0,0,1,-1};for(int r=0;r<m;r++)for(int c=0;c<n;c++)if(grid.get(r).get(c)=='1'&&!v[r][c]){ans++;ArrayDeque<int[]>q=new ArrayDeque<>();q.add(new int[]{r,c});v[r][c]=true;while(!q.isEmpty()){int[]p=q.remove();for(int k=0;k<4;k++){int x=p[0]+dr[k],y=p[1]+dc[k];if(x>=0&&x<m&&y>=0&&y<n&&!v[x][y]&&grid.get(x).get(y)=='1'){v[x][y]=true;q.add(new int[]{x,y});}}}}return ans;",
117: "if(node==null)return null;Map<Node,Node>mp=new IdentityHashMap<>();Queue<Node>q=new ArrayDeque<>();mp.put(node,new Node(node.val));q.add(node);while(!q.isEmpty()){Node u=q.remove();for(Node v:u.neighbors){if(!mp.containsKey(v)){mp.put(v,new Node(v.val));q.add(v);}mp.get(u).neighbors.add(mp.get(v));}}return mp.get(node);",
118: "int m=grid.size(),n=m==0?0:grid.get(0).size(),best=0;boolean[][]v=new boolean[m][n];int[]dr={1,-1,0,0},dc={0,0,1,-1};for(int r=0;r<m;r++)for(int c=0;c<n;c++)if(grid.get(r).get(c)==1&&!v[r][c]){int z=0;ArrayDeque<int[]>q=new ArrayDeque<>();q.add(new int[]{r,c});v[r][c]=true;while(!q.isEmpty()){int[]p=q.remove();z++;for(int k=0;k<4;k++){int x=p[0]+dr[k],y=p[1]+dc[k];if(x>=0&&x<m&&y>=0&&y<n&&!v[x][y]&&grid.get(x).get(y)==1){v[x][y]=true;q.add(new int[]{x,y});}}}best=Math.max(best,z);}return best;",
119: "int m=heights.size(),n=m==0?0:heights.get(0).size();boolean[][]p=new boolean[m][n],a=new boolean[m][n];ArrayDeque<int[]>q=new ArrayDeque<>();for(int c=0;c<n;c++){p[0][c]=true;q.add(new int[]{0,c});a[m-1][c]=true;}for(int r=0;r<m;r++){p[r][0]=true;q.add(new int[]{r,0});a[r][n-1]=true;}pacBfs(heights,p);pacBfs(heights,a);List<List<Integer>>out=new ArrayList<>();for(int r=0;r<m;r++)for(int c=0;c<n;c++)if(p[r][c]&&a[r][c])out.add(Arrays.asList(r,c));return out;"
},
"c":{
110: "StringMatrix out={calloc(10000,sizeof(StringArray)),0};char path[128][128];int len=0,n=(int)strlen(s);void dfs(int i){if(i==n){StringArray row={calloc((size_t)len,sizeof(char*)),len};for(int k=0;k<len;k++)row.data[k]=dupstr(path[k]);out.data[out.size++]=row;return;}for(int j=i;j<n;j++){int ok=1;for(int l=i,r=j;l<r;l++,r--)if(s[l]!=s[r])ok=0;if(ok){memcpy(path[len],s+i,(size_t)(j-i+1));path[len][j-i+1]=0;len++;dfs(j+1);len--;}}}dfs(0);return out;",
111: "if(!digits[0])return (StringArray){NULL,0};char*mp[]={\"\",\"\",\"abc\",\"def\",\"ghi\",\"jkl\",\"mno\",\"pqrs\",\"tuv\",\"wxyz\"};StringArray out={calloc(10000,sizeof(char*)),1};out.data[0]=dupstr(\"\");for(int i=0;digits[i];i++){StringArray nx={calloc(10000,sizeof(char*)),0};for(int j=0;j<out.size;j++)for(char*p=mp[digits[i]-'0'];*p;p++){char*b=malloc(strlen(out.data[j])+2);strcpy(b,out.data[j]);int z=strlen(b);b[z]=*p;b[z+1]=0;nx.data[nx.size++]=b;}out=nx;}return out;",
112: "StringMatrix out={calloc(100,sizeof(StringArray)),0};char b[12][12];int col[12]={0},d1[24]={0},d2[24]={0};for(int i=0;i<n;i++)for(int j=0;j<n;j++)b[i][j]='.';void dfs(int r){if(r==n){StringArray row={calloc((size_t)n,sizeof(char*)),n};for(int i=0;i<n;i++){b[i][n]=0;row.data[i]=dupstr(b[i]);}out.data[out.size++]=row;return;}for(int j=0;j<n;j++)if(!col[j]&&!d1[r-j+n]&&!d2[r+j]){col[j]=d1[r-j+n]=d2[r+j]=1;b[r][j]='Q';dfs(r+1);b[r][j]='.';col[j]=d1[r-j+n]=d2[r+j]=0;}}dfs(0);return out;",
113: "StringArray out={calloc((size_t)operations.size,sizeof(char*)),0};char*words[2048];int nw=0;for(int i=0;i<operations.size;i++){char*op=operations.data[i].data[0],*w=operations.data[i].data[1];if(!strcmp(op,\"insert\")){int has=0;for(int j=0;j<nw;j++)if(!strcmp(words[j],w))has=1;if(!has)words[nw++]=dupstr(w);}else if(!strcmp(op,\"search\")||!strcmp(op,\"startsWith\")){int ok=0;for(int j=0;j<nw;j++)if(!strcmp(op,\"search\")?!strcmp(words[j],w):!strncmp(words[j],w,strlen(w)))ok=1;out.data[out.size++]=dupstr(ok?\"true\":\"false\");}}return out;",
114: "StringArray out={calloc((size_t)operations.size,sizeof(char*)),0};char*words[2048];int nw=0;for(int i=0;i<operations.size;i++){char*op=operations.data[i].data[0],*w=operations.data[i].data[1];if(!strcmp(op,\"addWord\"))words[nw++]=dupstr(w);else if(!strcmp(op,\"search\")){int ok=0;for(int j=0;j<nw&&!ok;j++)if(strlen(words[j])==strlen(w)){int k=0;while(w[k]&&(w[k]=='.'||w[k]==words[j][k]))k++;if(!w[k])ok=1;}out.data[out.size++]=dupstr(ok?\"true\":\"false\");}}return out;",
115: "int m=board.size,n=m?board.data[0].size:0;StringArray out={calloc((size_t)words.size,sizeof(char*)),0};for(int z=0;z<words.size;z++){char*w=words.data[z];int found=0;int dfs(int r,int c,int i){if(!w[i])return 1;if(r<0||r>=m||c<0||c>=n||board.data[r].data[c]!=w[i])return 0;char x=board.data[r].data[c];board.data[r].data[c]='#';int ok=dfs(r+1,c,i+1)||dfs(r-1,c,i+1)||dfs(r,c+1,i+1)||dfs(r,c-1,i+1);board.data[r].data[c]=x;return ok;}for(int r=0;r<m&&!found;r++)for(int c=0;c<n&&!found;c++)found=dfs(r,c,0);if(found){int dup=0;for(int j=0;j<out.size;j++)if(!strcmp(out.data[j],w))dup=1;if(!dup)out.data[out.size++]=dupstr(w);}}for(int i=0;i<out.size;i++)for(int j=i+1;j<out.size;j++)if(strcmp(out.data[i],out.data[j])>0){char*x=out.data[i];out.data[i]=out.data[j];out.data[j]=x;}return out;",
116: "int m=grid.size,n=m?grid.data[0].size:0,ans=0;int vis[64][64]={0},dr[4]={1,-1,0,0},dc[4]={0,0,1,-1};for(int r=0;r<m;r++)for(int c=0;c<n;c++)if(grid.data[r].data[c]=='1'&&!vis[r][c]){ans++;int qr[4096],qc[4096],h=0,t=0;qr[t]=r;qc[t++]=c;vis[r][c]=1;while(h<t){int x=qr[h],y=qc[h++];for(int k=0;k<4;k++){int a=x+dr[k],b=y+dc[k];if(a>=0&&a<m&&b>=0&&b<n&&!vis[a][b]&&grid.data[a].data[b]=='1'){vis[a][b]=1;qr[t]=a;qc[t++]=b;}}}}return ans;",
117: "if(!node)return NULL;Node*mp[2048]={0};Node*queue[2048];int h=0,t=0;Node*root=calloc(1,sizeof(Node));root->val=node->val;mp[node->val]=root;queue[t++]=node;while(h<t){Node*u=queue[h++],*cu=mp[u->val];cu->neighbors=calloc((size_t)u->neighborsSize,sizeof(Node*));cu->neighborsSize=u->neighborsSize;for(int i=0;i<u->neighborsSize;i++){Node*v=u->neighbors[i];if(!mp[v->val]){mp[v->val]=calloc(1,sizeof(Node));mp[v->val]->val=v->val;queue[t++]=v;}cu->neighbors[i]=mp[v->val];}}return root;",
118: "int m=grid.size,n=m?grid.data[0].size:0,best=0,vis[64][64]={0},dr[4]={1,-1,0,0},dc[4]={0,0,1,-1};for(int r=0;r<m;r++)for(int c=0;c<n;c++)if(grid.data[r].data[c]&&!vis[r][c]){int qr[4096],qc[4096],h=0,t=0,z=0;qr[t]=r;qc[t++]=c;vis[r][c]=1;while(h<t){int x=qr[h],y=qc[h++];z++;for(int k=0;k<4;k++){int a=x+dr[k],b=y+dc[k];if(a>=0&&a<m&&b>=0&&b<n&&!vis[a][b]&&grid.data[a].data[b]){vis[a][b]=1;qr[t]=a;qc[t++]=b;}}}if(z>best)best=z;}return best;",
119: "int m=heights.size,n=m?heights.data[0].size:0,p[64][64]={0},a[64][64]={0},qr[4096],qc[4096],h,t,dr[4]={1,-1,0,0},dc[4]={0,0,1,-1};void bfs(int v[64][64]){h=t=0;for(int r=0;r<m;r++)for(int c=0;c<n;c++)if(v[r][c]){qr[t]=r;qc[t++]=c;}while(h<t){int x=qr[h],y=qc[h++];for(int k=0;k<4;k++){int u=x+dr[k],w=y+dc[k];if(u>=0&&u<m&&w>=0&&w<n&&!v[u][w]&&heights.data[u].data[w]>=heights.data[x].data[y]){v[u][w]=1;qr[t]=u;qc[t++]=w;}}}}for(int c=0;c<n;c++){p[0][c]=1;a[m-1][c]=1;}for(int r=0;r<m;r++){p[r][0]=1;a[r][n-1]=1;}bfs(p);bfs(a);IntMatrix out={calloc((size_t)(m*n),sizeof(IntArray)),0};for(int r=0;r<m;r++)for(int c=0;c<n;c++)if(p[r][c]&&a[r][c]){IntArray row={calloc(2,sizeof(int)),2};row.data[0]=r;row.data[1]=c;out.data[out.size++]=row;}return out;"
}
}
JAVA_HELPERS={
110: "private void palDfs(String s,int i,List<String>p,List<List<String>>o){if(i==s.length()){o.add(new ArrayList<>(p));return;}for(int j=i;j<s.length();j++){int l=i,r=j;while(l<r&&s.charAt(l)==s.charAt(r)){l++;r--;}if(l>=r){p.add(s.substring(i,j+1));palDfs(s,j+1,p,o);p.remove(p.size()-1);}}}",
112: "private void nqDfs(int r,char[][]b,boolean[]c,boolean[]d1,boolean[]d2,List<List<String>>o){int n=b.length;if(r==n){List<String>x=new ArrayList<>();for(char[]row:b)x.add(new String(row));o.add(x);return;}for(int j=0;j<n;j++)if(!c[j]&&!d1[r-j+n]&&!d2[r+j]){c[j]=d1[r-j+n]=d2[r+j]=true;b[r][j]='Q';nqDfs(r+1,b,c,d1,d2,o);b[r][j]='.';c[j]=d1[r-j+n]=d2[r+j]=false;}}",
115: "private boolean wordFind(List<List<Character>>b,String w,int r,int c,int i){if(i==w.length())return true;if(r<0||r>=b.size()||c<0||c>=b.get(0).size()||b.get(r).get(c)!=w.charAt(i))return false;char x=b.get(r).set(c,'#');boolean ok=wordFind(b,w,r+1,c,i+1)||wordFind(b,w,r-1,c,i+1)||wordFind(b,w,r,c+1,i+1)||wordFind(b,w,r,c-1,i+1);b.get(r).set(c,x);return ok;}",
119: "private void pacBfs(List<List<Integer>>h,boolean[][]v){int m=h.size(),n=h.get(0).size();ArrayDeque<int[]>q=new ArrayDeque<>();for(int r=0;r<m;r++)for(int c=0;c<n;c++)if(v[r][c])q.add(new int[]{r,c});int[]dr={1,-1,0,0},dc={0,0,1,-1};while(!q.isEmpty()){int[]p=q.remove();for(int k=0;k<4;k++){int x=p[0]+dr[k],y=p[1]+dc[k];if(x>=0&&x<m&&y>=0&&y<n&&!v[x][y]&&h.get(x).get(y)>=h.get(p[0]).get(p[1])){v[x][y]=true;q.add(new int[]{x,y});}}}}"
}
WRONG={
"python":{
110: "        return []",
111: "        return []",
112: "        return []",
113: "        return []",
114: "        return []",
115: "        return []",
116: "        return 0",
117: "        return None",
118: "        return 0",
119: "        return []"
},
"cpp":{
110: "return {};",
111: "return {};",
112: "return {};",
113: "return {};",
114: "return {};",
115: "return {};",
116: "return 0;",
117: "return nullptr;",
118: "return 0;",
119: "return {};"
},
"java":{
110: "return new ArrayList<>();",
111: "return new ArrayList<>();",
112: "return new ArrayList<>();",
113: "return new ArrayList<>();",
114: "return new ArrayList<>();",
115: "return new ArrayList<>();",
116: "return 0;",
117: "return null;",
118: "return 0;",
119: "return new ArrayList<>();"
},
"c":{
110: "return (StringMatrix){NULL,0};",
111: "return (StringArray){NULL,0};",
112: "return (StringMatrix){NULL,0};",
113: "return (StringArray){NULL,0};",
114: "return (StringArray){NULL,0};",
115: "return (StringArray){NULL,0};",
116: "return 0;",
117: "return NULL;",
118: "return 0;",
119: "return (IntMatrix){NULL,0};"
}
}
def _candidate_source(language,problem,body):
    source=starter(language,problem)
    if language=="python":
        source=re.sub(r"        # TODO: implement this method\n        [^\n]+",body,source,count=1)
    elif language=="c":
        ret=_split_signature(CPP[problem][0])[0]
        source=re.sub(re.escape(_c_default(ret)),lambda _:body,source,count=1)
        source=source.replace("#include <ctype.h>", "#include <ctype.h>\\n#include <limits.h>\\nstatic char *dupstr(const char *s);",1)
    else:
        source=__import__("re").sub(r"// TODO: implement this method(?:\n[ \t]*return [^;\n]+;)?",body,source,count=1)
        if language=="java" and problem in JAVA_HELPERS:
            marker="\n}\n"; pos=source.rfind(marker)
            source=source[:pos]+"\n    "+JAVA_HELPERS[problem]+source[pos:]
    return wrap_source(language,source,problem)
class _Capture:
    def send_json(self,status,payload): self.status,self.payload=status,payload
def _execute(language,problem,source):
    cap=_Capture()
    Handler.run_solution(cap,language,problem,source,
        [(x["input"],x["output"]) for x in BANK[problem]],visible_count=0,submit_mode=True)
    if cap.status!=200: raise AssertionError((language,problem,cap.status,cap.payload))
    return cap.payload
class ReferenceCandidateBatch12Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing=[x for x in ("gcc","g++","javac","java") if not shutil.which(x)]
        if missing: raise unittest.SkipTest("Missing required toolchains: "+", ".join(missing))
    def test_correct_candidates_accepted_for_110_through_119(self):
        for p in range(110,120):
            self.assertTrue(BANK[p],f"missing fixtures for {p}")
            for lang in LANGUAGES:
                with self.subTest(problem=p,language=lang):
                    result=_execute(lang,p,_candidate_source(lang,p,CORRECT[lang][p]))
                    self.assertEqual(result["verdict"],"Accepted",result)
                    self.assertEqual(result["passed"],result["total"])
                    self.assertEqual(result["total"],len(BANK[p]))
    def test_wrong_candidates_rejected_for_110_through_119(self):
        for p in range(110,120):
            for lang in LANGUAGES:
                with self.subTest(problem=p,language=lang):
                    result=_execute(lang,p,_candidate_source(lang,p,WRONG[lang][p]))
                    self.assertEqual(result["verdict"],"Wrong Answer",result)
                    self.assertLess(result["passed"],result["total"])
if __name__=="__main__": unittest.main()
