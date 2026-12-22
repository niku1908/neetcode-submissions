class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        if s == t:
            return s

        mapping_t = {}
        for ch in t:  # 'i' ki jagah 'ch' use kiya taaki pointer overwrite na ho
            mapping_t[ch] = mapping_t.get(ch, 0) + 1

        mapping_s = {}
        required = len(mapping_t)  # Kitne unique characters ki frequency poori karni hai
        formed = 0                 # Abhi tak kitne unique characters ki frequency poori hui hai

        i, j = 0, 0
        n = len(s)
        min_len = float('inf')
        start_idx = 0

        while j < n:
            char = s[j]
            mapping_s[char] = mapping_s.get(char, 0) + 1

            # Agar current character ki requirement JUST poori hui hai
            if char in mapping_t and mapping_s[char] == mapping_t[char]:
                formed += 1

            # Jab tak window valid hai, left pointer (i) se shrink karein
            while i <= j and formed == required:
                # Sabse chhoti window ka record update karein
                if (j - i + 1) < min_len:
                    min_len = j - i + 1
                    start_idx = i

                left_char = s[i]
                mapping_s[left_char] -= 1

                # Agar hatane ke baad required count se kam ho gaya, toh window invalid ho gayi
                if left_char in mapping_t and mapping_s[left_char] < mapping_t[left_char]:
                    formed -= 1

                i += 1

            j += 1

        return "" if min_len == float('inf') else s[start_idx : start_idx + min_len]
