# Substring Matcher (Which are in?)

A lightweight and efficient Python utility that filters an array of strings, returning only the words that exist as substrings within a second array of strings. This project is a robust solution to the classic "Which are in?" algorithmic challenge.

## 🚀 Overview

The `in_array` function takes two lists of strings (`array1` and `array2`). It checks every word in `array1` to see if it is a substring of *any* word in `array2`. 

The program ensures the final output is:
1. **Accurate:** Only valid substrings are kept.
2. **Unique:** All duplicate matches are automatically removed.
3. **Sorted:** The final list is returned in strict lexicographical (alphabetical) order.

## 💻 Usage

This script requires **Python 3.x** and uses only standard built-in libraries. No external dependencies are required.

### Example 1: Valid Matches
```python
from substring_matcher import in_array

a1 = ["arp", "live", "strong"]
a2 = ["lively", "alive", "harp", "sharp", "armstrong"]

print(in_array(a1, a2))
# Output: ['arp', 'live', 'strong']
