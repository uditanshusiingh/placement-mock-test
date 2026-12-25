"""Independent four-language reference candidates for Advanced Coding 40-49."""
import json
import shutil
import unittest
from pathlib import Path

from advanced_function_runner import starter, wrap_source, _c_default, _split_signature
from runner import Handler

ROOT = Path(__file__).resolve().parents[1]
BANK = json.loads((ROOT / "advanced_hidden_cases.json").read_text(encoding="utf-8"))
LANGUAGES = ("c", "cpp", "java", "python")

CORRECT = {
"c": {
40: "int l=0,r=numbers.size-1;while(l<r){long long z=(long long)numbers.data[l]+numbers.data[r];if(z==target){int*p=malloc(2*sizeof(int));p[0]=l+1;p[1]=r+1;return (IntArray){p,2};}if(z<target)l++;else r--;}return (IntArray){NULL,0};",
41: "int n=nums.size;int*a=malloc((size_t)n*sizeof(int));memcpy(a,nums.data,(size_t)n*sizeof(int));for(int i=1;i<n;i++){int v=a[i],j=i-1;while(j>=0&&a[j]>v){a[j+1]=a[j];j--;}a[j+1]=v;}IntArray*rows=calloc((size_t)n*n,sizeof(IntArray));int count=0;for(int i=0;i<n-2;i++){if(i&&a[i]==a[i-1])continue;int l=i+1,r=n-1;while(l<r){long long z=(long long)a[i]+a[l]+a[r];if(z<0)l++;else if(z>0)r--;else{int*v=malloc(3*sizeof(int));v[0]=a[i];v[1]=a[l];v[2]=a[r];rows[count++]=(IntArray){v,3};int x=a[l],y=a[r];while(l<r&&a[l]==x)l++;while(l<r&&a[r]==y)r--;}}}free(a);return (IntMatrix){rows,count};",
42: "int l=0,r=height.size-1;long long best=0;while(l<r){long long h=height.data[l]<height.data[r]?height.data[l]:height.data[r],area=h*(r-l);if(area>best)best=area;if(height.data[l]<height.data[r])l++;else r--;}return best;",
43: "int l=0,r=height.size-1,left=0,right=0;long long water=0;while(l<r){if(height.data[l]<=height.data[r]){if(height.data[l]>=left)left=height.data[l];else water+=left-height.data[l];l++;}else{if(height.data[r]>=right)right=height.data[r];else water+=right-height.data[r];r--;}}return water;",
44: "char st[1000005];int top=0;for(int i=0;s[i];i++){char c=s[i];if(c=='('||c=='['||c=='{')st[top++]=c;else{if(!top)return 0;char o=st[--top];if(!((o=='('&&c==')')||(o=='['&&c==']')||(o=='{'&&c=='}')))return 0;}}return top==0;",
45: "int*st=malloc((size_t)operations.size*sizeof(int));int*mins=malloc((size_t)operations.size*sizeof(int));int top=0,mt=0;int*out=malloc((size_t)operations.size*sizeof(int));int count=0;for(int i=0;i<operations.size;i++){int op=operations.data[i].data[0],v=operations.data[i].data[1];if(op==1){st[top++]=v;if(!mt||v<=mins[mt-1])mins[mt++]=v;}else if(op==2&&top){int x=st[--top];if(mt&&x==mins[mt-1])mt--;}else if(op==3&&top)out[count++]=st[top-1];else if(op==4&&mt)out[count++]=mins[mt-1];}return (IntArray){out,count};",
46: "int*st=malloc((size_t)tokens.size*sizeof(int));int top=0;for(int i=0;i<tokens.size;i++){char*t=tokens.data[i];if(strlen(t)==1&&strchr(\"+-*/\",t[0])){int b=st[--top],a=st[--top];switch(t[0]){case '+':st[top++]=a+b;break;case '-':st[top++]=a-b;break;case '*':st[top++]=a*b;break;default:st[top++]=a/b;}}else st[top++]=atoi(t);}return top?st[top-1]:0;",
47: "int cap=20000,head=0,tail=1,count=0;char**q=calloc((size_t)cap,sizeof(char*));int*op=calloc((size_t)cap,sizeof(int));int*cl=calloc((size_t)cap,sizeof(int));char**out=calloc(2000,sizeof(char*));q[0]=calloc((size_t)(2*n+1),1);while(head<tail){int k=head++;if(op[k]==n&&cl[k]==n){out[count++]=q[k];continue;}if(op[k]<n){q[tail]=malloc((size_t)(2*n+1));strcpy(q[tail],q[k]);q[tail][op[k]+cl[k]]='(';op[tail]=op[k]+1;cl[tail]=cl[k];tail++;}if(cl[k]<op[k]){q[tail]=malloc((size_t)(2*n+1));strcpy(q[tail],q[k]);q[tail][op[k]+cl[k]]=')';op[tail]=op[k];cl[tail]=cl[k]+1;tail++;}}return (StringArray){out,count};",
48: "int n=temperatures.size;int*out=calloc((size_t)n,sizeof(int));int*st=malloc((size_t)n*sizeof(int));int top=0;for(int i=0;i<n;i++){while(top&&temperatures.data[i]>temperatures.data[st[top-1]]){int j=st[--top];out[j]=i-j;}st[top++]=i;}return (IntArray){out,n};",
49: "int n=position.size;int*p=malloc((size_t)n*sizeof(int));int*v=malloc((size_t)n*sizeof(int));memcpy(p,position.data,(size_t)n*sizeof(int));memcpy(v,speed.data,(size_t)n*sizeof(int));for(int i=1;i<n;i++){int a=p[i],b=v[i],j=i-1;while(j>=0&&p[j]<a){p[j+1]=p[j];v[j+1]=v[j];j--;}p[j+1]=a;v[j+1]=b;}int fleets=0;double last=-1.0;for(int i=0;i<n;i++){double t=(double)(target-p[i])/v[i];if(t>last){fleets++;last=t;}}return fleets;"
},
"cpp": {
40: "int l=0,r=(int)numbers.size()-1;while(l<r){long long z=(long long)numbers[l]+numbers[r];if(z==target)return {l+1,r+1};if(z<target)l++;else r--;}return {};",
41: "sort(nums.begin(),nums.end());vector<vector<int>>out;int n=nums.size();for(int i=0;i<n-2;i++){if(i&&nums[i]==nums[i-1])continue;int l=i+1,r=n-1;while(l<r){long long z=(long long)nums[i]+nums[l]+nums[r];if(z<0)l++;else if(z>0)r--;else{out.push_back({nums[i],nums[l],nums[r]});int a=nums[l],b=nums[r];while(l<r&&nums[l]==a)l++;while(l<r&&nums[r]==b)r--;}}}return out;",
42: "int l=0,r=(int)height.size()-1;long long best=0;while(l<r){best=max(best,(long long)min(height[l],height[r])*(r-l));if(height[l]<height[r])l++;else r--;}return best;",
43: "int l=0,r=(int)height.size()-1,left=0,right=0;long long ans=0;while(l<r){if(height[l]<=height[r]){left=max(left,height[l]);ans+=left-height[l];l++;}else{right=max(right,height[r]);ans+=right-height[r];r--;}}return ans;",
44: "vector<char>st;for(char c:s){if(c=='('||c=='['||c=='{')st.push_back(c);else{if(st.empty())return false;char o=st.back();st.pop_back();if(!((o=='('&&c==')')||(o=='['&&c==']')||(o=='{'&&c=='}')))return false;}}return st.empty();",
45: "vector<int>st,mn,out;for(auto &op:operations){int c=op[0],v=op[1];if(c==1){st.push_back(v);if(mn.empty()||v<=mn.back())mn.push_back(v);}else if(c==2&&!st.empty()){int x=st.back();st.pop_back();if(!mn.empty()&&x==mn.back())mn.pop_back();}else if(c==3&&!st.empty())out.push_back(st.back());else if(c==4&&!mn.empty())out.push_back(mn.back());}return out;",
46: "vector<int>st;for(auto&t:tokens){if(t.size()==1&&string(\"+-*/\").find(t[0])!=string::npos){int b=st.back();st.pop_back();int a=st.back();st.pop_back();switch(t[0]){case '+':st.push_back(a+b);break;case '-':st.push_back(a-b);break;case '*':st.push_back(a*b);break;default:st.push_back(a/b);}}else st.push_back(stoi(t));}return st.back();",
47: "vector<string>out;string cur;function<void(int,int)>dfs=[&](int a,int b){if((int)cur.size()==2*n){out.push_back(cur);return;}if(a<n){cur.push_back('(');dfs(a+1,b);cur.pop_back();}if(b<a){cur.push_back(')');dfs(a,b+1);cur.pop_back();}};dfs(0,0);return out;",
48: "int n=temperatures.size();vector<int>out(n),st;for(int i=0;i<n;i++){while(!st.empty()&&temperatures[i]>temperatures[st.back()]){int j=st.back();st.pop_back();out[j]=i-j;}st.push_back(i);}return out;",
49: "vector<pair<int,int>>cars;for(int i=0;i<(int)position.size();i++)cars.push_back({position[i],speed[i]});sort(cars.rbegin(),cars.rend());int fleets=0;double last=-1;for(auto [p,v]:cars){double t=(double)(target-p)/v;if(t>last){fleets++;last=t;}}return fleets;"
},
"java": {
40: "int l=0,r=numbers.size()-1;while(l<r){long z=(long)numbers.get(l)+numbers.get(r);if(z==target)return new int[]{l+1,r+1};if(z<target)l++;else r--;}return new int[0];",
41: "Collections.sort(nums);List<List<Integer>>out=new ArrayList<>();int n=nums.size();for(int i=0;i<n-2;i++){if(i>0&&nums.get(i).equals(nums.get(i-1)))continue;int l=i+1,r=n-1;while(l<r){long z=(long)nums.get(i)+nums.get(l)+nums.get(r);if(z<0)l++;else if(z>0)r--;else{out.add(Arrays.asList(nums.get(i),nums.get(l),nums.get(r)));int a=nums.get(l),b=nums.get(r);while(l<r&&nums.get(l)==a)l++;while(l<r&&nums.get(r)==b)r--;}}}return out;",
42: "int l=0,r=height.size()-1;long best=0;while(l<r){best=Math.max(best,(long)Math.min(height.get(l),height.get(r))*(r-l));if(height.get(l)<height.get(r))l++;else r--;}return best;",
43: "int l=0,r=height.size()-1,left=0,right=0;long ans=0;while(l<r){if(height.get(l)<=height.get(r)){left=Math.max(left,height.get(l));ans+=left-height.get(l);l++;}else{right=Math.max(right,height.get(r));ans+=right-height.get(r);r--;}}return ans;",
44: "Deque<Character>st=new ArrayDeque<>();for(char c:s.toCharArray()){if(c=='('||c=='['||c=='{')st.push(c);else{if(st.isEmpty())return false;char o=st.pop();if(!((o=='('&&c==')')||(o=='['&&c==']')||(o=='{'&&c=='}')))return false;}}return st.isEmpty();",
45: "Deque<Integer>st=new ArrayDeque<>(),mn=new ArrayDeque<>();List<Integer>out=new ArrayList<>();for(List<Integer>op:operations){int c=op.get(0),v=op.get(1);if(c==1){st.push(v);if(mn.isEmpty()||v<=mn.peek())mn.push(v);}else if(c==2&&!st.isEmpty()){int x=st.pop();if(x==mn.peek())mn.pop();}else if(c==3&&!st.isEmpty())out.add(st.peek());else if(c==4&&!mn.isEmpty())out.add(mn.peek());}return out.stream().mapToInt(Integer::intValue).toArray();",
46: "Deque<Integer>st=new ArrayDeque<>();for(String t:tokens){if(t.length()==1&&\"+-*/\".contains(t)){int b=st.pop(),a=st.pop();switch(t.charAt(0)){case '+':st.push(a+b);break;case '-':st.push(a-b);break;case '*':st.push(a*b);break;default:st.push(a/b);}}else st.push(Integer.parseInt(t));}return st.peek();",
47: "List<String>out=new ArrayList<>();StringBuilder cur=new StringBuilder();generate(0,0,n,cur,out);return out;",
48: "int n=temperatures.size();int[]out=new int[n];Deque<Integer>st=new ArrayDeque<>();for(int i=0;i<n;i++){while(!st.isEmpty()&&temperatures.get(i)>temperatures.get(st.peek())){int j=st.pop();out[j]=i-j;}st.push(i);}return out;",
49: "List<int[]>cars=new ArrayList<>();for(int i=0;i<position.size();i++)cars.add(new int[]{position.get(i),speed.get(i)});cars.sort((a,b)->Integer.compare(b[0],a[0]));int fleets=0;double last=-1;for(int[]c:cars){double t=(double)(target-c[0])/c[1];if(t>last){fleets++;last=t;}}return fleets;"
},
"python": {
40: "        left, right = 0, len(numbers) - 1\n        while left < right:\n            total = numbers[left] + numbers[right]\n            if total == target: return [left + 1, right + 1]\n            if total < target: left += 1\n            else: right -= 1\n        return []",
41: "        nums.sort()\n        out = []\n        for i in range(len(nums) - 2):\n            if i and nums[i] == nums[i - 1]: continue\n            left, right = i + 1, len(nums) - 1\n            while left < right:\n                total = nums[i] + nums[left] + nums[right]\n                if total < 0: left += 1\n                elif total > 0: right -= 1\n                else:\n                    out.append([nums[i], nums[left], nums[right]])\n                    a, b = nums[left], nums[right]\n                    while left < right and nums[left] == a: left += 1\n                    while left < right and nums[right] == b: right -= 1\n        return out",
42: "        left, right, best = 0, len(height) - 1, 0\n        while left < right:\n            best = max(best, min(height[left], height[right]) * (right - left))\n            if height[left] < height[right]: left += 1\n            else: right -= 1\n        return best",
43: "        left, right, lm, rm, water = 0, len(height) - 1, 0, 0, 0\n        while left < right:\n            if height[left] <= height[right]:\n                lm = max(lm, height[left]); water += lm - height[left]; left += 1\n            else:\n                rm = max(rm, height[right]); water += rm - height[right]; right -= 1\n        return water",
44: "        stack = []\n        pairs = {')': '(', ']': '[', '}': '{'}\n        for ch in s:\n            if ch in '([{': stack.append(ch)\n            elif not stack or stack.pop() != pairs.get(ch): return False\n        return not stack",
45: "        stack, mins, out = [], [], []\n        for code, value in operations:\n            if code == 1:\n                stack.append(value)\n                if not mins or value <= mins[-1]: mins.append(value)\n            elif code == 2 and stack:\n                x = stack.pop()\n                if x == mins[-1]: mins.pop()\n            elif code == 3 and stack: out.append(stack[-1])\n            elif code == 4 and mins: out.append(mins[-1])\n        return out",
46: "        stack = []\n        for token in tokens:\n            if token in ('+', '-', '*', '/'):\n                b, a = stack.pop(), stack.pop()\n                if token == '+': stack.append(a + b)\n                elif token == '-': stack.append(a - b)\n                elif token == '*': stack.append(a * b)\n                else: stack.append(int(a / b))\n            else: stack.append(int(token))\n        return stack[-1]",
47: "        out, cur = [], []\n        def dfs(opened, closed):\n            if opened == n and closed == n:\n                out.append(''.join(cur)); return\n            if opened < n:\n                cur.append('('); dfs(opened + 1, closed); cur.pop()\n            if closed < opened:\n                cur.append(')'); dfs(opened, closed + 1); cur.pop()\n        dfs(0, 0)\n        return out",
48: "        out, stack = [0] * len(temperatures), []\n        for i, temp in enumerate(temperatures):\n            while stack and temp > temperatures[stack[-1]]:\n                j = stack.pop(); out[j] = i - j\n            stack.append(i)\n        return out",
49: "        cars = sorted(zip(position, speed), reverse=True)\n        fleets, last = 0, -1.0\n        for p, v in cars:\n            t = (target - p) / v\n            if t > last: fleets += 1; last = t\n        return fleets"
}
}

