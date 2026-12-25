"""Real reference candidates and verdict checks for Advanced Coding problems 0-9.

Each language has its own implementation (no transpilation and no fixture lookup).
The tests compile/run the candidates through Handler.run_solution against every
independent hidden fixture in advanced_hidden_cases.json, then verify a mutant is
rejected as Wrong Answer.
"""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from advanced_function_runner import starter, wrap_source, _c_default, _split_signature
from runner import Handler

ROOT = Path(__file__).resolve().parents[1]
BANK = json.loads((ROOT / "advanced_hidden_cases.json").read_text(encoding="utf-8"))
LANGUAGES = ("c", "cpp", "java", "python")

# Source bodies are independently authored per target language.
CORRECT = {
"c": {
0: "int l=0,r=(int)strlen(s)-1; while(l<r){if(s[l++]!=s[r--])return 0;} return 1;",
1: "static int out[2]; out[0]=out[1]=0; for(const unsigned char*p=(const unsigned char*)s;*p;p++){if(isalpha(*p)){int c=*p;if(c=='a'||c=='e'||c=='i'||c=='o'||c=='u')out[0]++;else out[1]++;}} return (IntArray){out,2};",
2: "long long r=1; for(int i=2;i<=n;i++)r*=i; return r;",
3: "long long a=1,b=1; if(n<=1)return 1; for(int i=2;i<n;i++){long long t=a+b;a=b;b=t;} return b;",
4: "if(n<2)return 0; if(n%2==0)return n==2; for(int d=3;(long long)d*d<=n;d+=2)if(n%d==0)return 0; return 1;",
5: "static long long out[2]; long long x=a,y=b; while(y){long long t=x%y;x=y;y=t;} out[0]=x; out[1]=(x==0?0:(a/x)*b); return (LongArray){out,2};",
6: "if(n<0)return 0; long long x=n; int digits=1; for(long long t=x;t>=10;t/=10)digits++; long long sum=0; do{int d=(int)(x%10);long long p=1;for(int i=0;i<digits;i++)p*=d;sum+=p;x/=10;}while(x); return sum==n;",
7: "static long long out[2]; long long x=n,rev=0; out[0]=0; do{int d=(int)(x%10);out[0]+=d;rev=rev*10+d;x/=10;}while(x);out[1]=rev;return (LongArray){out,2};",
8: "if(nums.size<2)return -1; qsort(nums.data,(size_t)nums.size,sizeof(int),cmp_desc); for(int i=1;i<nums.size;i++)if(nums.data[i]!=nums.data[0])return nums.data[i]; return -1;",
9: "static char out[32001]; int count[256]={0}; for(const unsigned char*p=(const unsigned char*)s;*p;p++)count[*p]++; out[0]='\\0'; int first=1; for(int c=0;c<256;c++)if(count[c]){char part[32];snprintf(part,sizeof(part),\"%s%c%d\",first?\"\":\" \",c,count[c]);strcat(out,part);first=0;} return out;"
},
"cpp": {
0: "int l=0,r=(int)s.size()-1; while(l<r){if(s[l++]!=s[r--])return false;} return true;",
1: "int v=0,c=0; for(unsigned char ch:s){if(isalpha(ch)){char x=ch;if(x=='a'||x=='e'||x=='i'||x=='o'||x=='u')v++;else c++;}} return {v,c};",
1: "int v=0,c=0; for(unsigned char ch:s){if(isalpha(ch)){char x=(char)ch;if(x=='a'||x=='e'||x=='i'||x=='o'||x=='u')v++;else c++;}} return {v,c};",
2: "long long r=1; for(int i=2;i<=n;i++)r*=i; return r;",
3: "long long a=1,b=1; if(n<=1)return 1; for(int i=2;i<n;i++){long long t=a+b;a=b;b=t;} return b;",
4: "if(n<2)return false; if(n%2==0)return n==2; for(int d=3;(long long)d*d<=n;d+=2)if(n%d==0)return false; return true;",
5: "long long g=std::gcd(a,b); return {g,g==0?0:(a/g)*b};",
6: "if(n<0)return false; string s=to_string(n); long long sum=0; for(char ch:s){long long p=1;for(size_t i=0;i<s.size();i++)p*=ch-'0';sum+=p;} return sum==n;",
7: "long long x=n,rev=0,sum=0; do{int d=(int)(x%10);sum+=d;rev=rev*10+d;x/=10;}while(x); return {sum,rev};",
8: "sort(nums.begin(),nums.end(),greater<int>()); for(size_t i=1;i<nums.size();i++)if(nums[i]!=nums[0])return nums[i]; return -1;",
9: "map<unsigned char,int> f; for(unsigned char ch:s)f[ch]++; string out; for(auto [ch,n]:f){if(!out.empty())out+=' ';out+=char(ch);out+=to_string(n);} return out;"
},
"java": {
0: "int l=0,r=s.length()-1; while(l<r){if(s.charAt(l++)!=s.charAt(r--))return false;} return true;",
1: "int v=0,c=0; for(char ch:s.toCharArray()){if(Character.isLetter(ch)){char x=ch;if(\"aeiou\".indexOf(x)>=0)v++;else c++;}} return new int[]{v,c};",
2: "long r=1; for(int i=2;i<=n;i++)r*=i; return r;",
3: "long a=1,b=1; if(n<=1)return 1L; for(int i=2;i<n;i++){long t=a+b;a=b;b=t;} return b;",
4: "if(n<2)return false; if(n%2==0)return n==2; for(int d=3;(long)d*d<=n;d+=2)if(n%d==0)return false; return true;",
5: "long g=a,bv=b; while(bv!=0){long t=g%bv;g=bv;bv=t;} return Arrays.asList(g,g==0?0L:(a/g)*b);",
6: "if(n<0)return false; String s=Long.toString(n); long sum=0; for(char ch:s.toCharArray()){long p=1;for(int i=0;i<s.length();i++)p*=ch-'0';sum+=p;} return sum==n;",
7: "long x=n,rev=0,sum=0; do{long d=x%10;sum+=d;rev=rev*10+d;x/=10;}while(x!=0); return Arrays.asList(sum,rev);",
8: "TreeSet<Integer> values=new TreeSet<>(Collections.reverseOrder()); for(int x:nums)values.add(x); return values.size()<2?-1:values.stream().skip(1).findFirst().get();",
9: "TreeMap<Character,Integer> f=new TreeMap<>(); for(char ch:s.toCharArray())f.put(ch,f.getOrDefault(ch,0)+1); StringBuilder out=new StringBuilder(); for(Map.Entry<Character,Integer> e:f.entrySet()){if(out.length()>0)out.append(' ');out.append(e.getKey()).append(e.getValue());} return out.toString();"
},
"python": {
0: "        return s == s[::-1]",
1: "        vowels = sum(ch in 'aeiou' for ch in s)\n        consonants = sum(ch.isalpha() and ch not in 'aeiou' for ch in s)\n        return [vowels, consonants]",
2: "        result = 1\n        for value in range(2, n + 1): result *= value\n        return result",
3: "        a, b = 1, 1\n        if n <= 1: return 1\n        for _ in range(2, n): a, b = b, a + b\n        return b",
4: "        if n < 2: return False\n        if n % 2 == 0: return n == 2\n        divisor = 3\n        while divisor * divisor <= n:\n            if n % divisor == 0: return False\n            divisor += 2\n        return True",
5: "        import math\n        g = math.gcd(a, b)\n        return [g, 0 if g == 0 else abs((a // g) * b)]",
6: "        if n < 0: return False\n        digits = str(n)\n        return sum(int(ch) ** len(digits) for ch in digits) == n",
7: "        digits = str(n)\n        return [sum(int(ch) for ch in digits), int(digits[::-1])]",
8: "        unique = sorted(set(nums), reverse=True)\n        return unique[1] if len(unique) > 1 else -1",
9: "        from collections import Counter\n        counts = Counter(s)\n        return ' '.join(f'{ch}{counts[ch]}' for ch in sorted(counts))"
}
}

# Mutants are type-correct, compile, execute, and must be rejected by output checks.
WRONG = {
"c": {
0:"return 0;",1:"static int out[2]={0,0}; return (IntArray){out,2};",2:"return 0;",3:"return 0;",4:"return 0;",5:"static long long out[2]={0,0}; return (LongArray){out,2};",6:"return 0;",7:"static long long out[2]={0,0}; return (LongArray){out,2};",8:"return -1;",9:"return NULL;"
0:"return 0;",1:"static int out[2]={0,0}; return (IntArray){out,2};",2:"return 0;",3:"return 0;",4:"return 0;",5:"static long long out[2]={0,0}; return (LongArray){out,2};",6:"return 0;",7:"static long long out[2]={0,0}; return (LongArray){out,2};",8:"return -1;",9:'return "";'
},
"cpp": {
0:"return false;",1:"return {0,0};",2:"return 0;",3:"return 0;",4:"return false;",5:"return {0,0};",6:"return false;",7:"return {0,0};",8:"return -1;",9:"return string();"
},
"java": {
0:"return false;",1:"return new int[]{0,0};",2:"return 0L;",3:"return 0L;",4:"return false;",5:"return Arrays.asList(0L,0L);",6:"return false;",7:"return Arrays.asList(0L,0L);",8:"return -1;",9:"return \"wrong\";"
0:"return false;",1:"return new int[]{0,0};",2:"return 0L;",3:"return 0L;",4:"return false;",5:"return Arrays.asList(0L,0L);",6:"return false;",7:"return Arrays.asList(0L,0L);",8:"return -1;",9:'return "";'
},
"python": {
0:"        return False",1:"        return [0, 0]",2:"        return 0",3:"        return 0",4:"        return False",5:"        return [0, 0]",6:"        return False",7:"        return [0, 0]",8:"        return -1",9:"        return ''"
}
}

class _Capture:
    def send_json(self, status, payload):
        self.status, self.payload = status, payload


def _candidate_source(language, problem, body):
    source = starter(language, problem)
    if language == "python":
        import re
        source = re.sub(r"        # TODO: implement this method\n        [^\n]+", body, source, count=1)
    elif language == "c":
        ret = _split_signature(__import__("advanced_function_runner").CPP[problem][0])[0]
        source = source.replace(_c_default(ret), body, 1)
        if problem == 8:
            source = source.replace("/* Implement the typed function below.", "static int cmp_desc(const void*a,const void*b){int x=*(const int*)a,y=*(const int*)b;return (x<y)-(x>y);}\n/* Implement the typed function below.")
        if problem == 9:
            source = source.replace("#include <ctype.h>", "#include <ctype.h>\n#include <stdio.h>")
    else:
        source = __import__("re").sub(r"// TODO: implement this method(?:\n[ \t]*return [^;\n]+;)?", body, source, count=1)
    return wrap_source(language, source, problem)


def _execute(language, problem, source):
    capture = _Capture()
    Handler.run_solution(capture, language, problem, source, [(c["input"], c["output"]) for c in BANK[problem]],
                         visible_count=0, submit_mode=True)
    if capture.status != 200:
        raise AssertionError((language, problem, capture.status, capture.payload))
    return capture.payload


class ReferenceCandidateBatch01Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing = [name for name in ("gcc","g++","javac","java") if not shutil.which(name)]
        if missing:
            raise unittest.SkipTest("Missing required language toolchains: " + ", ".join(missing))

    def test_correct_candidates_accepted_for_problems_0_through_9(self):
        for problem in range(10):
            self.assertTrue(BANK[problem], f"missing fixtures for {problem}")
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, CORRECT[language][problem]))
                    self.assertEqual(result["verdict"], "Accepted", result)
                    self.assertEqual(result["passed"], result["total"])
                    self.assertEqual(result["total"], len(BANK[problem]))

    def test_wrong_candidates_rejected_for_problems_0_through_9(self):
        for problem in range(10):
            for language in LANGUAGES:
                with self.subTest(problem=problem, language=language):
                    result = _execute(language, problem, _candidate_source(language, problem, WRONG[language][problem]))
                    self.assertEqual(result["verdict"], "Wrong Answer", result)
                    self.assertLess(result["passed"], result["total"])


if __name__ == "__main__":
    unittest.main()
