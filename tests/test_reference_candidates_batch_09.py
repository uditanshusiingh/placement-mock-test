"""Independent four-language reference candidates for Advanced Coding 80-89."""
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
80: "vector<int> r(n+1); for(int i=1;i<=n;i++) r[i]=r[i>>1]+(i&1); return r;",
81: "unsigned int x=(unsigned int)a,y=(unsigned int)b;while(y){unsigned int c=(x&y)<<1;x^=y;y=c;}return (int)x;",
82: "function<TreeNode*(TreeNode*)> f=[&](TreeNode*x)->TreeNode*{if(!x)return nullptr;swap(x->left,x->right);f(x->left);f(x->right);return x;};return f(root);",
83: "function<int(TreeNode*)> f=[&](TreeNode*x){return x?1+max(f(x->left),f(x->right)):0;};return f(root);",
84: "int ans=0;function<int(TreeNode*)> f=[&](TreeNode*x){if(!x)return 0;int l=f(x->left),r=f(x->right);ans=max(ans,l+r);return 1+max(l,r);};f(root);return ans;",
85: "function<int(TreeNode*)> f=[&](TreeNode*x){if(!x)return 0;int l=f(x->left);if(l<0)return -1;int r=f(x->right);if(r<0||abs(l-r)>1)return -1;return 1+max(l,r);};return f(root)>=0;",
86: "function<bool(TreeNode*,TreeNode*)> f=[&](TreeNode*a,TreeNode*b){if(!a||!b)return a==b;return a->val==b->val&&f(a->left,b->left)&&f(a->right,b->right);};return f(p,q);",
87: "function<bool(TreeNode*,TreeNode*)> same=[&](TreeNode*a,TreeNode*b){if(!a||!b)return a==b;return a->val==b->val&&same(a->left,b->left)&&same(a->right,b->right);};function<bool(TreeNode*)> find=[&](TreeNode*x){return x&&(same(x,subRoot)||find(x->left)||find(x->right));};return find(root);",
88: "while(root&&root->val!=p->val&&root->val!=q->val){if(p->val<root->val&&q->val<root->val)root=root->left;else if(p->val>root->val&&q->val>root->val)root=root->right;else break;}return root;",
89: "vector<vector<int>> out;if(!root)return out;queue<TreeNode*>q;q.push(root);while(!q.empty()){int z=q.size();vector<int>row;while(z--){auto*x=q.front();q.pop();row.push_back(x->val);if(x->left)q.push(x->left);if(x->right)q.push(x->right);}out.push_back(row);}return out;"
},
"python": {
80: "        r=[0]*(n+1)\n        for i in range(1,n+1): r[i]=r[i>>1]+(i&1)\n        return r",
81: "        mask=0xffffffff\n        while b:\n            a,b=(a^b)&mask,((a&b)<<1)&mask\n        return a if a<0x80000000 else a-(1<<32)",
82: "        if root:\n            root.left,root.right=root.right,root.left\n            self.invertTree(root.left); self.invertTree(root.right)\n        return root",
83: "        if not root: return 0\n        return 1+max(self.maxDepth(root.left),self.maxDepth(root.right))",
84: "        self._diameter=0\n        def height(node):\n            if not node: return 0\n            l=height(node.left); r=height(node.right)\n            self._diameter=max(self._diameter,l+r)\n            return 1+max(l,r)\n        height(root)\n        return self._diameter",
85: "        def height(node):\n            if not node: return 0\n            l=height(node.left)\n            if l<0: return -1\n            r=height(node.right)\n            if r<0 or abs(l-r)>1: return -1\n            return 1+max(l,r)\n        return height(root)>=0",
86: "        if not p or not q: return p is q\n        return p.val==q.val and self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)",
87: "        if not subRoot: return True\n        def same(a,b):\n            if not a or not b: return a is b\n            return a.val==b.val and same(a.left,b.left) and same(a.right,b.right)\n        def find(node):\n            return bool(node) and (same(node,subRoot) or find(node.left) or find(node.right))\n        return find(root)",
87: "        if not subRoot: return True\n        if not root: return False\n        def same(a,b):\n            if not a or not b: return a is b\n            return a.val==b.val and same(a.left,b.left) and same(a.right,b.right)\n        return same(root,subRoot) or self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)",
88: "        while root and root.val!=p.val and root.val!=q.val:\n            if p.val<root.val and q.val<root.val: root=root.left\n            elif p.val>root.val and q.val>root.val: root=root.right\n            else: break\n        return root",
89: "        if not root: return []\n        q=[root]; out=[]\n        while q:\n            row=[]\n            for _ in range(len(q)):\n                node=q.pop(0); row.append(node.val)\n                if node.left: q.append(node.left)\n                if node.right: q.append(node.right)\n            out.append(row)\n        return out"
},
"java": {
80: "int[] r=new int[n+1];for(int i=1;i<=n;i++)r[i]=r[i>>1]+(i&1);return r;",
81: "while(b!=0){int c=(a&b)<<1;a^=b;b=c;}return a;",
82: "if(root==null)return null;Queue<TreeNode>q=new LinkedList<>();q.add(root);while(!q.isEmpty()){TreeNode x=q.remove();TreeNode t=x.left;x.left=x.right;x.right=t;if(x.left!=null)q.add(x.left);if(x.right!=null)q.add(x.right);}return root;",
83: "if(root==null)return 0;Queue<TreeNode>q=new LinkedList<>();q.add(root);int depth=0;while(!q.isEmpty()){int z=q.size();depth++;while(z-->0){TreeNode x=q.remove();if(x.left!=null)q.add(x.left);if(x.right!=null)q.add(x.right);}}return depth;",
84: "if(root==null)return 0;Map<TreeNode,Integer>h=new IdentityHashMap<>();Deque<Object[]>st=new ArrayDeque<>();st.push(new Object[]{root,false});int ans=0;while(!st.isEmpty()){Object[]e=st.pop();TreeNode x=(TreeNode)e[0];if(!(Boolean)e[1]){st.push(new Object[]{x,true});if(x.right!=null)st.push(new Object[]{x.right,false});if(x.left!=null)st.push(new Object[]{x.left,false});}else{int l=h.getOrDefault(x.left,0),r=h.getOrDefault(x.right,0);ans=Math.max(ans,l+r);h.put(x,1+Math.max(l,r));}}return ans;",
85: "if(root==null)return true;Map<TreeNode,Integer>h=new IdentityHashMap<>();Deque<Object[]>st=new ArrayDeque<>();st.push(new Object[]{root,false});while(!st.isEmpty()){Object[]e=st.pop();TreeNode x=(TreeNode)e[0];if(!(Boolean)e[1]){st.push(new Object[]{x,true});if(x.right!=null)st.push(new Object[]{x.right,false});if(x.left!=null)st.push(new Object[]{x.left,false});}else{int l=h.getOrDefault(x.left,0),r=h.getOrDefault(x.right,0);if(Math.abs(l-r)>1)return false;h.put(x,1+Math.max(l,r));}}return true;",
86: "if(p==null||q==null)return p==q;Queue<TreeNode[]>st=new LinkedList<>();st.add(new TreeNode[]{p,q});while(!st.isEmpty()){TreeNode[]e=st.remove();TreeNode x=e[0],y=e[1];if(x==null||y==null){if(x!=y)return false;continue;}if(x.val!=y.val)return false;st.add(new TreeNode[]{x.left,y.left});st.add(new TreeNode[]{x.right,y.right});}return true;",
87: "if(subRoot==null)return true;if(root==null)return false;Deque<TreeNode>todo=new ArrayDeque<>();todo.push(root);while(!todo.isEmpty()){TreeNode x=todo.pop();if(x.val==subRoot.val){Queue<TreeNode[]>pairs=new LinkedList<>();pairs.add(new TreeNode[]{x,subRoot});boolean ok=true;while(!pairs.isEmpty()&&ok){TreeNode[]e=pairs.remove();TreeNode a=e[0],b=e[1];if(a==null||b==null){if(a!=b)ok=false;continue;}if(a.val!=b.val){ok=false;break;}pairs.add(new TreeNode[]{a.left,b.left});pairs.add(new TreeNode[]{a.right,b.right});}if(ok)return true;}if(x.left!=null)todo.push(x.left);if(x.right!=null)todo.push(x.right);}return false;",
88: "while(root!=null&&root.val!=p.val&&root.val!=q.val){if(p.val<root.val&&q.val<root.val)root=root.left;else if(p.val>root.val&&q.val>root.val)root=root.right;else break;}return root;",
89: "List<List<Integer>>out=new ArrayList<>();if(root==null)return out;Queue<TreeNode>q=new LinkedList<>();q.add(root);while(!q.isEmpty()){int z=q.size();List<Integer>row=new ArrayList<>();while(z-->0){TreeNode x=q.remove();row.add(x.val);if(x.left!=null)q.add(x.left);if(x.right!=null)q.add(x.right);}out.add(row);}return out;"
},
"c": {
80: "int *a=calloc((size_t)n+1,sizeof(int));for(int i=1;i<=n;i++)a[i]=a[i>>1]+(i&1);return (IntArray){a,n+1};",
81: "unsigned int x=(unsigned int)a,y=(unsigned int)b;while(y){unsigned int c=(x&y)<<1;x^=y;y=c;}return (int)x;",
82: "if(!root)return NULL;TreeNode**q=calloc(200000,sizeof(TreeNode*));int h=0,t=0;q[t++]=root;while(h<t){TreeNode*x=q[h++],*z=x->left;x->left=x->right;x->right=z;if(x->left)q[t++]=x->left;if(x->right)q[t++]=x->right;}return root;",
83: "if(!root)return 0;TreeNode**q=calloc(200000,sizeof(TreeNode*));int h=0,t=0,depth=0;q[t++]=root;while(h<t){int z=t-h;depth++;while(z--){TreeNode*x=q[h++];if(x->left)q[t++]=x->left;if(x->right)q[t++]=x->right;}}return depth;",
84: "if(!root)return 0;TreeNode**nodes=calloc(200000,sizeof(TreeNode*));int*ht=calloc(200000,sizeof(int));int n=0,ans=0;nodes[n++]=root;for(int i=0;i<n;i++){if(nodes[i]->left)nodes[n++]=nodes[i]->left;if(nodes[i]->right)nodes[n++]=nodes[i]->right;}for(int i=n-1;i>=0;i--){int l=0,r=0;for(int j=0;j<n;j++){if(nodes[j]==nodes[i]->left)l=ht[j];if(nodes[j]==nodes[i]->right)r=ht[j];}ht[i]=1+(l>r?l:r);if(l+r>ans)ans=l+r;}return ans;",
85: "if(!root)return 1;TreeNode**nodes=calloc(200000,sizeof(TreeNode*));int*ht=calloc(200000,sizeof(int));int n=0;nodes[n++]=root;for(int i=0;i<n;i++){if(nodes[i]->left)nodes[n++]=nodes[i]->left;if(nodes[i]->right)nodes[n++]=nodes[i]->right;}for(int i=n-1;i>=0;i--){int l=0,r=0;for(int j=0;j<n;j++){if(nodes[j]==nodes[i]->left)l=ht[j];if(nodes[j]==nodes[i]->right)r=ht[j];}if(abs(l-r)>1)return 0;ht[i]=1+(l>r?l:r);}return 1;",
86: "TreeNode**a=calloc(200000,sizeof(TreeNode*)),**b=calloc(200000,sizeof(TreeNode*));int t=0;if(!p||!q)return p==q;a[t]=p;b[t++]=q;while(t){TreeNode*x=a[--t],*y=b[t];if(!x||!y){if(x!=y)return 0;continue;}if(x->val!=y->val)return 0;if(t+2>=200000)return 0;if(x->left||y->left){a[t]=x->left;b[t++]=y->left;}if(x->right||y->right){a[t]=x->right;b[t++]=y->right;}}return 1;",
87: "if(!subRoot)return 1;if(!root)return 0;TreeNode**scan=calloc(200000,sizeof(TreeNode*)),**a=calloc(200000,sizeof(TreeNode*)),**b=calloc(200000,sizeof(TreeNode*));int sh=0,st=0;scan[st++]=root;while(sh<st){TreeNode*x=scan[sh++];int top=0,ok=1;a[top]=x;b[top++]=subRoot;while(top&&ok){TreeNode*u=a[--top],*v=b[top];if(!u||!v){if(u!=v)ok=0;continue;}if(u->val!=v->val){ok=0;break;}if(u->left||v->left){a[top]=u->left;b[top++]=v->left;}if(u->right||v->right){a[top]=u->right;b[top++]=v->right;}}if(ok)return 1;if(x->left)scan[st++]=x->left;if(x->right)scan[st++]=x->right;}return 0;",
88: "while(root&&root->val!=p->val&&root->val!=q->val){if(p->val<root->val&&q->val<root->val)root=root->left;else if(p->val>root->val&&q->val>root->val)root=root->right;else break;}return root;",
89: "if(!root)return (IntMatrix){NULL,0};TreeNode**q=calloc(200000,sizeof(TreeNode*));IntArray*rows=calloc(200000,sizeof(IntArray));int h=0,t=0,levels=0;q[t++]=root;while(h<t){int z=t-h;rows[levels].data=calloc((size_t)z,sizeof(int));rows[levels].size=z;for(int i=0;i<z;i++){TreeNode*x=q[h++];rows[levels].data[i]=x->val;if(x->left)q[t++]=x->left;if(x->right)q[t++]=x->right;}levels++;}return (IntMatrix){rows,levels};"
}
}

