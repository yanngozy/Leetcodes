def smallestPalindrome(self, s):
    """
    :type s: str
    :rtype: str
    """
    from collections import Counter
    freq = Counter(s)
    pal = ""
    mid = ""
    for x in freq:
        pal += x*(freq[x]//2)
        if freq[x]%2==1:
            mid = x 
    
    pal = sorted(pal)
    pal = "".join(pal)
    return pal + mid + pal[::-1]


# Time complexity O(nlog(n))
# Space complexity O(n)
              


        
