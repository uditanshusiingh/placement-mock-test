"""Independent four-language reference candidates for Advanced Coding 90-99."""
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
"cpp": {
90: "vector<int> out;if(!root)return out;queue<TreeNode*>q;q.push(root);while(!q.empty()){int z=q.size();for(int i=0;i<z;i++){TreeNode*x=q.front();q.pop();if(i==z-1)out.push_back(x->val);if(x->left)q.push(x->left);if(x->right)q.push(x->right);}}return out;",
91: "if(!root)return 0;int ans=0;vector<pair<TreeNode*,int>>st{{root,root->val}};while(!st.empty()){auto [x,m]=st.back();st.pop_back();if(x->val>=m)ans++;m=max(m,x->val);if(x->left)st.push_back({x->left,m});if(x->right)st.push_back({x->right,m});}return ans;",
92: "vector<tuple<TreeNode*,long long,long long>>st;if(root)st.push_back({root,(-2147483649LL),2147483648LL});while(!st.empty()){auto [x,lo,hi]=st.back();st.pop_back();if(x->val<=lo||x->val>=hi)return false;if(x->left)st.push_back({x->left,lo,x->val});if(x->right)st.push_back({x->right,x->val,hi});}return true;",
93: "vector<TreeNode*>st;TreeNode*x=root;while(x||!st.empty()){while(x){st.push_back(x);x=x->left;}x=st.back();st.pop_back();if(--k==0)return x->val;x=x->right;}return -1;",
94: "if(preorder.empty())return nullptr;TreeNode*root=new TreeNode(preorder[0]);vector<TreeNode*>st{root};int j=0;for(int i=1;i<(int)preorder.size();i++){TreeNode*x=st.back();TreeNode*n=new TreeNode(preorder[i]);if(x->val!=inorder[j]){x->left=n;}else{while(!st.empty()&&st.back()->val==inorder[j]){x=st.back();st.pop_back();j++;}x->right=n;}st.push_back(n);}return root;",
95: "long long best=(-2147483649LL);function<long long(TreeNode*)>f=[&](TreeNode*x)->long long{if(!x)return 0LL;long long l=max(0LL,f(x->left)),r=max(0LL,f(x->right));best=max(best,(long long)x->val+l+r);return (long long)x->val+max(l,r);};f(root);return (int)best;",
96: "vector<string>out;if(!root)return {\"\",\"\"};vector<TreeNode*>q{root};vector<string>tok;for(int i=0;i<(int)q.size();i++){TreeNode*x=q[i];if(!x){tok.push_back(\"null\");continue;}tok.push_back(to_string(x->val));q.push_back(x->left);q.push_back(x->right);}while(!tok.empty()&&tok.back()==\"null\")tok.pop_back();string ser;for(int i=0;i<(int)tok.size();i++){if(i)ser+=\",\";ser+=tok[i];}vector<string>lev;queue<TreeNode*>b;b.push(root);while(!b.empty()){TreeNode*x=b.front();b.pop();lev.push_back(to_string(x->val));if(x->left)b.push(x->left);if(x->right)b.push(x->right);}string order;for(auto&s:lev){if(!order.empty())order+=\" \";order+=s;}out.push_back(ser);out.push_back(order);return out;",
97: "priority_queue<int,vector<int>,greater<int>>h;for(int x:nums){h.push(x);if((int)h.size()>k)h.pop();}vector<int>out;for(int x:additions){h.push(x);if((int)h.size()>k)h.pop();out.push_back((int)h.size()==k?h.top():-1);}return out;",
98: "priority_queue<int>q(stones.begin(),stones.end());while(q.size()>1){int a=q.top();q.pop();int b=q.top();q.pop();if(a!=b)q.push(a-b);}return q.empty()?0:q.top();",
99: "vector<pair<long long,int>>ord;for(int i=0;i<(int)points.size();i++)ord.push_back({1LL*points[i][0]*points[i][0]+1LL*points[i][1]*points[i][1],i});stable_sort(ord.begin(),ord.end(),[](auto&a,auto&b){return a.first<b.first;});vector<vector<int>>out;for(int i=0;i<k&&i<(int)ord.size();i++)out.push_back(points[ord[i].second]);return out;"
},
"python": {
90: "        if not root: return []\n        q=[root]; out=[]\n        while q:\n            level=[]\n            for _ in range(len(q)):\n                node=q.pop(0); level.append(node.val)\n                if node.left: q.append(node.left)\n                if node.right: q.append(node.right)\n            out.append(level[-1])\n        return out",
91: "        if not root: return 0\n        ans=0; stack=[(root,root.val)]\n        while stack:\n            node,high=stack.pop()\n            if node.val>=high: ans+=1\n            high=max(high,node.val)\n            if node.left: stack.append((node.left,high))\n            if node.right: stack.append((node.right,high))\n        return ans",
92: "        stack=[(root,float('-inf'),float('inf'))] if root else []\n        while stack:\n            node,lo,hi=stack.pop()\n            if not lo<node.val<hi: return False\n            if node.left: stack.append((node.left,lo,node.val))\n            if node.right: stack.append((node.right,node.val,hi))\n        return True",
93: "        stack=[]; node=root\n        while node or stack:\n            while node: stack.append(node); node=node.left\n            node=stack.pop(); k-=1\n            if k==0: return node.val\n            node=node.right\n        return -1",
94: "        if not preorder: return None\n        root=TreeNode(preorder[0]); stack=[root]; j=0\n        for value in preorder[1:]:\n            node=stack[-1]; child=TreeNode(value)\n            if node.val!=inorder[j]: node.left=child\n            else:\n                while stack and stack[-1].val==inorder[j]: node=stack.pop(); j+=1\n                node.right=child\n            stack.append(child)\n        return root",
95: "        if not root: return 0\n        best=[-10**30]; stack=[(root,False)]; gain={}\n        while stack:\n            node,seen=stack.pop()\n            if not seen:\n                stack.append((node,True))\n                if node.right: stack.append((node.right,False))\n                if node.left: stack.append((node.left,False))\n            else:\n                left=max(0,gain.get(node.left,0)); right=max(0,gain.get(node.right,0))\n                best[0]=max(best[0],node.val+left+right); gain[node]=node.val+max(left,right)\n        return best[0]",
96: "        if not root: return ['', '']\n        q=[root]; tokens=[]\n        for node in q:\n            if node is None: tokens.append('null'); continue\n            tokens.append(str(node.val)); q.extend([node.left,node.right])\n        while tokens and tokens[-1]=='null': tokens.pop()\n        serial=','.join(tokens); q=[root]; level=[]\n        while q:\n            node=q.pop(0); level.append(str(node.val))\n            if node.left: q.append(node.left)\n            if node.right: q.append(node.right)\n        return [serial,' '.join(level)]",
97: "        import heapq\n        heap=[]\n        for value in nums:\n            heapq.heappush(heap,value)\n            if len(heap)>k: heapq.heappop(heap)\n        out=[]\n        for value in additions:\n            heapq.heappush(heap,value)\n            if len(heap)>k: heapq.heappop(heap)\n            out.append(heap[0] if len(heap)==k else -1)\n        return out",
98: "        import heapq\n        heap=[-x for x in stones]; heapq.heapify(heap)\n        while len(heap)>1:\n            a=-heapq.heappop(heap); b=-heapq.heappop(heap)\n            if a!=b: heapq.heappush(heap,-(a-b))\n        return -heap[0] if heap else 0",
99: "        return [p for _,p in sorted(enumerate(points),key=lambda e:e[1][0]**2+e[1][1]**2)[:k]]"
},
"java": {
90: "if(root==null)return new int[0];List<Integer>out=new ArrayList<>();Queue<TreeNode>q=new LinkedList<>();q.add(root);while(!q.isEmpty()){int z=q.size();for(int i=0;i<z;i++){TreeNode x=q.remove();if(i==z-1)out.add(x.val);if(x.left!=null)q.add(x.left);if(x.right!=null)q.add(x.right);}}int[]r=new int[out.size()];for(int i=0;i<r.length;i++)r[i]=out.get(i);return r;",
91: "if(root==null)return 0;int ans=0;Deque<TreeNode[]>nodes=new ArrayDeque<>();Deque<Integer>mx=new ArrayDeque<>();nodes.push(new TreeNode[]{root});mx.push(root.val);while(!nodes.isEmpty()){TreeNode x=nodes.pop()[0];int high=mx.pop();if(x.val>=high)ans++;high=Math.max(high,x.val);if(x.left!=null){nodes.push(new TreeNode[]{x.left});mx.push(high);}if(x.right!=null){nodes.push(new TreeNode[]{x.right});mx.push(high);}}return ans;",
92: "Deque<Object[]>st=new ArrayDeque<>();if(root!=null)st.push(new Object[]{root,Long.MIN_VALUE,Long.MAX_VALUE});while(!st.isEmpty()){Object[]e=st.pop();TreeNode x=(TreeNode)e[0];long lo=(Long)e[1],hi=(Long)e[2];if(x.val<=lo||x.val>=hi)return false;if(x.left!=null)st.push(new Object[]{x.left,lo,(long)x.val});if(x.right!=null)st.push(new Object[]{x.right,(long)x.val,hi});}return true;",
93: "Deque<TreeNode>st=new ArrayDeque<>();TreeNode x=root;while(x!=null||!st.isEmpty()){while(x!=null){st.push(x);x=x.left;}x=st.pop();if(--k==0)return x.val;x=x.right;}return -1;",
94: "if(preorder.length==0)return null;TreeNode root=new TreeNode(preorder[0]);Deque<TreeNode>st=new ArrayDeque<>();st.push(root);int j=0;for(int i=1;i<preorder.length;i++){TreeNode x=st.peek(),n=new TreeNode(preorder[i]);if(x.val!=inorder[j])x.left=n;else{while(!st.isEmpty()&&st.peek().val==inorder[j]){x=st.pop();j++;}x.right=n;}st.push(n);}return root;",
95: "if(root==null)return 0;Map<TreeNode,Integer>gain=new IdentityHashMap<>();Deque<Object[]>st=new ArrayDeque<>();st.push(new Object[]{root,false});int best=Integer.MIN_VALUE;while(!st.isEmpty()){Object[]e=st.pop();TreeNode x=(TreeNode)e[0];if(!(Boolean)e[1]){st.push(new Object[]{x,true});if(x.right!=null)st.push(new Object[]{x.right,false});if(x.left!=null)st.push(new Object[]{x.left,false});}else{int l=Math.max(0,gain.getOrDefault(x.left,0)),r=Math.max(0,gain.getOrDefault(x.right,0));best=Math.max(best,x.val+l+r);gain.put(x,x.val+Math.max(l,r));}}return best;",
96: "if(root==null)return Arrays.asList(\"\",\"\");List<String>tokens=new ArrayList<>();Queue<TreeNode>q=new LinkedList<>();q.add(root);while(!q.isEmpty()){TreeNode x=q.remove();if(x==null){tokens.add(\"null\");continue;}tokens.add(String.valueOf(x.val));q.add(x.left);q.add(x.right);}while(!tokens.isEmpty()&&tokens.get(tokens.size()-1).equals(\"null\"))tokens.remove(tokens.size()-1);String serial=String.join(\",\",tokens);List<String>level=new ArrayList<>();Queue<TreeNode>b=new LinkedList<>();b.add(root);while(!b.isEmpty()){TreeNode x=b.remove();level.add(String.valueOf(x.val));if(x.left!=null)b.add(x.left);if(x.right!=null)b.add(x.right);}return Arrays.asList(serial,String.join(\" \",level));",
97: "PriorityQueue<Integer>h=new PriorityQueue<>();for(int x:nums){h.add(x);if(h.size()>k)h.poll();}int[]out=new int[additions.length];for(int i=0;i<additions.length;i++){h.add(additions[i]);if(h.size()>k)h.poll();out[i]=h.size()==k?h.peek():-1;}return out;",
98: "PriorityQueue<Integer>h=new PriorityQueue<>(Collections.reverseOrder());for(int x:stones)h.add(x);while(h.size()>1){int a=h.poll(),b=h.poll();if(a!=b)h.add(a-b);}return h.isEmpty()?0:h.poll();",
99: "List<Integer>idx=new ArrayList<>();for(int i=0;i<points.size();i++)idx.add(i);idx.sort((a,b)->Long.compare((long)points.get(a).get(0)*points.get(a).get(0)+(long)points.get(a).get(1)*points.get(a).get(1),(long)points.get(b).get(0)*points.get(b).get(0)+(long)points.get(b).get(1)*points.get(b).get(1)));List<List<Integer>>out=new ArrayList<>();for(int i=0;i<k&&i<idx.size();i++)out.add(points.get(idx.get(i)));return out;"
},
"c": {
90: "IntArray out={calloc(200000,sizeof(int)),0};if(!root)return out;TreeNode**q=calloc(200000,sizeof(TreeNode*));int h=0,t=0;q[t++]=root;while(h<t){int z=t-h;for(int i=0;i<z;i++){TreeNode*x=q[h++];if(i==z-1)out.data[out.size++]=x->val;if(x->left)q[t++]=x->left;if(x->right)q[t++]=x->right;}}return out;",
91: "if(!root)return 0;TreeNode**q=calloc(200000,sizeof(TreeNode*));int*mx=calloc(200000,sizeof(int));int h=0,t=0,ans=0;q[t]=root;mx[t++]=root->val;while(h<t){TreeNode*x=q[h];int high=mx[h++];if(x->val>=high)ans++;int next=high>x->val?high:x->val;if(x->left){q[t]=x->left;mx[t++]=next;}if(x->right){q[t]=x->right;mx[t++]=next;}}return ans;",
92: "TreeNode**q=calloc(200000,sizeof(TreeNode*));long long*lo=calloc(200000,sizeof(long long)),*hi=calloc(200000,sizeof(long long));int h=0,t=0;if(root){q[t]=root;lo[t]=LLONG_MIN;hi[t++]=LLONG_MAX;}while(h<t){TreeNode*x=q[h];long long a=lo[h],b=hi[h++];if(x->val<=a||x->val>=b)return 0;if(x->left){q[t]=x->left;lo[t]=a;hi[t++]=x->val;}if(x->right){q[t]=x->right;lo[t]=x->val;hi[t++]=b;}}return 1;",
91: "if(!root)return 0;TreeNode**q=calloc(200000,sizeof(TreeNode*));int*mx=calloc(200000,sizeof(int));int h=0,t=0,ans=0;q[t]=root;mx[t++]=root->val;while(h<t){TreeNode*x=q[h];int high=mx[h++];if(x->val>=high)ans++;if(x->left){q[t]=x->left;mx[t++]=high>x->val?high:x->val;}if(x->right){q[t]=x->right;mx[t++]=high>x->val?high:x->val;}}return ans;",
92: "TreeNode**q=calloc(200000,sizeof(TreeNode*));long long*lo=calloc(200000,sizeof(long long)),*hi=calloc(200000,sizeof(long long));int h=0,t=0;if(root){q[t]=root;lo[t]=(-2147483649LL);hi[t++]=2147483648LL;}while(h<t){TreeNode*x=q[h];long long a=lo[h],b=hi[h++];if(x->val<=a||x->val>=b)return 0;if(x->left){q[t]=x->left;lo[t]=a;hi[t++]=x->val;}if(x->right){q[t]=x->right;lo[t]=x->val;hi[t++]=b;}}return 1;",
93: "TreeNode**st=calloc(200000,sizeof(TreeNode*));int top=0;TreeNode*x=root;while(x||top){while(x){st[top++]=x;x=x->left;}x=st[--top];if(--k==0)return x->val;x=x->right;}return -1;",
94: "if(preorder.size<=0)return NULL;TreeNode*root=calloc(1,sizeof(TreeNode));root->val=preorder.data[0];TreeNode**st=calloc(200000,sizeof(TreeNode*));int top=0,j=0;st[top++]=root;for(int i=1;i<preorder.size;i++){TreeNode*x=st[top-1],*n=calloc(1,sizeof(TreeNode));n->val=preorder.data[i];if(x->val!=inorder.data[j])x->left=n;else{while(top&&st[top-1]->val==inorder.data[j]){x=st[--top];j++;}x->right=n;}st[top++]=n;}return root;",
95: "int best=-2147483647-1;int gain(TreeNode*x){if(!x)return 0;int l=gain(x->left),r=gain(x->right);if(l<0)l=0;if(r<0)r=0;int v=x->val+l+r;if(v>best)best=v;return x->val+(l>r?l:r);}gain(root);return best;",
96: "StringArray out={calloc(2,sizeof(char*)),0};if(!root){out.data[0]=calloc(1,1);out.data[1]=calloc(1,1);out.size=2;return out;}TreeNode**q=calloc(200000,sizeof(TreeNode*));char**tok=calloc(200000,sizeof(char*));int h=0,t=0,n=0;q[t++]=root;while(h<t){TreeNode*x=q[h++];if(!x){tok[n]=malloc(5);strcpy(tok[n++],\"null\");continue;}char tmp[32];int v=x->val,neg=v<0;if(neg)v=-v;int k=0;do{tmp[k++]=(char)('0'+v%10);v/=10;}while(v);if(neg)tmp[k++]='-';tmp[k]=0;for(int a=0;a<k/2;a++){char c=tmp[a];tmp[a]=tmp[k-1-a];tmp[k-1-a]=c;}tok[n]=malloc((size_t)k+1);strcpy(tok[n++],tmp);q[t++]=x->left;q[t++]=x->right;}while(n&&strcmp(tok[n-1],\"null\")==0)n--;char*ser=calloc(100000,1);for(int i=0;i<n;i++){if(i)strcat(ser,\",\");strcat(ser,tok[i]);}char*lev=calloc(100000,1);h=t=0;q[t++]=root;while(h<t){TreeNode*x=q[h++];char tmp[32];int v=x->val,neg=v<0;if(neg)v=-v;int k=0;do{tmp[k++]=(char)('0'+v%10);v/=10;}while(v);if(neg)tmp[k++]='-';tmp[k]=0;for(int a=0;a<k/2;a++){char c=tmp[a];tmp[a]=tmp[k-1-a];tmp[k-1-a]=c;}if(lev[0])strcat(lev,\" \");strcat(lev,tmp);if(x->left)q[t++]=x->left;if(x->right)q[t++]=x->right;}out.data[0]=ser;out.data[1]=lev;out.size=2;return out;",
97: "IntArray out={calloc((size_t)additions.size,sizeof(int)),0};int*heap=calloc((size_t)(k>0?k:1),sizeof(int));int hn=0;for(int i=0;i<nums.size;i++){int v=nums.data[i];if(hn<k){int p=hn++;heap[p]=v;while(p>0){int par=(p-1)/2;if(heap[par]<=heap[p])break;int z=heap[p];heap[p]=heap[par];heap[par]=z;p=par;}}else if(k>0&&v>heap[0]){heap[0]=v;int p=0;while(1){int l=2*p+1,r=l+1,m=p;if(l<hn&&heap[l]<heap[m])m=l;if(r<hn&&heap[r]<heap[m])m=r;if(m==p)break;int z=heap[p];heap[p]=heap[m];heap[m]=z;p=m;}}}for(int i=0;i<additions.size;i++){int v=additions.data[i];if(hn<k){int p=hn++;heap[p]=v;while(p>0){int par=(p-1)/2;if(heap[par]<=heap[p])break;int z=heap[p];heap[p]=heap[par];heap[par]=z;p=par;}}else if(k>0&&v>heap[0]){heap[0]=v;int p=0;while(1){int l=2*p+1,r=l+1,m=p;if(l<hn&&heap[l]<heap[m])m=l;if(r<hn&&heap[r]<heap[m])m=r;if(m==p)break;int z=heap[p];heap[p]=heap[m];heap[m]=z;p=m;}}out.data[out.size++]=(hn==k&&k>0)?heap[0]:-1;}return out;",
98: "int*heap=calloc((size_t)(stones.size?stones.size:1),sizeof(int));int n=stones.size;for(int i=0;i<n;i++)heap[i]=stones.data[i];for(int i=n/2-1;i>=0;i--){int p=i;while(1){int l=2*p+1,r=l+1,m=p;if(l<n&&heap[l]>heap[m])m=l;if(r<n&&heap[r]>heap[m])m=r;if(m==p)break;int z=heap[p];heap[p]=heap[m];heap[m]=z;p=m;}}while(n>1){int a=heap[0];heap[0]=heap[--n];int p=0;while(1){int l=2*p+1,r=l+1,m=p;if(l<n&&heap[l]>heap[m])m=l;if(r<n&&heap[r]>heap[m])m=r;if(m==p)break;int z=heap[p];heap[p]=heap[m];heap[m]=z;p=m;}int b=heap[0];heap[0]=heap[--n];p=0;while(n>0){int l=2*p+1,r=l+1,m=p;if(l<n&&heap[l]>heap[m])m=l;if(r<n&&heap[r]>heap[m])m=r;if(m==p)break;int z=heap[p];heap[p]=heap[m];heap[m]=z;p=m;}if(a!=b){heap[n]=a-b;n++;p=n-1;while(p>0){int par=(p-1)/2;if(heap[par]>=heap[p])break;int z=heap[p];heap[p]=heap[par];heap[par]=z;p=par;}}}return n?heap[0]:0;",
99: "typedef struct{long long d;int i;}Pair;Pair*a=calloc((size_t)points.size,sizeof(Pair));for(int i=0;i<points.size;i++){long long x=points.data[i].data[0],y=points.data[i].data[1];a[i]=(Pair){x*x+y*y,i};}for(int i=1;i<points.size;i++){Pair v=a[i];int j=i;while(j>0&&(a[j-1].d>v.d||(a[j-1].d==v.d&&a[j-1].i>v.i))){a[j]=a[j-1];j--;}a[j]=v;}IntMatrix out={calloc((size_t)(k>0?k:1),sizeof(IntArray)),0};for(int i=0;i<k&&i<points.size;i++){IntArray row={calloc(2,sizeof(int)),2};row.data[0]=points.data[a[i].i].data[0];row.data[1]=points.data[a[i].i].data[1];out.data[out.size++]=row;}return out;"
}
}

