def lengthOfLongestSubstring(s):
    d = {}
    sub = ""
    m = 0
    for i in s:
        if i not in d:
            d[i] = 1
            sub += i
        else:
            l = len(sub)
            if l > m:
                m = l
            # reset to the single current character (empty string would also work)
            sub = i
            d.clear()
            d[i] = 1
    # final update in case the longest substring ends at the string's end
    return max(m, len(sub))


print(lengthOfLongestSubstring("abcabcbb"))  # prints 3
