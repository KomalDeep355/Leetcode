class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        cabinet = {}
        for words in strs:
            key = "".join(sorted(words))
            if key in cabinet:
                cabinet[key].append(words)
            else:
                cabinet[key] = [words]
        return list(cabinet.values())

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna