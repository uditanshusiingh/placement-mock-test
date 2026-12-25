import json
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK = json.loads((ROOT / "advanced_hidden_cases.json").read_text(encoding="utf-8"))


def reference(problem, raw):
    lines = raw.splitlines()
    if problem == 0:
        s = lines[0] if lines else ""
        return "YES" if s == s[::-1] else "NO"
    if problem == 1:
        s = lines[0] if lines else ""
        vowels = sum(ch in "aeiou" for ch in s)
        consonants = sum(ch.isalpha() and ch not in "aeiou" for ch in s)
        return f"{vowels} {consonants}"
    if problem == 2:
        return str(math.factorial(int(raw.strip())))
    if problem == 3:
        n = int(raw.strip())
        a, b = 1, 1
        for _ in range(2, n):
            a, b = b, a + b
        return str(a if n == 1 else b)
    if problem == 4:
        n = int(raw.strip())
        prime = n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))
        return "YES" if prime else "NO"
    if problem == 5:
        a, b = map(int, raw.split())
        g = math.gcd(a, b)
        return f"{g} {abs(a // g * b)}"
    if problem == 6:
        n = int(raw.strip())
        digits = str(abs(n))
        return "YES" if sum(int(d) ** len(digits) for d in digits) == n else "NO"
    if problem == 7:
        n = int(raw.strip())
        return f"{sum(map(int, str(n)))} {int(str(n)[::-1])}"
    if problem == 8:
        values = list(map(int, lines[1].split()))
        unique = sorted(set(values), reverse=True)
        return str(unique[1] if len(unique) > 1 else -1)
    if problem == 9:
        from collections import Counter
        counts = Counter(lines[0])
        return " ".join(f"{ch}{counts[ch]}" for ch in sorted(counts))
    if problem == 10:
        return "YES" if sorted(lines[0]) == sorted(lines[1]) else "NO"
    if problem == 11:
        n, k = map(int, lines[0].split())
        values = list(map(int, lines[1].split()))
        k %= n
        return " ".join(map(str, values[k:] + values[:k]))
    if problem == 12:
        n = int(lines[0])
        values = list(map(int, lines[1].split())) if len(lines) > 1 else []
        return str(n * (n + 1) // 2 - sum(values))
    if problem == 13:
        _, target = map(int, lines[0].split())
        values = list(map(int, lines[1].split()))
        seen = set()
        for value in values:
            if target - value in seen:
                return "YES"
            seen.add(value)
        return "NO"
    if problem == 14:
        values = list(map(int, lines[1].split()))
        best = current = values[0]
        for value in values[1:]:
            current = max(value, current + value)
            best = max(best, current)
        return str(best)
    if problem == 15:
        return bin(int(raw.strip()))[2:]
    if problem == 16:
        n = int(raw.strip())
        rows, row = [], [1]
        for _ in range(n):
            rows.append(" ".join(map(str, row)))
            row = [1] + [row[i - 1] + row[i] for i in range(1, len(row))] + [1]
        return "\n".join(rows)
    if problem == 17:
        tokens = list(map(int, raw.split()))
        n = tokens[0]
        matrix = [tokens[1 + i*n:1 + (i+1)*n] for i in range(n)]
        return f"{sum(matrix[i][i] for i in range(n))} {sum(matrix[i][n-1-i] for i in range(n))}"
    if problem == 18:
        words = lines[0].split()
        return f"{len(words)} {max(words, key=len)}"
    if problem == 19:
        values = list(map(int, lines[1].split()))
        seen, result = set(), []
        for value in values:
            if value not in seen:
                seen.add(value)
                result.append(value)
        return " ".join(map(str, result))
    if problem == 20:
        s = lines[0]
        pairs, stack = {")": "(", "]": "[", "}": "{"}, []
        for ch in s:
            if ch in "([{":
                stack.append(ch)
            elif not stack or stack.pop() != pairs.get(ch):
                return "NO"
        return "YES" if not stack else "NO"
    if problem == 21:
        values, s, total = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}, raw.strip(), 0
        for i, ch in enumerate(s):
            total += -values[ch] if i + 1 < len(s) and values[ch] < values[s[i+1]] else values[ch]
        return str(total)
    if problem == 22:
        n, target = map(int, lines[0].split())
        values, lo, hi = list(map(int, lines[1].split())), 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if values[mid] < target:
                lo = mid + 1
            else:
                hi = mid
        return str(lo + 1 if lo < n and values[lo] == target else -1)
    if problem == 23:
        values, swaps = list(map(int, lines[1].split())), 0
        for end in range(len(values)-1, 0, -1):
            for i in range(end):
                if values[i] > values[i+1]:
                    values[i], values[i+1] = values[i+1], values[i]
                    swaps += 1
        return str(swaps)
    if problem == 24:
        n, words = int(lines[0]), lines[1:]
        prefix = words[0]
        for word in words[1:n]:
            while not word.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return "-1"
        return prefix or "-1"

    if problem == 25:
        n, target = map(int, lines[0].split())
        values = list(map(int, lines[1].split()))
        for i in range(n):
            for j in range(i+1, n):
                if values[i] + values[j] == target: return f"{i} {j}"
        return ""
    if problem == 26:
        values = list(map(int, lines[1].split()))
        return "true" if len(values) != len(set(values)) else "false"
    if problem == 27:
        return "true" if sorted(lines[0]) == sorted(lines[1]) else "false"
    if problem == 28:
        n = int(lines[0]); groups, keys = {}, []
        for word in lines[1:1+n]:
            key = "".join(sorted(word))
            if key not in groups: groups[key] = []; keys.append(key)
            groups[key].append(word)
        return "\n".join(" ".join(groups[key]) for key in keys)
    if problem == 29:
        from collections import Counter
        _, k = map(int, lines[0].split()); counts = Counter(map(int, lines[1].split()))
        return " ".join(map(str, sorted(counts, key=lambda x: (-counts[x], x))[:k]))
    if problem == 30:
        values = list(map(int, lines[1].split()))
        return " ".join(str(math.prod(values[:i]+values[i+1:])) for i in range(len(values)))
    if problem == 31:
        values = set(map(int, lines[1].split())); best = 0
        for value in values:
            if value-1 not in values:
                length = 1
                while value+length in values: length += 1
                best = max(best, length)
        return str(best)
    if problem == 32:
        n, target = map(int, lines[0].split()); values = list(map(int, lines[1].split()))
        return str(values.index(target) if target in values else -1)
    if problem == 33:
        rows, cols, target = map(int, lines[0].split())
        values = [int(x) for line in lines[1:1+rows] for x in line.split()]
        return "YES" if target in values else "NO"
    if problem == 34:
        _, hours = map(int, lines[0].split()); piles = list(map(int, lines[1].split()))
        lo, hi = 1, max(piles)
        while lo < hi:
            mid = (lo+hi)//2
            if sum((p+mid-1)//mid for p in piles) <= hours: hi = mid
            else: lo = mid+1
        return str(lo)
    if problem == 35:
        return str(min(map(int, lines[1].split())))
    if problem == 36:
        _, target = map(int, lines[0].split()); values = list(map(int, lines[1].split()))
        return str(values.index(target) if target in values else -1)
    if problem == 37:
        q = int(lines[0]); store, out = {}, []
        for line in lines[1:1+q]:
            p = line.split()
            if p[0] == "set": store.setdefault(p[1], []).append((int(p[3]), p[2]))
            else:
                vals = [v for ts,v in store.get(p[1],[]) if ts <= int(p[2])]
                out.append(vals[-1] if vals else "-1")
        return "\n".join(out)
    if problem == 38:
        n,m = map(int, lines[0].split())
        a = list(map(int, lines[1].split())) if n else []
        b = list(map(int, lines[2].split())) if m else []
        merged = sorted(a+b); mid = len(merged)//2
        med = float(merged[mid]) if len(merged)%2 else (merged[mid-1]+merged[mid])/2
        return str(int(med)) if med.is_integer() else str(med)
    if problem == 39:
        s = "".join(ch.lower() for ch in lines[0] if ch.isalnum())
        return "true" if s == s[::-1] else "false"
    if problem == 40:
        n,target = map(int,lines[0].split()); values=list(map(int,lines[1].split()))
        for i in range(n):
            for j in range(i+1,n):
                if values[i]+values[j]==target: return f"{i+1} {j+1}"
        return ""
    if problem == 41:
        values=sorted(map(int,lines[1].split())); triplets=set()
        for i in range(len(values)):
            l,r=i+1,len(values)-1
            while l<r:
                total=values[i]+values[l]+values[r]
                if total==0: triplets.add((values[i],values[l],values[r])); l+=1; r-=1
                elif total<0: l+=1
                else: r-=1
        return "\n".join(" ".join(map(str,x)) for x in sorted(triplets))
    if problem == 42:
        h=list(map(int,lines[1].split())); l,r,best=0,len(h)-1,0
        while l<r:
            best=max(best,min(h[l],h[r])*(r-l))
            if h[l]<h[r]: l+=1
            else: r-=1
        return str(best)
    if problem == 43:
        h=list(map(int,lines[1].split())); l,r,lm,rm,w=0,len(h)-1,0,0,0
        while l<r:
            if h[l]<=h[r]: lm=max(lm,h[l]); w+=lm-h[l]; l+=1
            else: rm=max(rm,h[r]); w+=rm-h[r]; r-=1
        return str(w)
    if problem == 44:
        s=lines[0]; pairs={")":"(","]":"[","}":"{"}; stack=[]
        for ch in s:
            if ch in "([{": stack.append(ch)
            elif not stack or stack.pop()!=pairs.get(ch): return "false"
        return "true" if not stack else "false"
    if problem == 45:
        q=int(lines[0]); stack=[]; out=[]
        for line in lines[1:1+q]:
            p=line.split()
            if p[0]=="push": stack.append(int(p[1]))
            elif p[0]=="pop": stack.pop()
            elif p[0]=="top": out.append(str(stack[-1]))
            elif p[0]=="getMin": out.append(str(min(stack)))
        return "\n".join(out)
    if problem == 46:
        stack=[]
        for token in lines[1].split():
            if token in {"+","-","*","/"}:
                b,a=stack.pop(),stack.pop()
                v=a+b if token=="+" else a-b if token=="-" else a*b if token=="*" else int(a/b)
                stack.append(v)
            else: stack.append(int(token))
        return str(stack[-1])
    if problem == 47:
        n=int(raw.strip()); out=[]
        def visit(s,o,c):
            if len(s)==2*n: out.append(s); return
            if o<n: visit(s+"(",o+1,c)
            if c<o: visit(s+")",o,c+1)
        visit("",0,0)
        return "\n".join(out)
    if problem == 48:
        vals=list(map(int,lines[1].split())); ans=[0]*len(vals); st=[]
        for i,v in enumerate(vals):
            while st and vals[st[-1]]<v:
                j=st.pop(); ans[j]=i-j
            st.append(i)
        return " ".join(map(str,ans))
    if problem == 49:
        n,target=map(int,lines[0].split()); pos=list(map(int,lines[1].split())); speed=list(map(int,lines[2].split()))
        cars=sorted(zip(pos,speed),reverse=True); fleets=0; last=-1
        for p,s in cars:
            tm=(target-p)/s
            if tm>last: fleets+=1; last=tm
        return str(fleets)
    if problem == 50:
        h=list(map(int,lines[1].split())); st=[]; best=0
        for i,v in enumerate(h+[0]):
            start=i
            while st and st[-1][1]>v:
                idx,old=st.pop(); best=max(best,old*(i-idx)); start=idx
            st.append((start,v))
        return str(best)
    if problem == 51:
        p=list(map(int,lines[1].split())); low=p[0]; best=0
        for v in p[1:]: best=max(best,v-low); low=min(low,v)
        return str(best)
    if problem == 52:
        s=lines[0] if lines else ""; last={}; left=best=0
        for i,ch in enumerate(s):
            if ch in last and last[ch]>=left: left=last[ch]+1
            last[ch]=i; best=max(best,i-left+1)
        return str(best)
    if problem == 53:
        s=lines[0]; k=int(lines[1]); counts={}; left=maxc=best=0
        for right,ch in enumerate(s):
            counts[ch]=counts.get(ch,0)+1; maxc=max(maxc,counts[ch])
            while right-left+1-maxc>k:
                counts[s[left]]-=1; left+=1
            best=max(best,right-left+1)
        return str(best)
    if problem == 54:
        from collections import Counter
        a,b=lines[0],lines[1]; need=Counter(a)
        return "true" if any(Counter(b[i:i+len(a)])==need for i in range(len(b)-len(a)+1)) else "false"
    if problem == 55:
        from collections import Counter
        s,t=lines[0],lines[1]; need=Counter(t); have={}; left=formed=0; required=len(need); best=None
        for right,ch in enumerate(s):
            have[ch]=have.get(ch,0)+1
            if ch in need and have[ch]==need[ch]: formed+=1
            while formed==required:
                if best is None or right-left+1<best[0]: best=(right-left+1,left,right)
                drop=s[left]; have[drop]-=1
                if drop in need and have[drop]<need[drop]: formed-=1
                left+=1
        return "" if best is None else s[best[1]:best[2]+1]
    if problem == 56:
        n,k=map(int,lines[0].split()); vals=list(map(int,lines[1].split()))
        return " ".join(str(max(vals[i:i+k])) for i in range(n-k+1))
    if problem == 57:
        n=int(lines[0]); intervals=[list(map(int,x.split())) for x in lines[1:1+n]]; intervals.append(list(map(int,lines[1+n].split())))
        intervals.sort(); merged=[]
        for a,b in intervals:
            if not merged or a>merged[-1][1]: merged.append([a,b])
            else: merged[-1][1]=max(merged[-1][1],b)
        return "\n".join(f"{a} {b}" for a,b in merged)
    if problem == 58:
        n=int(lines[0]); intervals=sorted([list(map(int,x.split())) for x in lines[1:1+n]]); merged=[]
        for a,b in intervals:
            if not merged or a>merged[-1][1]: merged.append([a,b])
            else: merged[-1][1]=max(merged[-1][1],b)
        return "\n".join(f"{a} {b}" for a,b in merged)
    if problem == 59:
        n=int(lines[0]); intervals=sorted(([list(map(int,x.split())) for x in lines[1:1+n]]),key=lambda x:x[1]); removed=0; end=-float("inf")
        for a,b in intervals:
            if a<end: removed+=1
            else: end=b
        return str(removed)
    if problem == 60:
        n=int(lines[0]); points=sorted(([list(map(int,x.split())) for x in lines[1:1+n]]),key=lambda x:x[1]); arrows=0; end=-float("inf")
        for a,b in points:
            if a>end: arrows+=1; end=b
        return str(arrows)
    if problem == 61:
        n,m=map(int,lines[0].split()); a=[list(map(int,x.split())) for x in lines[1:1+n]]; b=[list(map(int,x.split())) for x in lines[1+n:1+n+m]]
        i=j=0; out=[]
        while i<n and j<m:
            lo,hi=max(a[i][0],b[j][0]),min(a[i][1],b[j][1])
            if lo<=hi: out.append(f"{lo} {hi}")
            if a[i][1]<b[j][1]: i+=1
            else: j+=1
        return "\n".join(out)
    if problem == 62:
        vals=list(map(int,lines[1].split())); best=cur=vals[0]
        for v in vals[1:]: cur=max(v,cur+v); best=max(best,cur)
        return str(best)


    if problem == 63:
        nums=list(map(int,lines[1].split())); far=0
        for i,jump in enumerate(nums):
            if i>far: return "false"
            far=max(far,i+jump)
        return "true"
    if problem == 64:
        nums=list(map(int,lines[1].split()))
        if len(nums)<=1: return "0"
        jumps=end=far=0
        for i in range(len(nums)-1):
            far=max(far,i+nums[i])
            if i==end: jumps+=1; end=far
        return str(jumps)
    if problem == 65:
        n=int(lines[0]); gas=list(map(int,lines[1].split())); cost=list(map(int,lines[2].split()))
        if sum(gas)<sum(cost): return "-1"
        start=total=0
        for i in range(n):
            total+=gas[i]-cost[i]
            if total<0: start=i+1; total=0
        return str(start)
    if problem == 66:
        n,k=map(int,lines[0].split()); from collections import Counter
        counts=Counter(map(int,lines[1].split()))
        for start in sorted(counts):
            while counts[start]>0:
                for x in range(start,start+k):
                    if counts[x]<=0: return "false"
                    counts[x]-=1
        return "true"
    if problem == 67:
        s=lines[0]; last={ch:i for i,ch in enumerate(s)}; out=[]; start=end=0
        for i,ch in enumerate(s):
            end=max(end,last[ch])
            if i==end: out.append(str(end-start+1)); start=i+1
        return " ".join(out)


    if problem == 68:
        n=int(lines[0]); values=list(map(int,lines[1].split())) if n else []
        return " ".join(map(str,values[::-1]))
    if problem == 69:
        n,m=map(int,lines[0].split()); a=list(map(int,lines[1].split())) if n else []; b=list(map(int,lines[2].split())) if m else []
        return " ".join(map(str,sorted(a+b)))
    if problem == 70:
        n,pos=map(int,lines[0].split())
        return "true" if n>0 and pos>=0 else "false"
    if problem == 71:
        vals=list(map(int,lines[1].split())); out=[]; l=0; r=len(vals)-1
        while l<=r:
            out.append(vals[l]); l+=1
            if l<=r: out.append(vals[r]); r-=1
        return " ".join(map(str,out))
    if problem == 72:
        n,k=map(int,lines[0].split()); vals=list(map(int,lines[1].split()))
        if 1<=k<=n: vals.pop(n-k)
        return " ".join(map(str,vals))
    if problem == 73:
        n=int(lines[0]); vals=[tuple(map(int,line.split())) for line in lines[1:1+n]]
        return " ".join(f"{v}:{p if 0<=p<n else -1}" for v,p in vals)
    if problem == 74:
        n,m=map(int,lines[0].split()); a=list(map(int,lines[1].split())); b=list(map(int,lines[2].split()))
        carry=0; out=[]; i=j=0
        while i<n or j<m or carry:
            total=carry+(a[i] if i<n else 0)+(b[j] if j<m else 0)
            out.append(total%10); carry=total//10; i+=1; j+=1
        return " ".join(map(str,out))
    if problem == 75:
        from collections import OrderedDict
        cap,q=map(int,lines[0].split()); cache=OrderedDict(); out=[]
        for line in lines[1:1+q]:
            p=line.split()
            if p[0]=="put":
                key,value=int(p[1]),int(p[2])
                if key in cache: del cache[key]
                cache[key]=value
                if len(cache)>cap: cache.popitem(last=False)
            else:
                key=int(p[1])
                if key not in cache: out.append("-1")
                else:
                    value=cache.pop(key); cache[key]=value; out.append(str(value))
        return " ".join(out)
    if problem == 76:
        k=int(lines[0]); vals=[]; cursor=1
        for _ in range(k):
            n=int(lines[cursor]); cursor+=1
            if n: vals.extend(map(int,lines[cursor].split()))
            cursor+=1
        return " ".join(map(str,sorted(vals)))
    if problem == 77:
        n,k=map(int,lines[0].split()); vals=list(map(int,lines[1].split())); out=[]
        for i in range(0,n,k):
            group=vals[i:i+k]
            out.extend(group[::-1] if len(group)==k else group)
        return " ".join(map(str,out))
    if problem == 78:
        value=0
        for x in map(int,lines[1].split()): value^=x
        return str(value)
    if problem == 79:
        return str(int(raw.strip()).bit_count())
    if problem == 80:
        n=int(raw.strip())
        return " ".join(str(i.bit_count()) for i in range(n+1))
    if problem == 81:
        a,b=map(int,raw.split())
        return str(a+b)

    raise AssertionError(f"No independent oracle for problem {problem}")


class HiddenFixtureReferenceTests(unittest.TestCase):
    def test_every_fixture_for_first_25_problems_matches_reference(self):
        for problem in range(82):
            self.assertTrue(BANK[problem], f"problem {problem} has no hidden fixtures")
            for case_number, case in enumerate(BANK[problem], 1):
                with self.subTest(problem=problem, case=case_number, kind=case.get("kind")):
                    self.assertEqual(reference(problem, case["input"]), case["output"])

    def test_fixture_categories_and_size_limits(self):
        for problem in range(82):
            kinds = {case.get("kind") for case in BANK[problem]}
            self.assertTrue(kinds, f"problem {problem} has no classified fixture")
            for case in BANK[problem]:
                self.assertLessEqual(len(case["input"]), 16_000)
                self.assertLessEqual(len(case["output"]), 16_000)


if __name__ == "__main__":
    unittest.main()
