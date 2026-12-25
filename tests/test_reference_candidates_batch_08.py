"""Independent four-language reference candidates for Advanced Coding 70-79."""
import json
import shutil
import unittest
from pathlib import Path
import re

from advanced_function_runner import starter, wrap_source, _c_default, _split_signature
from runner import Handler

ROOT = Path(__file__).resolve().parents[1]
BANK = json.loads((ROOT / "advanced_hidden_cases.json").read_text(encoding="utf-8"))
LANGUAGES = ("c", "cpp", "java", "python")

CORRECT = {
"cpp": {
70: "ListNode *slow=head,*fast=head;while(fast&&fast->next){slow=slow->next;fast=fast->next->next;if(slow==fast)return true;}return false;",
71: "if(!head||!head->next)return;ListNode *slow=head,*fast=head;while(fast->next&&fast->next->next){slow=slow->next;fast=fast->next->next;}ListNode *cur=slow->next;slow->next=nullptr;ListNode *prev=nullptr;while(cur){ListNode*n=cur->next;cur->next=prev;prev=cur;cur=n;}ListNode*a=head,*b=prev;while(b){ListNode*an=a->next,*bn=b->next;a->next=b;b->next=an;a=an;b=bn;}",
72: "ListNode d(0);d.next=head;ListNode*f=&d,*s=&d;for(int i=0;i<n&&f;i++)f=f->next;if(!f)return head;while(f->next){f=f->next;s=s->next;}ListNode*x=s->next;if(x)s->next=x->next;return d.next;",
73: "if(!head)return nullptr;unordered_map<RandomNode*,RandomNode*>mp;for(RandomNode*p=head;p;p=p->next)mp[p]=new RandomNode(p->val);for(RandomNode*p=head;p;p=p->next){mp[p]->next=p->next?mp[p->next]:nullptr;mp[p]->random=p->random?mp[p->random]:nullptr;}return mp[head];",
74: "ListNode d(0),*t=&d;int carry=0;while(l1||l2||carry){int z=carry+(l1?l1->val:0)+(l2?l2->val:0);carry=z/10;t->next=new ListNode(z%10);t=t->next;if(l1)l1=l1->next;if(l2)l2=l2->next;}return d.next;",
75: "vector<pair<int,int>> cache;vector<int>out;for(auto &o:operations){int op=o[0],k=o[1];auto it=find_if(cache.begin(),cache.end(),[&](auto &p){return p.first==k;});if(op==1){int v=o[2];if(it!=cache.end())cache.erase(it);if(capacity>0){cache.insert(cache.begin(),{k,v});if((int)cache.size()>capacity)cache.pop_back();}}else{if(it==cache.end())out.push_back(-1);else{int v=it->second;cache.erase(it);cache.insert(cache.begin(),{k,v});out.push_back(v);}}}return out;",
76: "struct Cmp{bool operator()(ListNode*a,ListNode*b)const{return a->val>b->val;}};priority_queue<ListNode*,vector<ListNode*>,Cmp>q;for(auto*p:lists)if(p)q.push(p);ListNode d(0),*t=&d;while(!q.empty()){auto*x=q.top();q.pop();if(x->next)q.push(x->next);t->next=x;t=x;}t->next=nullptr;return d.next;",
77: "if(k<=1||!head)return head;ListNode d(0);d.next=head;ListNode*before=&d;while(true){ListNode*end=before;for(int i=0;i<k&&end;i++)end=end->next;if(!end)break;ListNode*cur=before->next,*after=end->next,*prev=after;while(cur!=after){ListNode*n=cur->next;cur->next=prev;prev=cur;cur=n;}ListNode*old=before->next;before->next=end;before=old;}return d.next;",
77: "if(k<=1||!head)return head;ListNode d(0);d.next=head;ListNode*before=&d;while(true){ListNode*end=before;for(int i=0;i<k&&end;i++)end=end->next;if(!end)break;ListNode*cur=before->next,*groupNext=end->next,*prev=groupNext;while(cur!=groupNext){ListNode*n=cur->next;cur->next=prev;prev=cur;cur=n;}ListNode*old=before->next;before->next=end;before=old;}return d.next;",
78: "int x=0;for(int v:nums)x^=v;return x;",
79: "int c=0;while(n){c+=n&1u;n>>=1;}return c;"
},
"python": {
70: "        slow = fast = head\n        while fast and fast.next:\n            slow = slow.next; fast = fast.next.next\n            if slow is fast: return True\n        return False",
71: "        if not head or not head.next: return\n        slow = fast = head\n        while fast.next and fast.next.next: slow=slow.next; fast=fast.next.next\n        cur=slow.next; slow.next=None; prev=None\n        while cur:\n            nxt=cur.next; cur.next=prev; prev=cur; cur=nxt\n        a,b=head,prev\n        while b:\n            an,bn=a.next,b.next; a.next=b; b.next=an; a,b=an,bn",
72: "        dummy=ListNode(0); dummy.next=head; fast=slow=dummy\n        for _ in range(n):\n            if not fast.next: return head\n            fast=fast.next\n        while fast.next: fast=fast.next; slow=slow.next\n        slow.next=slow.next.next if slow.next else None\n        return dummy.next",
73: "        if not head: return None\n        mp={}; cur=head\n        while cur: mp[cur]=RandomNode(cur.val); cur=cur.next\n        cur=head\n        while cur:\n            mp[cur].next=mp.get(cur.next); mp[cur].random=mp.get(cur.random); cur=cur.next\n        return mp[head]",
74: "        dummy=ListNode(0); tail=dummy; carry=0\n        while l1 or l2 or carry:\n            z=carry+(l1.val if l1 else 0)+(l2.val if l2 else 0); carry=z//10\n            tail.next=ListNode(z%10); tail=tail.next\n            l1=l1.next if l1 else None; l2=l2.next if l2 else None\n        return dummy.next",
75: "        cache={}; order=[]; out=[]\n        for op,k,v in operations:\n            if op==1:\n                if k in cache: order.remove(k)\n                if capacity>0:\n                    cache[k]=v; order.insert(0,k)\n                    if len(order)>capacity: del cache[order.pop()]\n            else:\n                if k not in cache: out.append(-1)\n                else: out.append(cache[k]); order.remove(k); order.insert(0,k)\n        return out",
76: "        import heapq\n        heap=[]\n        for i,node in enumerate(lists):\n            if node: heapq.heappush(heap,(node.val,i,node))\n        dummy=ListNode(0); tail=dummy\n        while heap:\n            _,i,node=heapq.heappop(heap); tail.next=node; tail=node\n            if node.next: heapq.heappush(heap,(node.next.val,i,node.next))\n        tail.next=None\n        return dummy.next",
77: "        if k<=1: return head\n        dummy=ListNode(0,head); before=dummy\n        while True:\n            end=before\n            for _ in range(k):\n                end=end.next\n                if not end: return dummy.next\n            cur=before.next; after=end.next; prev=after\n            while cur is not after:\n                nxt=cur.next; cur.next=prev; prev=cur; cur=nxt\n            old=before.next; before.next=end; before=old",
77: "        if k<=1: return head\n        dummy=ListNode(0,head); before=dummy\n        while True:\n            end=before\n            for _ in range(k):\n                end=end.next\n                if not end: return dummy.next\n            cur=before.next; group_next=end.next; prev=group_next\n            while cur is not group_next:\n                nxt=cur.next; cur.next=prev; prev=cur; cur=nxt\n            old=before.next; before.next=end; before=old",
78: "        x=0\n        for v in nums: x ^= v\n        return x",
79: "        return n.bit_count()"
},
"java": {
70: "ListNode slow=head,fast=head;while(fast!=null&&fast.next!=null){slow=slow.next;fast=fast.next.next;if(slow==fast)return true;}return false;",
71: "if(head==null||head.next==null)return;ListNode slow=head,fast=head;while(fast.next!=null&&fast.next.next!=null){slow=slow.next;fast=fast.next.next;}ListNode cur=slow.next;slow.next=null;ListNode prev=null;while(cur!=null){ListNode nx=cur.next;cur.next=prev;prev=cur;cur=nx;}ListNode a=head,b=prev;while(b!=null){ListNode an=a.next,bn=b.next;a.next=b;b.next=an;a=an;b=bn;}",
72: "ListNode d=new ListNode(0);d.next=head;ListNode f=d,s=d;for(int i=0;i<n;i++){if(f.next==null)return head;f=f.next;}while(f.next!=null){f=f.next;s=s.next;}if(s.next!=null)s.next=s.next.next;return d.next;",
73: "if(head==null)return null;IdentityHashMap<RandomNode,RandomNode>m=new IdentityHashMap<>();for(RandomNode p=head;p!=null;p=p.next)m.put(p,new RandomNode(p.val));for(RandomNode p=head;p!=null;p=p.next){m.get(p).next=p.next==null?null:m.get(p.next);m.get(p).random=p.random==null?null:m.get(p.random);}return m.get(head);",
74: "ListNode d=new ListNode(0),t=d;int carry=0;while(l1!=null||l2!=null||carry>0){int z=carry+(l1==null?0:l1.val)+(l2==null?0:l2.val);carry=z/10;t.next=new ListNode(z%10);t=t.next;if(l1!=null)l1=l1.next;if(l2!=null)l2=l2.next;}return d.next;",
75: "Map<Integer,Integer>m=new HashMap<>();List<Integer>order=new ArrayList<>(),out=new ArrayList<>();for(List<Integer>o:operations){int op=o.get(0),k=o.get(1);if(op==1){if(m.containsKey(k))order.remove((Integer)k);if(capacity>0){m.put(k,o.get(2));order.add(0,k);if(order.size()>capacity)m.remove(order.remove(order.size()-1));}}else{if(!m.containsKey(k))out.add(-1);else{out.add(m.get(k));order.remove((Integer)k);order.add(0,k);}}}int[]a=new int[out.size()];for(int i=0;i<a.length;i++)a[i]=out.get(i);return a;",
76: "PriorityQueue<ListNode>q=new PriorityQueue<>((a,b)->Integer.compare(a.val,b.val));for(ListNode p:lists)if(p!=null)q.add(p);ListNode d=new ListNode(0),t=d;while(!q.isEmpty()){ListNode x=q.poll();if(x.next!=null)q.add(x.next);t.next=x;t=x;}t.next=null;return d.next;",
77: "if(k<=1)return head;ListNode d=new ListNode(0);d.next=head;ListNode before=d;while(true){ListNode end=before;for(int i=0;i<k&&end!=null;i++)end=end.next;if(end==null)break;ListNode cur=before.next,after=end.next,prev=after;while(cur!=after){ListNode nx=cur.next;cur.next=prev;prev=cur;cur=nx;}ListNode old=before.next;before.next=end;before=old;}return d.next;",
77: "if(k<=1)return head;ListNode d=new ListNode(0);d.next=head;ListNode before=d;while(true){ListNode end=before;for(int i=0;i<k&&end!=null;i++)end=end.next;if(end==null)break;ListNode cur=before.next,groupNext=end.next,prev=groupNext;while(cur!=groupNext){ListNode nx=cur.next;cur.next=prev;prev=cur;cur=nx;}ListNode old=before.next;before.next=end;before=old;}return d.next;",
78: "int x=0;for(int v:nums)x^=v;return x;",
79: "int x=0;while(n!=0){x+=n&1;n>>>=1;}return x;"
},
"c": {
70: "ListNode*slow=head,*fast=head;while(fast&&fast->next){slow=slow->next;fast=fast->next->next;if(slow==fast)return true;}return false;",
71: "if(!head||!head->next)return;ListNode*slow=head,*fast=head;while(fast->next&&fast->next->next){slow=slow->next;fast=fast->next->next;}ListNode*cur=slow->next;slow->next=NULL;ListNode*prev=NULL;while(cur){ListNode*nx=cur->next;cur->next=prev;prev=cur;cur=nx;}ListNode*a=head,*b=prev;while(b){ListNode*an=a->next,*bn=b->next;a->next=b;b->next=an;a=an;b=bn;}",
72: "ListNode d={0,NULL};d.next=head;ListNode*f=&d,*s=&d;for(int i=0;i<n;i++){if(!f->next)return head;f=f->next;}while(f->next){f=f->next;s=s->next;}if(s->next)s->next=s->next->next;return d.next;",
73: "if(!head)return NULL;RandomNode*old[200005];RandomNode*neo[200005];int n=0;for(RandomNode*p=head;p;p=p->next){old[n]=p;neo[n]=calloc(1,sizeof(RandomNode));neo[n++]->val=p->val;}for(int i=0;i<n;i++){neo[i]->next=i+1<n?neo[i+1]:NULL;neo[i]->random=NULL;for(int j=0;j<n;j++)if(old[j]==old[i]->random){neo[i]->random=neo[j];break;}}return neo[0];",
74: "ListNode d={0,NULL},*t=&d;int carry=0;while(l1||l2||carry){int z=carry+(l1?l1->val:0)+(l2?l2->val:0);carry=z/10;t->next=calloc(1,sizeof(ListNode));t=t->next;t->val=z%10;if(l1)l1=l1->next;if(l2)l2=l2->next;}return d.next;",
75: "int keys[200005],vals[200005],sz=0;int*out=malloc((size_t)operations.size*sizeof(int)),cnt=0;for(int i=0;i<operations.size;i++){int op=operations.data[i].data[0],k=operations.data[i].data[1],j;for(j=0;j<sz&&keys[j]!=k;j++);if(op==1){if(j<sz){for(int z=j;z>0;z--){keys[z]=keys[z-1];vals[z]=vals[z-1];}keys[0]=k;vals[0]=operations.data[i].data[2];}else if(capacity>0){if(sz<capacity)sz++;for(int z=sz-1;z>0;z--){keys[z]=keys[z-1];vals[z]=vals[z-1];}keys[0]=k;vals[0]=operations.data[i].data[2];}}else{if(j==sz)out[cnt++]=-1;else{int v=vals[j];for(int z=j;z>0;z--){keys[z]=keys[z-1];vals[z]=vals[z-1];}keys[0]=k;vals[0]=v;out[cnt++]=v;}}}return (IntArray){out,cnt};",
76: "if(!lists.size)return NULL;for(int i=1;i<lists.size;i++){ListNode*d=calloc(1,sizeof(ListNode));ListNode*t=d,*a=lists.data[0],*b=lists.data[i];while(a&&b){if(a->val<=b->val){t->next=a;a=a->next;}else{t->next=b;b=b->next;}t=t->next;}t->next=a?a:b;lists.data[0]=d->next;}return lists.data[0];",
77: "if(k<=1)return head;ListNode d={0,head},*before=&d;while(1){ListNode*end=before;for(int i=0;i<k&&end;i++)end=end->next;if(!end)break;ListNode*cur=before->next,*after=end->next,*prev=after;while(cur!=after){ListNode*nx=cur->next;cur->next=prev;prev=cur;cur=nx;}ListNode*old=before->next;before->next=end;before=old;}return d.next;",
77: "if(k<=1)return head;ListNode d={0,head},*before=&d;while(1){ListNode*end=before;for(int i=0;i<k&&end;i++)end=end->next;if(!end)break;ListNode*cur=before->next,*groupNext=end->next,*prev=groupNext;while(cur!=groupNext){ListNode*nx=cur->next;cur->next=prev;prev=cur;cur=nx;}ListNode*old=before->next;before->next=end;before=old;}return d.next;",
78: "int x=0;for(int i=0;i<nums.size;i++)x^=nums.data[i];return x;",
79: "int c=0;while(n){c+=(n&1u);n>>=1;}return c;"
}
}

