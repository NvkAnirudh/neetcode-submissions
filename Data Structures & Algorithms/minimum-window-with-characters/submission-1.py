class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if not s or not t:  
            return ""  # If either string is empty, return an empty string.

        t_count = Counter(t)  # Count occurrences of characters in t
        window_count = {}  # Dictionary to track character counts in the current window
        required_chars = len(t_count)  # Unique characters required to match t
        formed_chars = 0  # Count of characters that meet the required frequency
        left, right = 0, 0  # Two pointers for sliding window
        min_length = float("inf")  # Store the minimum window length
        min_window_start = 0  # Track the start index of the minimum window

        while right < len(s):
            # Expand the window by adding s[right]
            char = s[right]
            window_count[char] = window_count.get(char, 0) + 1
            
            # If the current character matches the required count in t, increment formed_chars
            if char in t_count and window_count[char] == t_count[char]:
                formed_chars += 1

            # Try to shrink the window while it contains all required characters
            while left <= right and formed_chars == required_chars:
                window_size = right - left + 1
                if window_size < min_length:
                    min_length = window_size
                    min_window_start = left

                # Remove s[left] from window and move left pointer forward
                left_char = s[left]
                window_count[left_char] -= 1
                if left_char in t_count and window_count[left_char] < t_count[left_char]:
                    formed_chars -= 1  # Decrement formed_chars if we break a required condition

                left += 1  # Move left pointer forward
            
            right += 1  # Expand the window

        return s[min_window_start:min_window_start + min_length] if min_length != float("inf") else ""