WRONG = {
"cpp": {80:"return {};",81:"return 0;",82:"return root;",83:"return 0;",84:"return 0;",85:"return true;",86:"return true;",87:"return false;",88:"return root;",89:"return {};"},
"python": {80:"        return []",81:"        return 0",82:"        return root",83:"        return 0",84:"        return 0",85:"        return True",86:"        return True",87:"        return False",88:"        return root",89:"        return []"},
"java": {80:"return new int[0];",81:"return 0;",82:"return root;",83:"return 0;",84:"return 0;",85:"return true;",86:"return true;",87:"return false;",88:"return root;",89:"return new ArrayList<>();"},
"c": {80:"return (IntArray){NULL,0};",81:"return 0;",82:"return root;",83:"return 0;",84:"return 0;",85:"return 1;",86:"return 1;",87:"return 0;",88:"return root;",89:"return (IntMatrix){NULL,0};"}
}

def _candidate_source(language, problem, body):
    source = starter(language, problem)
    if language == "python":
        source = re.sub(r"        # TODO: implement this method\n        [^\n]+", body, source, count=1)
    elif language == "c":
        import advanced_function_runner as afr
        ret = _split_signature(afr.CPP[problem][0])[0]
        source = re.sub(re.escape(_c_default(ret)), lambda _: body, source, count=1)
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

class ReferenceCandidateBatch09Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing = [name for name in ("gcc", "g++", "javac", "java") if not shutil.which(name)]
        if missing:
            raise unittest.SkipTest("Missing required language toolchains: " + ", ".join(missing))

    def test_correct_candidates_accepted_for_problems_80_through_89(self):
        for problem in range(80, 90):
            self.assertTrue(BANK[problem], f"missing fixtures for {problem}")
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, CORRECT[language][problem]))
                    self.assertEqual(result["verdict"], "Accepted", result)
                    self.assertEqual(result["passed"], result["total"])
                    self.assertEqual(result["total"], len(BANK[problem]))

    def test_wrong_candidates_rejected_for_problems_80_through_89(self):
        for problem in range(80, 90):
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, WRONG[language][problem]))
                    self.assertEqual(result["verdict"], "Wrong Answer", result)
                    self.assertLess(result["passed"], result["total"])

if __name__ == "__main__":
    unittest.main()
