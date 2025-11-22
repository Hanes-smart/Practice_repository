#User function Template for python3


def uncommonChars(s1, s2):
    s1 = set(s1)
    s2 = set(s2)
    s = (s1 - s2) | (s2 - s1)
    return ''.join(s)
print(uncommonChars('geeksforgeeks', 'geeksquiz'))
