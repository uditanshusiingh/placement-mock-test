import json
import math
import unittest
import sys
from pathlib import Path

sys.setrecursionlimit(10000)

ROOT = Path(__file__).resolve().parents[1]
BANK = json.loads((ROOT / "advanced_hidden_cases.json").read_text(encoding="utf-8"))



def parse_level_tree(tokens):
    if not tokens or tokens[0] == "null":
        return None
    root = {"v": int(tokens[0]), "l": None, "r": None}
    queue, cursor = [root], 1
    for node in queue:
        for side in ("l", "r"):
            if cursor < len(tokens) and tokens[cursor] != "null":
                child = {"v": int(tokens[cursor]), "l": None, "r": None}
                node[side] = child
                queue.append(child)
            cursor += 1
            if cursor >= len(tokens):
                break
        if cursor >= len(tokens):
            break
    return root


def tree_levels(root):
    if root is None:
        return []
    queue, out = [root], []
    while queue:
        row, next_queue = [], []
        for node in queue:
            row.append(node["v"])
            if node["l"] is not None: next_queue.append(node["l"])
            if node["r"] is not None: next_queue.append(node["r"])
        out.append(row)
        queue = next_queue
    return out


def tree_equal(a, b):
    if a is None or b is None:
        return a is b
    return a["v"] == b["v"] and tree_equal(a["l"], b["l"]) and tree_equal(a["r"], b["r"])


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


    if problem == 82:
        n=int(lines[0]); vals=list(map(int,lines[1].split())) if n else []
        out=[]
        if n:
            queue=[0]
            while queue:
                i=queue.pop(0)
                out.append(vals[i])
                left,right=2*i+2,2*i+1
                if left<n: queue.append(left)
                if right<n: queue.append(right)
        return " ".join(map(str,out))
    if problem in {83,84,85,91,92,95}:
        root=parse_level_tree(lines[0].split())
        if problem == 83:
            def depth(node):
                return 0 if node is None else 1+max(depth(node["l"]),depth(node["r"]))
            return str(depth(root))
        if problem == 84:
            best=[0]
            def height(node):
                if node is None: return 0
                l,r=height(node["l"]),height(node["r"])
                best[0]=max(best[0],l+r)
                return 1+max(l,r)
            height(root); return str(best[0])
        if problem == 85:
            def balanced(node):
                if node is None: return 0
                l,r=balanced(node["l"]),balanced(node["r"])
                if l<0 or r<0 or abs(l-r)>1: return -1
                return 1+max(l,r)
            return "true" if balanced(root)>=0 else "false"
        if problem == 91:
            def good(node, mx):
                if node is None: return 0
                ok=int(node["v"]>=mx)
                return ok+good(node["l"],max(mx,node["v"]))+good(node["r"],max(mx,node["v"]))
            return str(good(root,root["v"])) if root else "0"
        if problem == 92:
            def valid(node, lo, hi):
                if node is None: return True
                return lo<node["v"]<hi and valid(node["l"],lo,node["v"]) and valid(node["r"],node["v"],hi)
            return "true" if valid(root,-float("inf"),float("inf")) else "false"
        if problem == 95:
            best=[-float("inf")]
            def gain(node):
                if node is None: return 0
                l=max(0,gain(node["l"])); r=max(0,gain(node["r"]))
                best[0]=max(best[0],node["v"]+l+r)
                return node["v"]+max(l,r)
            gain(root); return str(int(best[0]))
    if problem == 86:
        a=parse_level_tree(lines[0].split()); b=parse_level_tree(lines[1].split())
        return "true" if tree_equal(a,b) else "false"
    if problem == 87:
        root=parse_level_tree(lines[0].split()); sub=parse_level_tree(lines[1].split())
        def contains(node, target):
            if target is None: return True
            if node is None: return False
            return tree_equal(node,target) or contains(node["l"],target) or contains(node["r"],target)
        return "true" if contains(root,sub) else "false"
    if problem == 88:
        root=parse_level_tree(lines[0].split()); p,q=map(int,lines[1].split())
        node=root
        while node and not (min(p,q)<=node["v"]<=max(p,q)):
            node=node["l"] if max(p,q)<node["v"] else node["r"]
        return str(node["v"])
    if problem == 89:
        root=parse_level_tree(lines[0].split())
        return "\n".join(" ".join(map(str,row)) for row in tree_levels(root))
    if problem == 90:
        root=parse_level_tree(lines[0].split())
        return " ".join(str(row[-1]) for row in tree_levels(root))
    if problem == 93:
        root=parse_level_tree(lines[0].split()); k=int(lines[1])
        vals=[]
        def inorder(node):
            if node:
                inorder(node["l"]); vals.append(node["v"]); inorder(node["r"])
        inorder(root); return str(vals[k-1])
    if problem == 94:
        n=int(lines[0]); pre=list(map(int,lines[1].split())); ino=list(map(int,lines[2].split()))
        pos={v:i for i,v in enumerate(ino)}
        def build(lo,hi,index):
            if lo>=hi: return None,index
            value=pre[index]; index+=1; mid=pos[value]
            node={"v":value,"l":None,"r":None}
            node["l"],index=build(lo,mid,index)
            node["r"],index=build(mid+1,hi,index)
            return node,index
        root,_=build(0,n,0)
        return " ".join(str(v) for row in tree_levels(root) for v in row)
    if problem == 96:
        root=parse_level_tree(lines[0].split())
        if root is None: return "null\n"
        tokens=[]; queue=[root]
        while queue:
            node=queue.pop(0)
            if node is None: tokens.append("null")
            else:
                tokens.append(str(node["v"])); queue.extend([node["l"],node["r"]])
        while tokens and tokens[-1]=="null": tokens.pop()
        flat=[str(v) for row in tree_levels(root) for v in row]
        return ",".join(tokens)+"\n"+" ".join(flat)
    if problem == 97:
        first=list(map(int,lines[0].split())); k=first[0]; values=first[1:]; out=[]
        for value in map(int,lines[1].split()):
            values.append(value)
            ordered=sorted(values,reverse=True)
            out.append(str(ordered[k-1]) if len(ordered)>=k else "-1")
        return " ".join(out)
    if problem == 98:
        import heapq
        stones=list(map(int,lines[1].split())); heap=[-x for x in stones]; heapq.heapify(heap)
        while len(heap)>1:
            a=-heapq.heappop(heap); b=-heapq.heappop(heap)
            if a!=b: heapq.heappush(heap,-(a-b))
        return str(-heap[0] if heap else 0)
    if problem == 99:
        n=int(lines[0]); points=[tuple(map(int,x.split())) for x in lines[1:1+n]]; k=int(lines[1+n])
        chosen=sorted(points,key=lambda p:p[0]*p[0]+p[1]*p[1])[:k]
        return "\n".join(f"{x} {y}" for x,y in chosen)
    if problem == 100:
        n=int(lines[0]); values=list(map(int,lines[1].split())); k=int(lines[2])
        return str(sorted(values,reverse=True)[k-1])


    if problem == 101:
        from collections import Counter
        tasks=lines[0].split(); cooldown=int(lines[1]); counts=Counter(tasks); top=max(counts.values()); tied=sum(v==top for v in counts.values())
        return str(max(len(tasks),(top-1)*(cooldown+1)+tied))
    if problem == 102:
        q=int(lines[0]); tweets=[]; follows={}; out=[]
        for timestamp,line in enumerate(lines[1:1+q]):
            op,user,arg=map(int,line.split())
            if op==1: tweets.append((timestamp,user,arg))
            elif op==2:
                visible={user}|follows.get(user,set())
                feed=[tweet for _,owner,tweet in sorted(tweets,reverse=True) if owner in visible][:10]
                out.append(" ".join(map(str,feed)))
            elif op==3: follows.setdefault(user,set()).add(arg)
            elif op==4: follows.setdefault(user,set()).discard(arg)
        return "\n".join(out)
    if problem == 103:
        import statistics
        q=int(lines[0]); values=[]; out=[]
        for line in lines[1:1+q]:
            op,value=map(int,line.split())
            if op==1: values.append(value)
            elif op==2:
                ordered=sorted(values); n=len(ordered)
                med=float(ordered[n//2]) if n%2 else (ordered[n//2-1]+ordered[n//2])/2
                out.append(str(int(med)) if med.is_integer() else str(med))
        return "\n".join(out)
    if problem == 104:
        n=int(lines[0]); vals=list(map(int,lines[1].split())) if n else []
        out=[]
        for mask in range(1<<n):
            row=[vals[i] for i in range(n) if mask>>i&1]
            out.append(tuple(row))
        out.sort()
        return "\n".join(" ".join(map(str,row)) if row else "#" for row in out)
    if problem == 105:
        n=int(lines[0]); cand=sorted(map(int,lines[1].split())); target=int(lines[2]); out=[]
        def go(i,rem,row):
            if rem==0: out.append(tuple(row)); return
            for j in range(i,n):
                if cand[j]>rem: break
                go(j,rem-cand[j],row+[cand[j]])
        go(0,target,[])
        return "\n".join(" ".join(map(str,row)) for row in sorted(out))
    if problem == 106:
        import itertools
        n=int(lines[0]); vals=list(map(int,lines[1].split()))
        return "\n".join(" ".join(map(str,row)) for row in sorted(itertools.permutations(vals)))
    if problem == 107:
        n=int(lines[0]); vals=sorted(map(int,lines[1].split())); out=set()
        for mask in range(1<<n):
            out.add(tuple(vals[i] for i in range(n) if mask>>i&1))
        return "\n".join(" ".join(map(str,row)) if row else "#" for row in sorted(out))
    if problem == 108:
        vals=sorted(map(int,lines[0].split())); target=int(lines[1]); out=[]
        def go(i,rem,row):
            if rem==0: out.append(tuple(row)); return
            for j in range(i,len(vals)):
                if j>i and vals[j]==vals[j-1]: continue
                if vals[j]>rem: break
                go(j+1,rem-vals[j],row+[vals[j]])
        go(0,target,[])
        return "\n".join(" ".join(map(str,row)) for row in out)
    if problem == 109:
        m,n=map(int,lines[0].split()); board=[list(x) for x in lines[1:1+m]]; word=lines[1+m]
        def dfs(r,c,i):
            if i==len(word): return True
            if r<0 or r>=m or c<0 or c>=n or board[r][c]!=word[i]: return False
            ch=board[r][c]; board[r][c]="#"
            found=dfs(r+1,c,i+1) or dfs(r-1,c,i+1) or dfs(r,c+1,i+1) or dfs(r,c-1,i+1)
            board[r][c]=ch
            return found
        return "true" if any(dfs(r,c,0) for r in range(m) for c in range(n)) else "false"
    if problem == 110:
        s=raw.strip(); out=[]
        def go(i,row):
            if i==len(s): out.append(" ".join(row)); return
            for j in range(i+1,len(s)+1):
                part=s[i:j]
                if part==part[::-1]: go(j,row+[part])
        go(0,[])
        return "\n".join(out)
    if problem == 111:
        digits=raw.strip(); mapping=["","","abc","def","ghi","jkl","mno","pqrs","tuv","wxyz"]; out=[""]
        for digit in digits: out=[prefix+ch for prefix in out for ch in mapping[int(digit)]]
        return "\n".join(out)
    if problem == 112:
        n=int(raw.strip()); out=[]; cols=set(); d1=set(); d2=set(); board=["."*n for _ in range(n)]
        def go(r):
            if r==n: out.append(" ".join(board)); return
            for c in range(n):
                if c in cols or r-c in d1 or r+c in d2: continue
                cols.add(c); d1.add(r-c); d2.add(r+c); board[r]="."*c+"Q"+"."*(n-c-1)
                go(r+1)
                cols.remove(c); d1.remove(r-c); d2.remove(r+c)
        go(0)
        return "\n".join(out)
    if problem == 113:
        q=int(lines[0]); root={}; out=[]
        for line in lines[1:1+q]:
            op,word=line.split()
            if op=="insert":
                node=root
                for ch in word: node=node.setdefault(ch,{})
                node["$"]=True
            else:
                node=root
                for ch in word:
                    if ch not in node: node=None; break
                    node=node[ch]
                out.append("true" if node is not None and (op=="startsWith" or "$" in node) else "false")
        return "\n".join(out)
    if problem == 114:
        q=int(lines[0]); words=set(); out=[]
        for line in lines[1:1+q]:
            op,pattern=line.split()
            if op=="addWord": words.add(pattern)
            else:
                found=any(len(w)==len(pattern) and all(p=="." or p==c for p,c in zip(pattern,w)) for w in words)
                out.append("true" if found else "false")
        return "\n".join(out)
    if problem == 115:
        m,n=map(int,lines[0].split()); board=[list(x) for x in lines[1:1+m]]; count=int(lines[1+m]); words=lines[2+m:2+m+count]; found=[]
        for word in words:
            def dfs(r,c,i):
                if i==len(word): return True
                if r<0 or r>=m or c<0 or c>=n or board[r][c]!=word[i]: return False
                ch=board[r][c]; board[r][c]="#"
                ok=dfs(r+1,c,i+1) or dfs(r-1,c,i+1) or dfs(r,c+1,i+1) or dfs(r,c-1,i+1)
                board[r][c]=ch
                return ok
            if any(dfs(r,c,0) for r in range(m) for c in range(n)): found.append(word)
        return "\n".join(found)


    if problem == 116:
        m,n=map(int,lines[0].split()); grid=[list(x) for x in lines[1:1+m]]; seen=set(); islands=0
        for r in range(m):
            for c in range(n):
                if grid[r][c]=="1" and (r,c) not in seen:
                    islands+=1; stack=[(r,c)]; seen.add((r,c))
                    while stack:
                        x,y=stack.pop()
                        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                            nx,ny=x+dx,y+dy
                            if 0<=nx<m and 0<=ny<n and grid[nx][ny]=="1" and (nx,ny) not in seen:
                                seen.add((nx,ny)); stack.append((nx,ny))
        return str(islands)
    if problem == 117:
        n=int(lines[0]); adj=[]
        for line in lines[1:1+n]:
            p=list(map(int,line.split())); adj.append(p[1:])
        return "\n".join(" ".join(map(str,row)) for row in adj)
    if problem == 118:
        m,n=map(int,lines[0].split()); grid=[list(map(int,x.split())) for x in lines[1:1+m]]; seen=set(); best=0
        for r in range(m):
            for c in range(n):
                if grid[r][c] and (r,c) not in seen:
                    area=0; stack=[(r,c)]; seen.add((r,c))
                    while stack:
                        x,y=stack.pop(); area+=1
                        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                            nx,ny=x+dx,y+dy
                            if 0<=nx<m and 0<=ny<n and grid[nx][ny] and (nx,ny) not in seen:
                                seen.add((nx,ny)); stack.append((nx,ny))
                    best=max(best,area)
        return str(best)
    if problem == 119:
        m,n=map(int,lines[0].split()); h=[list(map(int,x.split())) for x in lines[1:1+m]]
        def reach(starts):
            seen=set(starts); stack=list(starts)
            while stack:
                r,c=stack.pop()
                for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                    x,y=r+dr,c+dc
                    if 0<=x<m and 0<=y<n and (x,y) not in seen and h[x][y]>=h[r][c]:
                        seen.add((x,y)); stack.append((x,y))
            return seen
        pac=[(0,c) for c in range(n)]+[(r,0) for r in range(m)]
        atl=[(m-1,c) for c in range(n)]+[(r,n-1) for r in range(m)]
        both=sorted(reach(pac)&reach(atl))
        return "\n".join(f"{r} {c}" for r,c in both)
    if problem == 120:
        m,n=map(int,lines[0].split()); board=[list(x.split()) for x in lines[1:1+m]]; safe=set(); stack=[]
        for r in range(m):
            for c in range(n):
                if (r in (0,m-1) or c in (0,n-1)) and board[r][c]=="O":
                    safe.add((r,c)); stack.append((r,c))
        while stack:
            r,c=stack.pop()
            for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                x,y=r+dr,c+dc
                if 0<=x<m and 0<=y<n and board[x][y]=="O" and (x,y) not in safe:
                    safe.add((x,y)); stack.append((x,y))
        return "\n".join(" ".join("O" if board[r][c]=="O" and (r,c) in safe else "X" if board[r][c]=="O" else board[r][c] for c in range(n)) for r in range(m))
    if problem == 121:
        from collections import deque
        m,n=map(int,lines[0].split()); grid=[list(map(int,x.split())) for x in lines[1:1+m]]; q=deque(); fresh=0
        for r in range(m):
            for c in range(n):
                if grid[r][c]==2:q.append((r,c,0))
                elif grid[r][c]==1:fresh+=1
        elapsed=0
        while q:
            r,c,t=q.popleft(); elapsed=max(elapsed,t)
            for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                x,y=r+dr,c+dc
                if 0<=x<m and 0<=y<n and grid[x][y]==1:
                    grid[x][y]=2; fresh-=1; q.append((x,y,t+1))
        return str(elapsed if fresh==0 else -1)
    if problem == 122:
        n,m=map(int,lines[0].split()); graph=[[] for _ in range(n)]; indeg=[0]*n
        for line in lines[1:1+m]:
            course,pre=map(int,line.split()); graph[pre].append(course); indeg[course]+=1
        q=[i for i,x in enumerate(indeg) if x==0]; count=0
        while q:
            x=q.pop(); count+=1
            for y in graph[x]:
                indeg[y]-=1
                if indeg[y]==0:q.append(y)
        return "true" if count==n else "false"
    if problem == 123:
        import heapq
        n,m=map(int,lines[0].split()); graph=[[] for _ in range(n)]; indeg=[0]*n
        for line in lines[1:1+m]:
            course,pre=map(int,line.split()); graph[pre].append(course); indeg[course]+=1
        q=[i for i,x in enumerate(indeg) if x==0]; heapq.heapify(q); out=[]
        while q:
            x=heapq.heappop(q); out.append(x)
            for y in graph[x]:
                indeg[y]-=1
                if indeg[y]==0:heapq.heappush(q,y)
        return " ".join(map(str,out)) if len(out)==n else ""
    if problem == 124:
        from collections import deque
        begin,end,n=lines[0].split(); words=set(lines[1].split())
        if end not in words:return "0"
        q=deque([(begin,1)]); seen={begin}
        while q:
            word,dist=q.popleft()
            if word==end:return str(dist)
            for i in range(len(word)):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    nxt=word[:i]+ch+word[i+1:]
                    if nxt in words and nxt not in seen:
                        seen.add(nxt); q.append((nxt,dist+1))
        return "0"
    if problem == 125:
        import heapq
        n,m,src=map(int,lines[0].split()); graph=[[] for _ in range(n+1)]
        for line in lines[1:1+m]:
            a,b,w=map(int,line.split()); graph[a].append((b,w))
        dist=[float("inf")]*(n+1); dist[src]=0; q=[(0,src)]
        while q:
            cost,u=heapq.heappop(q)
            if cost!=dist[u]:continue
            for v,w in graph[u]:
                if cost+w<dist[v]:dist[v]=cost+w; heapq.heappush(q,(dist[v],v))
        ans=max(dist[1:])
        return str(int(ans)) if ans<float("inf") else "-1"
    if problem == 126:
        n=int(lines[0]); pts=[tuple(map(int,x.split())) for x in lines[1:1+n]]
        if n<=1:return "0"
        used=[False]*n; best=[float("inf")]*n; best[0]=0; total=0
        for _ in range(n):
            u=min((best[i],i) for i in range(n) if not used[i])[1]; used[u]=True; total+=best[u]
            for v in range(n):
                if not used[v]:
                    w=abs(pts[u][0]-pts[v][0])+abs(pts[u][1]-pts[v][1]); best[v]=min(best[v],w)
        return str(total)
    if problem == 127:
        n,m,src,dst,k=map(int,lines[0].split()); flights=[tuple(map(int,x.split())) for x in lines[1:1+m]]
        inf=10**18; dist=[inf]*n; dist[src]=0
        for _ in range(k+1):
            nxt=dist[:]
            for a,b,w in flights:
                if dist[a]<inf:nxt[b]=min(nxt[b],dist[a]+w)
            dist=nxt
        return str(dist[dst]) if dist[dst]<inf else "-1"
    if problem == 128:
        import heapq
        n=int(lines[0]); grid=[list(map(int,x.split())) for x in lines[1:1+n]]; q=[(grid[0][0],0,0)]; seen=set()
        while q:
            cost,r,c=heapq.heappop(q)
            if (r,c) in seen:continue
            seen.add((r,c))
            if r==n-1 and c==n-1:return str(cost)
            for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                x,y=r+dr,c+dc
                if 0<=x<n and 0<=y<n and (x,y) not in seen:heapq.heappush(q,(max(cost,grid[x][y]),x,y))
    if problem == 129:
        import heapq
        n=int(lines[0]); graph={}
        for line in lines[1:1+n]:
            a,b=line.split(); graph.setdefault(a,[]).append(b)
        for a in graph:heapq.heapify(graph[a])
        route=[]
        def visit(a):
            while graph.get(a):visit(heapq.heappop(graph[a]))
            route.append(a)
        visit("JFK"); return " ".join(route[::-1])
    if problem == 130:
        n=int(raw.strip()); a,b=1,1
        for _ in range(n):a,b=b,a+b
        return str(a)
    if problem == 131:
        cost=list(map(int,lines[1].split())); a=b=0
        for x in cost:a,b=b,min(a,b)+x
        return str(min(a,b))
    if problem == 132:
        vals=list(map(int,lines[1].split())); a=b=0
        for x in vals:a,b=b,max(b,a+x)
        return str(b)
    if problem == 133:
        vals=list(map(int,lines[1].split()))
        if len(vals)==1:return str(vals[0])
        def robline(a):
            x=y=0
            for v in a:x,y=y,max(y,x+v)
            return y
        return str(max(robline(vals[:-1]),robline(vals[1:])))
    if problem == 134:
        s=lines[0]
        if len(set(s)) <= 1: return s
        best=""
        for i in range(len(s)):
            for l,r in ((i,i),(i,i+1)):
                while l>=0 and r<len(s) and s[l]==s[r]:l-=1;r+=1
                cand=s[l+1:r]
                if len(cand)>len(best):best=cand
        return best
    if problem == 135:
        s=lines[0]
        if len(set(s)) <= 1: return str(len(s)*(len(s)+1)//2)
        total=0
        for i in range(len(s)):
            l=r=i
            while l>=0 and r<len(s) and s[l]==s[r]:total+=1;l-=1;r+=1
            l,r=i,i+1
            while l>=0 and r<len(s) and s[l]==s[r]:total+=1;l-=1;r+=1
        return str(total)
    if problem == 136:
        s=lines[0]
        if not s or s[0]=="0":return "0"
        a,b=1,1
        for i in range(1,len(s)):
            cur=0
            if s[i]!="0":cur+=b
            if 10<=int(s[i-1:i+1])<=26:cur+=a
            a,b=b,cur
        return str(b)
    if problem == 137:
        n=int(lines[0]); coins=list(map(int,lines[1].split())); amount=int(lines[2]); dp=[0]+[10**9]*amount
        for x in coins:
            for v in range(x,amount+1):dp[v]=min(dp[v],dp[v-x]+1)
        return str(dp[amount] if dp[amount]<10**9 else -1)
    if problem == 138:
        vals=list(map(int,lines[1].split())); mx=mn=best=vals[0]
        for x in vals[1:]:
            if x<0:mx,mn=mn,mx
            mx=max(x,mx*x); mn=min(x,mn*x); best=max(best,mx)
        return str(best)
    if problem == 139:
        s,n=lines[0].split(); words=set(lines[1].split()); lengths={len(w) for w in words}; dp=[False]*(len(s)+1); dp[0]=True
        for i in range(1,len(s)+1):
            dp[i]=any(i-length>=0 and dp[i-length] and s[i-length:i] in words for length in lengths)
        return "true" if dp[-1] else "false"
    if problem == 140:
        vals=list(map(int,lines[1].split())); tails=[]
        import bisect
        for x in vals:
            i=bisect.bisect_left(tails,x)
            if i==len(tails):tails.append(x)
            else:tails[i]=x
        return str(len(tails))
    if problem == 141:
        m,n=map(int,raw.split()); dp=[1]*n
        for _ in range(1,m):
            for j in range(1,n):dp[j]+=dp[j-1]
        return str(dp[-1])
    if problem == 142:
        a,b=raw.split(); dp=[0]*(len(b)+1)
        for x in a:
            prev=0
            for j,y in enumerate(b,1):
                old=dp[j]
                dp[j]=prev+1 if x==y else max(dp[j],dp[j-1])
                prev=old
        return str(dp[-1])
    if problem == 143:
        a,b=raw.split(); dp=list(range(len(b)+1))
        for i,x in enumerate(a,1):
            nxt=[i]+[0]*len(b)
            for j,y in enumerate(b,1):
                nxt[j]=dp[j-1] if x==y else 1+min(dp[j],nxt[j-1],dp[j-1])
            dp=nxt
        return str(dp[-1])
    if problem == 144:
        vals=list(map(int,lines[1].split())); nums=[1]+vals+[1]; n=len(vals); dp=[[0]*(n+2) for _ in range(n+2)]
        for length in range(1,n+1):
            for left in range(1,n-length+2):
                right=left+length-1
                for last in range(left,right+1):
                    dp[left][right]=max(dp[left][right],nums[left-1]*nums[last]*nums[right+1]+dp[left][last-1]+dp[last+1][right])
        return str(dp[1][n])

    raise AssertionError(f"No independent oracle for problem {problem}")


class HiddenFixtureReferenceTests(unittest.TestCase):
    def test_every_fixture_for_first_25_problems_matches_reference(self):
        for problem in range(145):
            self.assertTrue(BANK[problem], f"problem {problem} has no hidden fixtures")
            for case_number, case in enumerate(BANK[problem], 1):
                with self.subTest(problem=problem, case=case_number, kind=case.get("kind")):
                    self.assertEqual(reference(problem, case["input"]), case["output"])

    def test_fixture_categories_and_size_limits(self):
        for problem in range(145):
            kinds = {case.get("kind") for case in BANK[problem]}
            self.assertTrue(kinds, f"problem {problem} has no classified fixture")
            for case in BANK[problem]:
                self.assertLessEqual(len(case["input"]), 16_000)
                self.assertLessEqual(len(case["output"]), 16_000)


if __name__ == "__main__":
    unittest.main()
