"""Independent four-language reference candidates for Advanced Coding 60-69."""
import json
import re
import shutil
import unittest
from pathlib import Path

import advanced_function_runner as afr
from advanced_function_runner import starter, wrap_source, _c_default, _split_signature
from runner import Handler

ROOT = Path(__file__).resolve().parents[1]
BANK = json.loads((ROOT / "advanced_hidden_cases.json").read_text(encoding="utf-8"))
LANGUAGES = ("c", "cpp", "java", "python")

PY = {
60: "        points.sort(key=lambda x:x[1]); arrows=0; end=None\n        for left,right in points:\n            if end is None or left>end: arrows+=1; end=right\n        return arrows",
61: "        out=[]; i=j=0\n        while i<len(firstList) and j<len(secondList):\n            lo=max(firstList[i][0],secondList[j][0]); hi=min(firstList[i][1],secondList[j][1])\n            if lo<=hi: out.append([lo,hi])\n            if firstList[i][1]<secondList[j][1]: i+=1\n            else: j+=1\n        return out",
62: "        best=cur=nums[0]\n        for x in nums[1:]: cur=max(x,cur+x); best=max(best,cur)\n        return best",
63: "        reach=0\n        for i,x in enumerate(nums):\n            if i>reach: return False\n            reach=max(reach,i+x)\n        return True",
64: "        jumps=end=far=0\n        for i in range(len(nums)-1):\n            far=max(far,i+nums[i])\n            if i==end: jumps+=1; end=far\n        return jumps",
65: "        total=0; tank=0; start=0\n        for i,(g,c) in enumerate(zip(gas,cost)):\n            diff=g-c; total+=diff; tank+=diff\n            if tank<0: start=i+1; tank=0\n        return start if total>=0 else -1",
66: "        from collections import Counter\n        if groupSize<=0 or len(hand)%groupSize: return False\n        count=Counter(hand)\n        for x in sorted(count):\n            n=count[x]\n            if n:\n                for y in range(x,x+groupSize):\n                    if count[y]<n: return False\n                    count[y]-=n\n        return True",
67: "        last={c:i for i,c in enumerate(s)}; out=[]; start=end=0\n        for i,c in enumerate(s):\n            end=max(end,last[c])\n            if i==end: out.append(i-start+1); start=i+1\n        return out",
68: "        prev=None\n        while head:\n            nxt=head.next; head.next=prev; prev=head; head=nxt\n        return prev",
69: "        dummy=ListNode(); tail=dummy\n        while list1 and list2:\n            if list1.val<=list2.val: tail.next=list1; list1=list1.next\n            else: tail.next=list2; list2=list2.next\n            tail=tail.next\n        tail.next=list1 or list2\n        return dummy.next"
}

CPP = {
60: "sort(points.begin(),points.end(),[](const auto&a,const auto&b){return a[1]<b[1];});long long end=LLONG_MIN;int arrows=0;for(auto&p:points)if((long long)p[0]>end){arrows++;end=p[1];}return arrows;",
61: "vector<vector<int>> out;int i=0,j=0;while(i<(int)firstList.size()&&j<(int)secondList.size()){int lo=max(firstList[i][0],secondList[j][0]),hi=min(firstList[i][1],secondList[j][1]);if(lo<=hi)out.push_back({lo,hi});if(firstList[i][1]<secondList[j][1])i++;else j++;}return out;",
62: "long long best=nums[0],cur=nums[0];for(int i=1;i<(int)nums.size();i++){cur=max((long long)nums[i],cur+nums[i]);best=max(best,cur);}return best;",
63: "int reach=0;for(int i=0;i<(int)nums.size();i++){if(i>reach)return false;reach=max(reach,i+nums[i]);}return true;",
64: "int jumps=0,end=0,far=0;for(int i=0;i+1<(int)nums.size();i++){far=max(far,i+nums[i]);if(i==end){jumps++;end=far;}}return jumps;",
65: "int total=0,tank=0,start=0;for(int i=0;i<(int)gas.size();i++){int d=gas[i]-cost[i];total+=d;tank+=d;if(tank<0){start=i+1;tank=0;}}return total>=0?start:-1;",
66: "if(groupSize<=0||hand.size()%groupSize)return false;map<int,int>cnt;for(int x:hand)cnt[x]++;for(auto [x,n]:cnt){if(!n)continue;for(int j=0;j<groupSize;j++){long long y=(long long)x+j;if(y>INT_MAX||cnt[(int)y]<n)return false;cnt[(int)y]-=n;}}return true;",
67: "vector<int> last(256,-1);for(int i=0;i<(int)s.size();i++)last[(unsigned char)s[i]]=i;vector<int>out;int start=0,end=0;for(int i=0;i<(int)s.size();i++){end=max(end,last[(unsigned char)s[i]]);if(i==end){out.push_back(i-start+1);start=i+1;}}return out;",
68: "ListNode*prev=nullptr;while(head){ListNode*n=head->next;head->next=prev;prev=head;head=n;}return prev;",
69: "ListNode dummy(0),*tail=&dummy;while(list1&&list2){if(list1->val<=list2->val){tail->next=list1;list1=list1->next;}else{tail->next=list2;list2=list2->next;}tail=tail->next;}tail->next=list1?list1:list2;return dummy.next;"
}

