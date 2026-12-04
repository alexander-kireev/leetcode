def findAnagrams(s, p):
    output = []

    p_map = dict()
    cur_map = dict()

    for c in p:
        p_map[c] = p_map.get(c, 0) + 1

    left = 0
    for right, c in enumerate(s):
        if right - left >= len(p):
            cur_map[s[left]] -= 1
            if cur_map[s[left]] == 0:
                cur_map.pop(s[left])
            left += 1 


        cur_map[s[right]] = cur_map.get(s[right], 0) + 1

        if cur_map == p_map:
            output.append(left)

    return output






s = "cbaebabacd"
p = "abc"


print(findAnagrams(s, p))