WRONG = {
"c": {40:"return (IntArray){NULL,0};",41:"return (IntMatrix){NULL,0};",42:"return 0;",43:"return 0;",44:"return 0;",45:"return (IntArray){NULL,0};",46:"return 0;",47:"return (StringArray){NULL,0};",48:"return (IntArray){NULL,0};",49:"return 0;"},
"cpp": {40:"return {};",41:"return {};",42:"return 0;",43:"return 0;",44:"return false;",45:"return {};",46:"return 0;",47:"return {};",48:"return {};",49:"return 0;"},
"java": {40:"return new int[0];",41:"return new ArrayList<>();",42:"return 0L;",43:"return 0L;",44:"return false;",45:"return new int[0];",46:"return 0;",47:"return new ArrayList<>();",48:"return new int[0];",49:"return 0;"},
"python": {40:"        return []",41:"        return []",42:"        return 0",43:"        return 0",44:"        return False",45:"        return []",46:"        return 0",47:"        return []",48:"        return []",49:"        return 0"}
}

def _candidate_source(language, problem, body):
    source = starter(language, problem)
    if language == "python":
        import re
        source = re.sub(r"        # TODO: implement this method\n        [^\n]+", body, source, count=1)
    elif language == "c":
        import advanced_function_runner as afr
        import re
        signature = afr.CPP[problem][0]
        ret = _split_signature(signature)[0]
        source = re.sub(re.escape(_c_default(ret)), lambda _: body, source, count=1)
    elif language == "java" and problem == 47:
        helper = "    private void generate(int open, int close, int n, StringBuilder cur, List<String> out) {\n        if (open == n && close == n) { out.add(cur.toString()); return; }\n        if (open < n) { cur.append('('); generate(open + 1, close, n, cur, out); cur.deleteCharAt(cur.length() - 1); }\n        if (close < open) { cur.append(')'); generate(open, close + 1, n, cur, out); cur.deleteCharAt(cur.length() - 1); }\n    }\n"
        source = source.replace("class Solution {", "class Solution {\n" + helper, 1)
        source = __import__("re").sub(r"// TODO: implement this method(?:\\n[ \\t]*return [^;\\n]+;)?", body, source, count=1)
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


class ReferenceCandidateBatch05Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing = [name for name in ("gcc", "g++", "javac", "java") if not shutil.which(name)]
        if missing:
            raise unittest.SkipTest("Missing required language toolchains: " + ", ".join(missing))

    def test_correct_candidates_accepted_for_problems_40_through_49(self):
        for problem in range(40, 50):
            self.assertTrue(BANK[problem], f"missing fixtures for {problem}")
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, CORRECT[language][problem]))
                    self.assertEqual(result["verdict"], "Accepted", result)
                    self.assertEqual(result["passed"], result["total"])
                    self.assertEqual(result["total"], len(BANK[problem]))

    def test_wrong_candidates_rejected_for_problems_40_through_49(self):
        for problem in range(40, 50):
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, WRONG[language][problem]))
                    self.assertEqual(result["verdict"], "Wrong Answer", result)
                    self.assertLess(result["passed"], result["total"])


if __name__ == "__main__":
    unittest.main()
