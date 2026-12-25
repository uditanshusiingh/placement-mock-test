"""Four-language reference candidates for Advanced Coding 120-129."""
import json, re, shutil, unittest
from pathlib import Path
from advanced_function_runner import starter, wrap_source, _c_default, _split_signature, CPP
from runner import Handler

ROOT=Path(__file__).resolve().parents[1]
BANK=json.loads((ROOT/"advanced_hidden_cases.json").read_text(encoding="utf-8"))
LANGUAGES=("c","cpp","java","python")
CORRECT={
"python":{
120: "        if not board or not board[0]: return board\n        m,n=len(board),len(board[0]); stack=[]\n        for r in range(m):\n            for c in (0,n-1):\n                if board[r][c]=='O': board[r][c]='#'; stack.append((r,c))\n        for c in range(n):\n            for r in (0,m-1):\n                if board[r][c]=='O': board[r][c]='#'; stack.append((r,c))\n        while stack:\n            r,c=stack.pop()\n            for x,y in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):\n                if 0<=x<m and 0<=y<n and board[x][y]=='O': board[x][y]='#'; stack.append((x,y))\n        for r in range(m):\n            for c in range(n):\n                if board[r][c]=='O': board[r][c]='X'\n                elif board[r][c]=='#': board[r][c]='O'\n        return board",
121: "        m=len(grid); n=len(grid[0]) if m else 0; q=[]; fresh=0\n        for r in range(m):\n            for c in range(n):\n                if grid[r][c]==2: q.append((r,c))\n                elif grid[r][c]==1: fresh+=1\n        head=0; minutes=0\n        while head<len(q) and fresh:\n            for _ in range(len(q)-head):\n                r,c=q[head]; head+=1\n                for x,y in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):\n                    if 0<=x<m and 0<=y<n and grid[x][y]==1:\n                        grid[x][y]=2; fresh-=1; q.append((x,y))\n            minutes+=1\n        return minutes if fresh==0 else -1",
122: "        g=[[] for _ in range(numCourses)]; indeg=[0]*numCourses\n        for a,b in prerequisites: g[b].append(a); indeg[a]+=1\n        q=[i for i in range(numCourses) if indeg[i]==0]; head=0\n        while head<len(q):\n            u=q[head]; head+=1\n            for v in g[u]:\n                indeg[v]-=1\n                if indeg[v]==0: q.append(v)\n        return len(q)==numCourses",
123: "        g=[[] for _ in range(numCourses)]; indeg=[0]*numCourses\n        for a,b in prerequisites: g[b].append(a); indeg[a]+=1\n        q=[i for i in range(numCourses) if indeg[i]==0]; head=0; out=[]\n        while head<len(q):\n            u=q[head]; head+=1; out.append(u)\n            for v in g[u]:\n                indeg[v]-=1\n                if indeg[v]==0: q.append(v)\n        return out if len(out)==numCourses else []",
124: "        words=set(wordList)\n        if endWord not in words: return 0\n        q=[beginWord]; dist={beginWord:1}; head=0\n        while head<len(q):\n            w=q[head]; head+=1\n            if w==endWord: return dist[w]\n            for i in range(len(w)):\n                for ch in 'abcdefghijklmnopqrstuvwxyz':\n                    z=w[:i]+ch+w[i+1:]\n                    if z in words and z not in dist:\n                        dist[z]=dist[w]+1; q.append(z)\n        return 0",
125: "        g=[[] for _ in range(n+1)]\n        for u,v,w in times: g[u].append((v,w))\n        import heapq\n        d=[10**18]*(n+1); d[k]=0; h=[(0,k)]\n        while h:\n            du,u=heapq.heappop(h)\n            if du!=d[u]: continue\n            for v,w in g[u]:\n                nd=du+w\n                if nd<d[v]: d[v]=nd; heapq.heappush(h,(nd,v))\n        ans=max(d[1:])\n        return -1 if ans==10**18 else ans",
126: "        n=len(points)\n        if n<2: return 0\n        used=[False]*n; d=[10**18]*n; d[0]=0; ans=0\n        for _ in range(n):\n            u=min((d[i],i) for i in range(n) if not used[i])[1]\n            used[u]=True; ans+=d[u]\n            for v in range(n):\n                if not used[v]: d[v]=min(d[v],abs(points[u][0]-points[v][0])+abs(points[u][1]-points[v][1]))\n        return ans",
127: "        d=[10**18]*n; d[src]=0\n        for _ in range(k+1):\n            nd=d[:]\n            for u,v,w in flights:\n                if d[u]!=10**18 and d[u]+w<nd[v]: nd[v]=d[u]+w\n            d=nd\n        return -1 if d[dst]==10**18 else d[dst]",
128: "        import heapq\n        n=len(grid); d=[[10**18]*n for _ in range(n)]; d[0][0]=grid[0][0]; h=[(grid[0][0],0,0)]\n        while h:\n            t,r,c=heapq.heappop(h)\n            if (r,c)==(n-1,n-1): return t\n            if t!=d[r][c]: continue\n            for x,y in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):\n                if 0<=x<n and 0<=y<n:\n                    z=max(t,grid[x][y])\n                    if z<d[x][y]: d[x][y]=z; heapq.heappush(h,(z,x,y))\n        return -1",
129: "        from collections import defaultdict\n        g=defaultdict(list)\n        for a,b in tickets: g[a].append(b)\n        for a in g: g[a].sort(reverse=True)\n        st=['JFK']; out=[]\n        while st:\n            while g[st[-1]]: st.append(g[st[-1]].pop())\n            out.append(st.pop())\n        return out[::-1]"
},
"cpp":{
120: "int m=board.size(),n=m?(int)board[0].size():0;if(!m||!n)return board;queue<pair<int,int>>q;auto add=[&](int r,int c){if(board[r][c]=='O'){board[r][c]='#';q.push({r,c});}};for(int r=0;r<m;r++){add(r,0);add(r,n-1);}for(int c=0;c<n;c++){add(0,c);add(m-1,c);}int dr[4]={1,-1,0,0},dc[4]={0,0,1,-1};while(!q.empty()){auto [r,c]=q.front();q.pop();for(int k=0;k<4;k++){int x=r+dr[k],y=c+dc[k];if(x>=0&&x<m&&y>=0&&y<n&&board[x][y]=='O')add(x,y);}}for(auto&row:board)for(char&v:row){if(v=='O')v='X';else if(v=='#')v='O';}return board;",
121: "int m=grid.size(),n=m?grid[0].size():0,f=0,ans=0;queue<pair<int,int>>q;for(int r=0;r<m;r++)for(int c=0;c<n;c++){if(grid[r][c]==2)q.push({r,c});else if(grid[r][c]==1)f++;}while(!q.empty()&&f){int z=q.size();ans++;while(z--){auto [r,c]=q.front();q.pop();for(auto [x,y]:vector<pair<int,int>>{{r+1,c},{r-1,c},{r,c+1},{r,c-1}})if(x>=0&&x<m&&y>=0&&y<n&&grid[x][y]==1){grid[x][y]=2;f--;q.push({x,y});}}}return f?-1:ans;",
122: "vector<vector<int>>g(numCourses);vector<int>d(numCourses);for(auto&p:prerequisites){g[p[1]].push_back(p[0]);d[p[0]]++;}queue<int>q;for(int i=0;i<numCourses;i++)if(!d[i])q.push(i);int seen=0;while(!q.empty()){int u=q.front();q.pop();seen++;for(int v:g[u])if(--d[v]==0)q.push(v);}return seen==numCourses;",
123: "vector<vector<int>>g(numCourses);vector<int>d(numCourses),out;for(auto&p:prerequisites){g[p[1]].push_back(p[0]);d[p[0]]++;}queue<int>q;for(int i=0;i<numCourses;i++)if(!d[i])q.push(i);while(!q.empty()){int u=q.front();q.pop();out.push_back(u);for(int v:g[u])if(--d[v]==0)q.push(v);}return (int)out.size()==numCourses?out:vector<int>{};",
124: "unordered_set<string>w(wordList.begin(),wordList.end());if(!w.count(endWord))return 0;queue<pair<string,int>>q;q.push({beginWord,1});unordered_set<string>seen={beginWord};while(!q.empty()){auto [s,d]=q.front();q.pop();if(s==endWord)return d;for(int i=0;i<(int)s.size();i++){string t=s;for(char c='a';c<='z';c++){t[i]=c;if(w.count(t)&&!seen.count(t)){seen.insert(t);q.push({t,d+1});}}}}return 0;",
125: "vector<vector<pair<int,int>>>g(n+1);for(auto&t:times)g[t[0]].push_back({t[1],t[2]});vector<int>d(n+1,INT_MAX);priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>>q;d[k]=0;q.push({0,k});while(!q.empty()){auto [du,u]=q.top();q.pop();if(du!=d[u])continue;for(auto [v,w]:g[u])if(du+w<d[v]){d[v]=du+w;q.push({d[v],v});}}int ans=*max_element(d.begin()+1,d.end());return ans==INT_MAX?-1:ans;",
126: "int n=points.size();if(n<2)return 0;vector<int>d(n,INT_MAX),used(n);d[0]=0;int ans=0;for(int z=0;z<n;z++){int u=-1;for(int i=0;i<n;i++)if(!used[i]&&(u<0||d[i]<d[u]))u=i;used[u]=1;ans+=d[u];for(int v=0;v<n;v++)if(!used[v])d[v]=min(d[v],abs(points[u][0]-points[v][0])+abs(points[u][1]-points[v][1]));}return ans;",
127: "vector<int>d(n,INT_MAX);d[src]=0;for(int z=0;z<=k;z++){vector<int>nd=d;for(auto&f:flights)if(d[f[0]]!=INT_MAX&&d[f[0]]+f[2]<nd[f[1]])nd[f[1]]=d[f[0]]+f[2];d.swap(nd);}return d[dst]==INT_MAX?-1:d[dst];",
128: "int n=grid.size();vector<vector<int>>d(n,vector<int>(n,INT_MAX));priority_queue<tuple<int,int,int>,vector<tuple<int,int,int>>,greater<tuple<int,int,int>>>q;d[0][0]=grid[0][0];q.push({d[0][0],0,0});while(!q.empty()){auto [t,r,c]=q.top();q.pop();if(t!=d[r][c])continue;if(r==n-1&&c==n-1)return t;for(auto [x,y]:vector<pair<int,int>>{{r+1,c},{r-1,c},{r,c+1},{r,c-1}})if(x>=0&&x<n&&y>=0&&y<n){int z=max(t,grid[x][y]);if(z<d[x][y]){d[x][y]=z;q.push({z,x,y});}}}return -1;",
129: "map<string,multiset<string>>g;for(auto&t:tickets)g[t[0]].insert(t[1]);vector<string>st={\"JFK\"},out;while(!st.empty()){string u=st.back();if(g[u].empty()){out.push_back(u);st.pop_back();}else{auto it=g[u].begin();string v=*it;g[u].erase(it);st.push_back(v);}}reverse(out.begin(),out.end());return out;"
},
"java":{
120: "int m=board.size(),n=m==0?0:board.get(0).size();if(m==0||n==0)return board;ArrayDeque<int[]>q=new ArrayDeque<>();for(int r=0;r<m;r++){if(board.get(r).get(0)=='O'){board.get(r).set(0,'#');q.add(new int[]{r,0});}if(board.get(r).get(n-1)=='O'){board.get(r).set(n-1,'#');q.add(new int[]{r,n-1});}}for(int c=0;c<n;c++){if(board.get(0).get(c)=='O'){board.get(0).set(c,'#');q.add(new int[]{0,c});}if(board.get(m-1).get(c)=='O'){board.get(m-1).set(c,'#');q.add(new int[]{m-1,c});}}int[]dr={1,-1,0,0},dc={0,0,1,-1};while(!q.isEmpty()){int[]p=q.remove();for(int k=0;k<4;k++){int x=p[0]+dr[k],y=p[1]+dc[k];if(x>=0&&x<m&&y>=0&&y<n&&board.get(x).get(y)=='O'){board.get(x).set(y,'#');q.add(new int[]{x,y});}}}for(List<Character>row:board)for(int c=0;c<row.size();c++){if(row.get(c)=='O')row.set(c,'X');else if(row.get(c)=='#')row.set(c,'O');}return board;",
121: "int m=grid.size(),n=m==0?0:grid.get(0).size(),fresh=0,ans=0;ArrayDeque<int[]>q=new ArrayDeque<>();for(int r=0;r<m;r++)for(int c=0;c<n;c++){int v=grid.get(r).get(c);if(v==2)q.add(new int[]{r,c});else if(v==1)fresh++;}while(!q.isEmpty()&&fresh>0){int z=q.size();ans++;while(z-->0){int[]p=q.remove();int[][]ds={{1,0},{-1,0},{0,1},{0,-1}};for(int[]d:ds){int x=p[0]+d[0],y=p[1]+d[1];if(x>=0&&x<m&&y>=0&&y<n&&grid.get(x).get(y)==1){grid.get(x).set(y,2);fresh--;q.add(new int[]{x,y});}}}}return fresh==0?ans:-1;",
122: "List<List<Integer>>g=new ArrayList<>();int[]d=new int[numCourses];for(int i=0;i<numCourses;i++)g.add(new ArrayList<>());for(List<Integer>p:prerequisites){g.get(p.get(1)).add(p.get(0));d[p.get(0)]++;}ArrayDeque<Integer>q=new ArrayDeque<>();for(int i=0;i<numCourses;i++)if(d[i]==0)q.add(i);int seen=0;while(!q.isEmpty()){int u=q.remove();seen++;for(int v:g.get(u))if(--d[v]==0)q.add(v);}return seen==numCourses;",
123: "List<List<Integer>>g=new ArrayList<>();int[]d=new int[numCourses];for(int i=0;i<numCourses;i++)g.add(new ArrayList<>());for(List<Integer>p:prerequisites){g.get(p.get(1)).add(p.get(0));d[p.get(0)]++;}ArrayDeque<Integer>q=new ArrayDeque<>();for(int i=0;i<numCourses;i++)if(d[i]==0)q.add(i);List<Integer>out=new ArrayList<>();while(!q.isEmpty()){int u=q.remove();out.add(u);for(int v:g.get(u))if(--d[v]==0)q.add(v);}if(out.size()!=numCourses)return new int[0];int[]a=new int[out.size()];for(int i=0;i<a.length;i++)a[i]=out.get(i);return a;",
124: "Set<String>w=new HashSet<>(wordList);if(!w.contains(endWord))return 0;ArrayDeque<String>q=new ArrayDeque<>();Map<String,Integer>d=new HashMap<>();q.add(beginWord);d.put(beginWord,1);while(!q.isEmpty()){String s=q.remove();if(s.equals(endWord))return d.get(s);char[]a=s.toCharArray();for(int i=0;i<a.length;i++){char old=a[i];for(char c='a';c<='z';c++){a[i]=c;String z=new String(a);if(w.contains(z)&&!d.containsKey(z)){d.put(z,d.get(s)+1);q.add(z);}}a[i]=old;}}return 0;",
125: "List<List<int[]>>g=new ArrayList<>();for(int i=0;i<=n;i++)g.add(new ArrayList<>());for(List<Integer>t:times)g.get(t.get(0)).add(new int[]{t.get(1),t.get(2)});int[]d=new int[n+1];Arrays.fill(d,Integer.MAX_VALUE);d[k]=0;PriorityQueue<int[]>q=new PriorityQueue<>((a,b)->Integer.compare(a[0],b[0]));q.add(new int[]{0,k});while(!q.isEmpty()){int[]p=q.poll();if(p[0]!=d[p[1]])continue;for(int[]e:g.get(p[1]))if(p[0]+e[1]<d[e[0]]){d[e[0]]=p[0]+e[1];q.add(new int[]{d[e[0]],e[0]});}}int ans=0;for(int i=1;i<=n;i++){if(d[i]==Integer.MAX_VALUE)return -1;ans=Math.max(ans,d[i]);}return ans;",
126: "int n=points.size();if(n<2)return 0;int[]d=new int[n];boolean[]u=new boolean[n];Arrays.fill(d,Integer.MAX_VALUE);d[0]=0;int ans=0;for(int z=0;z<n;z++){int x=-1;for(int i=0;i<n;i++)if(!u[i]&&(x<0||d[i]<d[x]))x=i;u[x]=true;ans+=d[x];for(int j=0;j<n;j++)if(!u[j])d[j]=Math.min(d[j],Math.abs(points.get(x).get(0)-points.get(j).get(0))+Math.abs(points.get(x).get(1)-points.get(j).get(1)));}return ans;",
127: "int[]d=new int[n];Arrays.fill(d,Integer.MAX_VALUE);d[src]=0;for(int z=0;z<=k;z++){int[]nd=d.clone();for(List<Integer>f:flights)if(d[f.get(0)]!=Integer.MAX_VALUE&&d[f.get(0)]+f.get(2)<nd[f.get(1)])nd[f.get(1)]=d[f.get(0)]+f.get(2);d=nd;}return d[dst]==Integer.MAX_VALUE?-1:d[dst];",
128: "int n=grid.size();int[][]d=new int[n][n];for(int[]r:d)Arrays.fill(r,Integer.MAX_VALUE);d[0][0]=grid.get(0).get(0);PriorityQueue<int[]>q=new PriorityQueue<>((a,b)->Integer.compare(a[0],b[0]));q.add(new int[]{d[0][0],0,0});while(!q.isEmpty()){int[]p=q.poll();int t=p[0],r=p[1],c=p[2];if(t!=d[r][c])continue;if(r==n-1&&c==n-1)return t;int[][]ds={{1,0},{-1,0},{0,1},{0,-1}};for(int[]v:ds){int x=r+v[0],y=c+v[1];if(x>=0&&x<n&&y>=0&&y<n){int z=Math.max(t,grid.get(x).get(y));if(z<d[x][y]){d[x][y]=z;q.add(new int[]{z,x,y});}}}}return -1;",
129: "Map<String,PriorityQueue<String>>g=new HashMap<>();for(List<String>t:tickets)g.computeIfAbsent(t.get(0),x->new PriorityQueue<>()).add(t.get(1));ArrayDeque<String>st=new ArrayDeque<>();List<String>out=new ArrayList<>();st.push(\"JFK\");while(!st.isEmpty()){String u=st.peek();if(g.containsKey(u)&&!g.get(u).isEmpty())st.push(g.get(u).poll());else out.add(st.pop());}Collections.reverse(out);return out;"
},
"c":{
120: "CharMatrix out=board;int m=board.size,n=m?board.data[0].size:0,cap=m*n;int*q=calloc((size_t)(cap?cap:1),sizeof(int));int h=0,t=0;for(int r=0;r<m;r++)for(int c=0;c<n;c++)if((r==0||r==m-1||c==0||c==n-1)&&board.data[r].data[c]=='O'){board.data[r].data[c]='#';q[t++]=r*n+c;}int dr[4]={1,-1,0,0},dc[4]={0,0,1,-1};while(h<t){int v=q[h++],r=v/n,c=v%n;for(int k=0;k<4;k++){int x=r+dr[k],y=c+dc[k];if(x>=0&&x<m&&y>=0&&y<n&&board.data[x].data[y]=='O'){board.data[x].data[y]='#';q[t++]=x*n+y;}}}for(int r=0;r<m;r++)for(int c=0;c<n;c++){if(board.data[r].data[c]=='O')board.data[r].data[c]='X';else if(board.data[r].data[c]=='#')board.data[r].data[c]='O';}return out;",
121: "int m=grid.size,n=m?grid.data[0].size:0,qr[4096],qc[4096],h=0,t=0,f=0,ans=0;for(int r=0;r<m;r++)for(int c=0;c<n;c++){int v=grid.data[r].data[c];if(v==2){qr[t]=r;qc[t++]=c;}else if(v==1)f++;}while(h<t&&f){int z=t-h;ans++;while(z--){int r=qr[h],c=qc[h++];int dr[4]={1,-1,0,0},dc[4]={0,0,1,-1};for(int k=0;k<4;k++){int x=r+dr[k],y=c+dc[k];if(x>=0&&x<m&&y>=0&&y<n&&grid.data[x].data[y]==1){grid.data[x].data[y]=2;f--;qr[t]=x;qc[t++]=y;}}}}return f?-1:ans;",
122: "int g[128][128]={0},d[128]={0},q[128],h=0,t=0;for(int i=0;i<prerequisites.size;i++){int a=prerequisites.data[i].data[0],b=prerequisites.data[i].data[1];g[b][a]=1;d[a]++;}for(int i=0;i<numCourses;i++)if(!d[i])q[t++]=i;while(h<t){int u=q[h++];for(int v=0;v<numCourses;v++)if(g[u][v]&&--d[v]==0)q[t++]=v;}return t==numCourses;",
123: "int g[128][128]={0},d[128]={0},q[128],h=0,t=0;IntArray out={calloc((size_t)numCourses,sizeof(int)),0};for(int i=0;i<prerequisites.size;i++){int a=prerequisites.data[i].data[0],b=prerequisites.data[i].data[1];g[b][a]=1;d[a]++;}for(int i=0;i<numCourses;i++)if(!d[i])q[t++]=i;while(h<t){int u=q[h++];out.data[out.size++]=u;for(int v=0;v<numCourses;v++)if(g[u][v]&&--d[v]==0)q[t++]=v;}if(out.size!=numCourses)out.size=0;return out;",
124: "char*words[512];int n=wordList.size;for(int i=0;i<n;i++)words[i]=wordList.data[i];int dist[512],q[512],h=0,t=0;for(int i=0;i<n;i++)dist[i]=0;int target=-1;for(int i=0;i<n;i++)if(!strcmp(words[i],endWord))target=i;if(target<0)return 0;char*all[513];all[0]=beginWord;for(int i=0;i<n;i++)all[i+1]=words[i];int ds[513],qq[513],hh=0,tt=0;for(int i=0;i<=n;i++)ds[i]=0;ds[0]=1;qq[tt++]=0;while(hh<tt){int u=qq[hh++];if(!strcmp(all[u],endWord))return ds[u];for(int v=1;v<=n;v++)if(!ds[v]){int diff=0;for(int j=0;all[u][j]||all[v][j];j++)if(all[u][j]!=all[v][j])diff++;if(diff==1){ds[v]=ds[u]+1;qq[tt++]=v;}}}return 0;",
125: "int g[128][128]={0},d[128],used[128]={0};for(int i=0;i<128;i++)d[i]=INT_MAX;for(int i=0;i<times.size;i++){int u=times.data[i].data[0],v=times.data[i].data[1],w=times.data[i].data[2];if(w<g[u][v]||g[u][v]==0)g[u][v]=w;}d[k]=0;for(int z=0;z<n;z++){int u=-1;for(int i=1;i<=n;i++)if(!used[i]&&(u<0||d[i]<d[u]))u=i;if(u<0||d[u]==INT_MAX)break;used[u]=1;for(int v=1;v<=n;v++)if(g[u][v]&&d[u]+g[u][v]<d[v])d[v]=d[u]+g[u][v];}int ans=0;for(int i=1;i<=n;i++){if(d[i]==INT_MAX)return -1;if(d[i]>ans)ans=d[i];}return ans;",
126: "int n=points.size,d[256],used[256]={0},ans=0;for(int i=0;i<n;i++)d[i]=INT_MAX;d[0]=0;for(int z=0;z<n;z++){int u=-1;for(int i=0;i<n;i++)if(!used[i]&&(u<0||d[i]<d[u]))u=i;used[u]=1;ans+=d[u];for(int v=0;v<n;v++)if(!used[v]){int w=abs(points.data[u].data[0]-points.data[v].data[0])+abs(points.data[u].data[1]-points.data[v].data[1]);if(w<d[v])d[v]=w;}}return ans;",
127: "int d[128];for(int i=0;i<n;i++)d[i]=INT_MAX;d[src]=0;for(int z=0;z<=k;z++){int nd[128];memcpy(nd,d,sizeof(d));for(int i=0;i<flights.size;i++){int u=flights.data[i].data[0],v=flights.data[i].data[1],w=flights.data[i].data[2];if(d[u]!=INT_MAX&&d[u]+w<nd[v])nd[v]=d[u]+w;}memcpy(d,nd,sizeof(d));}return d[dst]==INT_MAX?-1:d[dst];",
128: "int n=grid.size,d[64][64],used[64][64]={0};for(int i=0;i<n;i++)for(int j=0;j<n;j++)d[i][j]=INT_MAX;d[0][0]=grid.data[0].data[0];for(int z=0;z<n*n;z++){int br=-1,bc=-1;for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(!used[i][j]&&(br<0||d[i][j]<d[br][bc]))br=i,bc=j;if(br<0||d[br][bc]==INT_MAX)break;used[br][bc]=1;int dr[4]={1,-1,0,0},dc[4]={0,0,1,-1};for(int k=0;k<4;k++){int x=br+dr[k],y=bc+dc[k];if(x>=0&&x<n&&y>=0&&y<n){int w=d[br][bc]>grid.data[x].data[y]?d[br][bc]:grid.data[x].data[y];if(w<d[x][y])d[x][y]=w;}}}return d[n-1][n-1];",
129: "char*from[256],*to[256],*stack[512],*rev[512];int used[256]={0},top=0,z=0,n=tickets.size;for(int i=0;i<n;i++){from[i]=tickets.data[i].data[0];to[i]=tickets.data[i].data[1];}stack[top++]=\"JFK\";while(top){char*u=stack[top-1];int best=-1;for(int i=0;i<n;i++)if(!used[i]&&!strcmp(from[i],u)&&(best<0||strcmp(to[i],to[best])<0))best=i;if(best>=0){used[best]=1;stack[top++]=to[best];}else rev[z++]=stack[--top];}StringArray out={calloc((size_t)z,sizeof(char*)),z};for(int i=0;i<z;i++)out.data[i]=dupstr(rev[z-1-i]);return out;"
}
}
JAVA_HELPERS={
}
WRONG={
"python":{120:"        return board",121:"        return -1",122:"        return False",123:"        return []",124:"        return 0",125:"        return -1",126:"        return 0",127:"        return -1",128:"        return -1",129:"        return []"},
"cpp":{120:"return board;",121:"return -1;",122:"return false;",123:"return {};",124:"return 0;",125:"return -1;",126:"return 0;",127:"return -1;",128:"return -1;",129:"return {};"},
"java":{120:"return board;",121:"return -1;",122:"return false;",123:"return new int[0];",124:"return 0;",125:"return -1;",126:"return 0;",127:"return -1;",128:"return -1;",129:"return new ArrayList<>();"},
"c":{120:"return board;",121:"return -1;",122:"return 0;",123:"return (IntArray){NULL,0};",124:"return 0;",125:"return -1;",126:"return 0;",127:"return -1;",128:"return -1;",129:"return (StringArray){NULL,0};"}
}
def _candidate_source(language,problem,body):
    source=starter(language,problem)
    if language=="python":
        source=re.sub(r"        # TODO: implement this method\n        [^\n]+",body,source,count=1)
    elif language=="c":
        ret=_split_signature(CPP[problem][0])[0]
        source=re.sub(re.escape(_c_default(ret)),lambda _:body,source,count=1)
        source=source.replace("#include <ctype.h>", "#include <ctype.h>\n#include <limits.h>\nstatic char *dupstr(const char *s);",1)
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
        [(x["input"],x["output"]) for x in BANK[problem]],visible_count=(len(BANK[problem]) if problem==129 else 0),submit_mode=True)
    if cap.status!=200: raise AssertionError((language,problem,cap.status,cap.payload))
    return cap.payload
class ReferenceCandidateBatch13Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing=[x for x in ("gcc","g++","javac","java") if not shutil.which(x)]
        if missing: raise unittest.SkipTest("Missing required toolchains: "+", ".join(missing))
    def test_correct_candidates_accepted_for_120_through_129(self):
        for p in range(120,130):
            self.assertTrue(BANK[p],f"missing fixtures for {p}")
            for lang in LANGUAGES:
                with self.subTest(problem=p,language=lang):
                    result=_execute(lang,p,_candidate_source(lang,p,CORRECT[lang][p]))
                    self.assertEqual(result["verdict"],"Accepted",result)
                    self.assertEqual(result["passed"],result["total"])
                    self.assertEqual(result["total"],len(BANK[p]))
    def test_wrong_candidates_rejected_for_120_through_129(self):
        for p in range(120,130):
            for lang in LANGUAGES:
                with self.subTest(problem=p,language=lang):
                    result=_execute(lang,p,_candidate_source(lang,p,WRONG[lang][p]))
                    self.assertEqual(result["verdict"],"Wrong Answer",result)
                    self.assertLess(result["passed"],result["total"])
if __name__=="__main__": unittest.main()
