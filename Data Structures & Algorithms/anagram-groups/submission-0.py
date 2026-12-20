class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [strs]
        
        collective_dict = {}
        for i in range(len(strs)):
            if "".join(sorted(strs[i])) in collective_dict:
                collective_dict["".join(sorted(strs[i]))].append(strs[i])
            else:
                collective_dict["".join(sorted(strs[i]))] = [strs[i]]
        
        output = []
        for key in collective_dict:
            output.append(collective_dict[key])
        return output

            #thinking of starting by going through each string to check if it is in collective dictionary of same length, if it is sam elength compare each letter; if so add to if not add as new entry and we just compare it with the key


