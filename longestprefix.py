
def longestCommonPrefix(strs):
    min = strs[0]
    for i in range(1,len(strs)):
        if len(strs[i]) <= len(min):
            min = strs[i]

    count = ""
    for i in range(len(strs)):
        for j in range(0,len(min)):
            if min[j] != strs[i][j]:
                break
            else:
                count += strs[i][j]
        count = ""

    return count

print(longestCommonPrefix(["flower","flow","flight"]))