class Solution:
    def encode(self, strs: List[str]) -> str:
        # Record length of each string
        if (len(strs) == 0) or (strs is None):
            return ""
        lens = ",".join([str(len(s)) for s in strs])
        encoded = "#".join(strs)
        return '#' + lens + '#' + encoded + "#"

    def decode(self, s: str) -> List[str]:
        if len(s) == 0:
            return []
        split_char = s[0]
        # Get index of end of lengths/start of strings
        len_idx = s[1:].find(split_char) + 1
        lens = s[1:len_idx].split(',')
        rem = s[len_idx+1:]

        start_idx = 0
        decoded = []
        for l in lens:
            end_idx = start_idx + int(l)
            decoded.append(rem[start_idx:end_idx])
            start_idx += int(l) + 1

        return decoded