JAVA = {
60: "        points.sort((a,b)->Integer.compare(a.get(1),b.get(1)));long end=Long.MIN_VALUE;int arrows=0;for(List<Integer>p:points)if(p.get(0)>end){arrows++;end=p.get(1);}return arrows;",
61: "        List<List<Integer>>out=new ArrayList<>();int i=0,j=0;while(i<firstList.size()&&j<secondList.size()){int lo=Math.max(firstList.get(i).get(0),secondList.get(j).get(0)),hi=Math.min(firstList.get(i).get(1),secondList.get(j).get(1));if(lo<=hi)out.add(Arrays.asList(lo,hi));if(firstList.get(i).get(1)<secondList.get(j).get(1))i++;else j++;}return out;",
62: "        long best=nums[0],cur=nums[0];for(int i=1;i<nums.length;i++){cur=Math.max(nums[i],cur+nums[i]);best=Math.max(best,cur);}return best;",
63: "        int reach=0;for(int i=0;i<nums.length;i++){if(i>reach)return false;reach=Math.max(reach,i+nums[i]);}return true;",
64: "        int jumps=0,end=0,far=0;for(int i=0;i<nums.length-1;i++){far=Math.max(far,i+nums[i]);if(i==end){jumps++;end=far;}}return jumps;",
65: "        int total=0,tank=0,start=0;for(int i=0;i<gas.length;i++){int d=gas[i]-cost[i];total+=d;tank+=d;if(tank<0){start=i+1;tank=0;}}return total>=0?start:-1;",
66: "        if(groupSize<=0||hand.length%groupSize!=0)return false;TreeMap<Integer,Integer>cnt=new TreeMap<>();for(int x:hand)cnt.put(x,cnt.getOrDefault(x,0)+1);for(int x:new ArrayList<>(cnt.keySet())){int n=cnt.get(x);if(n==0)continue;for(int j=0;j<groupSize;j++){long y=(long)x+j;if(y>Integer.MAX_VALUE||y<Integer.MIN_VALUE||cnt.getOrDefault((int)y,0)<n)return false;cnt.put((int)y,cnt.get((int)y)-n);}}return true;",
67: "        int[]last=new int[65536];for(int i=0;i<s.length();i++)last[s.charAt(i)]=i;List<Integer>out=new ArrayList<>();int start=0,end=0;for(int i=0;i<s.length();i++){end=Math.max(end,last[s.charAt(i)]);if(i==end){out.add(i-start+1);start=i+1;}}return out.stream().mapToInt(Integer::intValue).toArray();",
68: "        ListNode prev=null;while(head!=null){ListNode next=head.next;head.next=prev;prev=head;head=next;}return prev;",
69: "        ListNode dummy=new ListNode(0),tail=dummy;while(list1!=null&&list2!=null){if(list1.val<=list2.val){tail.next=list1;list1=list1.next;}else{tail.next=list2;list2=list2.next;}tail=tail.next;}tail.next=list1!=null?list1:list2;return dummy.next;"
}

