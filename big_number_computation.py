class big_number:
    #初始化
    def __init__(self, s):
        if s[0] == '-':
            self.ispos = False
            s = s[1:]
        else:
            self.ispos = True
        self.ls = [int(ch) for ch in s[::-1]]
        self.length = len(self.ls)

    #重载大小关系
    def __eq__(self, other):
        return self.ls == other.ls and self.ispos == other.ispos
    def compare_abs(self, other):
        if self.length > other.length:
            return 1
        if self.length < other.length:
            return -1
        for i in range(self.length - 1, -1, -1):
            if self.ls[i] > other.ls[i]:
                return 1
            elif self.ls[i] < other.ls[i]:
                return -1
        return 0
    def __gt__(self, other):
        if self.ispos and not other.ispos:
            return True
        if not self.ispos and other.ispos:
            return False
        if self.ispos:
            return self.compare_abs(other) == 1
        return self.compare_abs(other) == -1
    def __ge__(self, other):
        return self.__eq__(other) or self.__gt__(other)
    def __lt__(self, other):
        return not self.__ge__(other)
    def __le__(self, other):
        return not self.__gt__(other)
    
    #重载运算
    def add_abs(self, other):
        l = max(self.length, other.length) + 1
        ans = [0] * l
        for i in range(l):
            if i < self.length:
                ans[i] += self.ls[i]
            if i < other.length:
                ans[i] += other.ls[i]
        for i in range(l - 1):
            ans[i + 1] += ans[i] // 10
            ans[i] %= 10
        if not ans[l - 1]:
            del ans[l - 1]
        return ans
    def sub_abs(self, other):
        #已确保 self > other
        ans = [0] * self.length
        for i in range(self.length):
            ans[i] = self.ls[i]
            if i < other.length:
                ans[i] -= other.ls[i]
        for i in range(self.length - 1):
            if ans[i] < 0:
                ans[i + 1] -= 1
                ans[i] += 10
        while not ans[-1]:
            del ans[-1]
        return ans
    def __add__(self, other):
        res = big_number('0')
        if self.ispos == other.ispos:
            res.ispos = self.ispos
            res.ls = self.add_abs(other)
            res.length = len(res.ls)
            return res
        else:
            com = self.compare_abs(other)
            if not com:
                pass
            elif com == 1:
                res.ispos = self.ispos
                res.ls = self.sub_abs(other)
                res.length = len(res.ls)
            else:
                res.ispos = other.ispos
                res.ls = other.sub_abs(self)
                res.length = len(res.ls)
            return res 
    def __sub__(self, other):
        other_neg = big_number('0')
        other_neg.ls = other.ls[:]
        other_neg.length = other.length
        other_neg.ispos = other.ispos ^ True
        if other_neg.ls == [0]:
             other_neg.ispos = True
        return self.__add__(other_neg)
    def __mul__(self, other):
        if self.ls == [0] or other.ls == [0]:
            return big_number('0')
        l = self.length + other.length
        ans = [0] * l
        for i in range(other.length):
            for j in range(self.length):
                ans[i + j] += other.ls[i] * self.ls[j]
        for i in range(l - 1):
            ans[i + 1] += ans[i] // 10
            ans[i] %= 10
        if not ans[l - 1]:
            del ans[l - 1]
        res = big_number('0')
        res.ispos = not (self.ispos ^ other.ispos)
        res.ls = ans
        res.length = len(ans)
        return res
    def __floordiv__(self, other): #都非负
        if other.ls == [0]:
            raise ZeroDivisionError("division by zero")
        if self.compare_abs(other) == -1:
            return big_number('0'), self
        
        q, r = big_number('0'), big_number('0')
        ql = []
        multiples = {}
        for i in range(1, 10):
            if i == 1:
                multiples[i] = other
            else:
                multiples[i] = multiples[i - 1].__add__(other)
        for i in range(self.length - 1, -1, -1):
            r = r.__mul__(big_number('10'))
            r = r.__add__(big_number(str(self.ls[i])))
            dig = 0
            for j in range(9, 0, -1):
                if r.compare_abs(multiples[j]) >= 0:
                    dig = j
                    r = r.__sub__(multiples[j])
                    break
            ql.append(dig)
        ql.reverse()
        while len(ql) > 1 and not ql[-1]:
            ql.pop()
        q.ls = ql
        q.length = len(ql)
        return q, r
    def __pow__(self, n):
        ans, mul = big_number('1'), big_number('1')
        mul = mul.__mul__(self)
        if n == 0:
            return ans
        if self.ls == [0]:
            return big_number('0')
        while n:
            if n & 1:
                ans = ans.__mul__(mul)
            mul = mul.__mul__(mul)
            n >>= 1
        return ans
    def __str__(self):
        sign = '-' if not self.ispos else ''
        digits = [str(ch) for ch in self.ls[::-1]]
        digitstr = "".join(digits)
        return sign + digitstr
    
#功能使用
def add(str1, str2):
    s1 = big_number(str1)
    s2 = big_number(str2)
    return str(s1 + s2)
def sub(str1, str2):
    s1 = big_number(str1)
    s2 = big_number(str2)
    return str(s1 - s2)
def mul(str1, str2):
    s1 = big_number(str1)
    s2 = big_number(str2)
    return str(s1 * s2)
def div(str1, str2):
    s1 = big_number(str1)
    s2 = big_number(str2)
    q, r = s1 // s2
    return str(q), str(r)
def pow(str1, n): 
    s1 = big_number(str1)
    return str(s1 ** n)

print(add('22222222222222', '8773849905050505'))
print(eval('22222222222222+8773849905050505'))

print(sub('11111111', '9877344555'))
print(eval('11111111-9877344555'))

print(sub('345676778778', '222222'))
print(eval('345676778778-222222'))

print(mul('123456', '789'))
print(eval('123456*789'))

print(div('8773849905050505', '123'))
print(eval('8773849905050505//123'))

print(pow('2', 66))
print(eval('2**66'))

print(add(pow('2', 100), pow('3', 50)))
print((eval('2**100+3**50')))

print(sub(add(mul('2', '100'), mul('123456', '789')), div('8773849905050505', '123')[0]))
print(eval('2*100 +123456*789-8773849905050505//123'))