WRONG = {
    "cpp": {
        90: "return {};",
        91: "return 0;",
        92: "return true;",
        93: "return -1;",
        94: "return nullptr;",
        95: "return 0;",
        96: "return {};",
        97: "return {};",
        98: "return 0;",
        99: "return {};"
    },
    "python": {
        90: "        return []",
        91: "        return 0",
        92: "        return True",
        93: "        return -1",
        94: "        return None",
        95: "        return 0",
        96: "        return []",
        97: "        return []",
        98: "        return 0",
        99: "        return []"
    },
    "java": {
        90: "return new int[0];",
        91: "return 0;",
        92: "return true;",
        93: "return -1;",
        94: "return null;",
        95: "return 0;",
        96: "return new ArrayList<>();",
        97: "return new int[0];",
        98: "return 0;",
        99: "return new ArrayList<>();"
    },
    "c": {
        90: "return (IntArray){NULL,0};",
        91: "return 0;",
        92: "return 1;",
        93: "return -1;",
        94: "return NULL;",
        95: "return 0;",
        96: "return (StringArray){NULL,0};",
        97: "return (IntArray){NULL,0};",
        98: "return 0;",
        99: "return (IntMatrix){NULL,0};"
    }
}

def _candidate_source(language, problem, body):
    source = starter(language, problem)
    if language == "python":
        source = re.sub(r"        # TODO: implement this method\n        [^\n]+", body, source, count=1)
    elif language == "c":
        import advanced_function_runner as afr
        ret = _split_signature(afr.CPP[problem][0])[0]
        source = re.sub(re.escape(_c_default(ret)), lambda _: body, source, count=1)
        if problem == 92:
            source = source.replace("#include <ctype.h>", "#include <ctype.h>\n#include <limits.h>", 1)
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

class ReferenceCandidateBatch10Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing = [name for name in ("gcc", "g++", "javac", "java") if not shutil.which(name)]
        if missing:
            raise unittest.SkipTest("Missing required language toolchains: " + ", ".join(missing))

    def test_correct_candidates_accepted_for_problems_90_through_99(self):
        for problem in range(90, 100):
            self.assertTrue(BANK[problem], f"missing fixtures for {problem}")
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, CORRECT[language][problem]))
                    self.assertEqual(result["verdict"], "Accepted", result)
                    self.assertEqual(result["passed"], result["total"])
                    self.assertEqual(result["total"], len(BANK[problem]))

    def test_wrong_candidates_rejected_for_problems_90_through_99(self):
        for problem in range(90, 100):
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, WRONG[language][problem]))
                    self.assertEqual(result["verdict"], "Wrong Answer", result)
                    self.assertLess(result["passed"], result["total"])

if __name__ == "__main__":
    unittest.main()