C = {
60: "for(int i=0;i<points.size;i++)for(int j=i+1;j<points.size;j++)if(points.data[j].data[1]<points.data[i].data[1]){IntArray t=points.data[i];points.data[i]=points.data[j];points.data[j]=t;}long long end=(-9223372036854775807LL-1);int count=0;for(int i=0;i<points.size;i++)if((long long)points.data[i].data[0]>end){count++;end=points.data[i].data[1];}return count;",
61: "IntArray*out=calloc((size_t)(firstList.size+secondList.size),sizeof(IntArray));int count=0,i=0,j=0;while(i<firstList.size&&j<secondList.size){int lo=firstList.data[i].data[0]>secondList.data[j].data[0]?firstList.data[i].data[0]:secondList.data[j].data[0];int hi=firstList.data[i].data[1]<secondList.data[j].data[1]?firstList.data[i].data[1]:secondList.data[j].data[1];if(lo<=hi){int*v=malloc(2*sizeof(int));v[0]=lo;v[1]=hi;out[count++]=(IntArray){v,2};}if(firstList.data[i].data[1]<secondList.data[j].data[1])i++;else j++;}return (IntMatrix){out,count};",
62: "long long best=nums.data[0],cur=nums.data[0];for(int i=1;i<nums.size;i++){long long a=nums.data[i];cur=a>cur+a?a:cur+a;if(cur>best)best=cur;}return best;",
63: "int reach=0;for(int i=0;i<nums.size;i++){if(i>reach)return 0;if(i+nums.data[i]>reach)reach=i+nums.data[i];}return 1;",
64: "int jumps=0,end=0,far=0;for(int i=0;i+1<nums.size;i++){if(i+nums.data[i]>far)far=i+nums.data[i];if(i==end){jumps++;end=far;}}return jumps;",
65: "int total=0,tank=0,start=0;for(int i=0;i<gas.size;i++){int d=gas.data[i]-cost.data[i];total+=d;tank+=d;if(tank<0){start=i+1;tank=0;}}return total>=0?start:-1;",
66: "if(groupSize<=0||hand.size%groupSize)return 0;if(hand.size==0)return 1;int*a=malloc((size_t)hand.size*sizeof(int));memcpy(a,hand.data,(size_t)hand.size*sizeof(int));for(int i=0;i<hand.size;i++)for(int j=i+1;j<hand.size;j++)if(a[j]<a[i]){int t=a[i];a[i]=a[j];a[j]=t;}int*vals=malloc((size_t)hand.size*sizeof(int));int*freq=calloc((size_t)hand.size,sizeof(int));int u=0;for(int i=0;i<hand.size;){int x=a[i],j=i;while(j<hand.size&&a[j]==x)j++;vals[u]=x;freq[u]=j-i;u++;i=j;}for(int i=0;i<u;i++){int need=freq[i];if(!need)continue;for(int d=1;d<groupSize;d++){long long target=(long long)vals[i]+d;int lo=0,hi=u-1,found=-1;while(lo<=hi){int mid=lo+(hi-lo)/2;if(vals[mid]==target){found=mid;break;}if(vals[mid]<target)lo=mid+1;else hi=mid-1;}if(found<0||freq[found]<need)return 0;freq[found]-=need;}}return 1;",
67: "int last[256];for(int i=0;i<256;i++)last[i]=-1;for(int i=0;s[i];i++)last[(unsigned char)s[i]]=i;int*out=malloc((strlen(s)+1)*sizeof(int));int count=0,start=0,end=0;for(int i=0;s[i];i++){if(last[(unsigned char)s[i]]>end)end=last[(unsigned char)s[i]];if(i==end){out[count++]=i-start+1;start=i+1;}}return (IntArray){out,count};",
68: "ListNode*prev=NULL;while(head){ListNode*n=head->next;head->next=prev;prev=head;head=n;}return prev;",
69: "ListNode dummy={0,NULL},*tail=&dummy;while(list1&&list2){if(list1->val<=list2->val){tail->next=list1;list1=list1->next;}else{tail->next=list2;list2=list2->next;}tail=tail->next;}tail->next=list1?list1:list2;return dummy.next;"
}

WRONG = {
"c": {60:"return 0;",61:"return (IntMatrix){NULL,0};",62:"return 0;",63:"return 0;",64:"return 0;",65:"return -1;",66:"return 0;",67:"return (IntArray){NULL,0};",68:"return head;",69:"return list1;"},
"cpp": {60:"return 0;",61:"return {};",62:"return 0;",63:"return false;",64:"return 0;",65:"return -1;",66:"return false;",67:"return {};",68:"return head;",69:"return list1;"},
"java": {60:"return 0;",61:"return new ArrayList<>();",62:"return 0;",63:"return false;",64:"return 0;",65:"return -1;",66:"return false;",67:"return new int[0];",68:"return head;",69:"return list1;"},
"python": {60:"        return 0",61:"        return []",62:"        return 0",63:"        return False",64:"        return 0",65:"        return -1",66:"        return False",67:"        return []",68:"        return head",69:"        return list1"}
}

def _candidate_source(language, problem, body):
    source = starter(language, problem)
    if language == "python":
        source = source.replace("        # TODO: implement this method", body, 1)
    elif language == "c":
        ret = _split_signature(afr.CPP[problem][0])[0]
        source = source.replace(_c_default(ret), body, 1)
    else:
        source = __import__("re").sub(r"// TODO: implement this method(?:\\n[ \\t]*return [^;\\n]+;)?", body, source, count=1)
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

class ReferenceCandidateBatch07Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing = [name for name in ("gcc", "g++", "javac", "java") if not shutil.which(name)]
        if missing:
            raise unittest.SkipTest("Missing required language toolchains: " + ", ".join(missing))

    def test_correct_candidates_accepted_for_problems_60_through_69(self):
        for problem in range(60, 70):
            self.assertTrue(BANK[problem], f"missing fixtures for {problem}")
            for language, bodies in (("c", C), ("cpp", CPP), ("java", JAVA), ("python", PY)):
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, bodies[problem]))
                    self.assertEqual(result["verdict"], "Accepted", result)
                    self.assertEqual(result["passed"], result["total"])
                    self.assertEqual(result["total"], len(BANK[problem]))

    def test_wrong_candidates_rejected_for_problems_60_through_69(self):
        for problem in range(60, 70):
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, WRONG[language][problem]))
                    self.assertEqual(result["verdict"], "Wrong Answer", result)
                    self.assertLess(result["passed"], result["total"])

if __name__ == "__main__":
    unittest.main()