WRONG = {
"cpp": {70:"return false;",71:"return;",72:"return head;",73:"return head;",74:"return l1;",75:"return {};",76:"return nullptr;",77:"return head;",78:"return 0;",79:"return 0;"},
"python": {70:"        return False",71:"        return",72:"        return head",73:"        return head",74:"        return l1",75:"        return []",76:"        return None",77:"        return head",78:"        return 0",79:"        return 0"},
"java": {70:"return false;",71:"/* no-op */",72:"return head;",73:"return head;",74:"return l1;",75:"return new int[0];",76:"return null;",77:"return head;",78:"return 0;",79:"return 0;"},
"c": {70:"return false;",71:"/* no-op */",72:"return head;",73:"return head;",74:"return l1;",75:"return (IntArray){NULL,0};",76:"return NULL;",77:"return head;",78:"return 0;",79:"return 0;"}
"cpp": {70:"return false;",71:"head=head;",72:"return head;",73:"return nullptr;",74:"return l1;",75:"return {};",76:"return nullptr;",77:"return head;",78:"return 0;",79:"return 0;"},
"python": {70:"        return False",71:"        head = head",72:"        return head",73:"        return None",74:"        return l1",75:"        return []",76:"        return None",77:"        return head",78:"        return 0",79:"        return 0"},
"java": {70:"return false;",71:"head=head;",72:"return head;",73:"return null;",74:"return l1;",75:"return new int[0];",76:"return null;",77:"return head;",78:"return 0;",79:"return 0;"},
"c": {70:"return false;",71:"head=head;",72:"return head;",73:"return NULL;",74:"return l1;",75:"return (IntArray){NULL,0};",76:"return NULL;",77:"return head;",78:"return 0;",79:"return 0;"}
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

class ReferenceCandidateBatch08Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing = [name for name in ("gcc", "g++", "javac", "java") if not shutil.which(name)]
        if missing:
            raise unittest.SkipTest("Missing required language toolchains: " + ", ".join(missing))

    def test_correct_candidates_accepted_for_problems_70_through_79(self):
        for problem in range(70, 80):
            self.assertTrue(BANK[problem], f"missing fixtures for {problem}")
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, CORRECT[language][problem]))
                    self.assertEqual(result["verdict"], "Accepted", result)
                    self.assertEqual(result["passed"], result["total"])
                    self.assertEqual(result["total"], len(BANK[problem]))

    def test_wrong_candidates_rejected_for_problems_70_through_79(self):
        for problem in range(70, 80):
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, WRONG[language][problem]))
                    self.assertEqual(result["verdict"], "Wrong Answer", result)
                    self.assertLess(result["passed"], result["total"])

if __name__ == "__main__":
    unittest.main()
