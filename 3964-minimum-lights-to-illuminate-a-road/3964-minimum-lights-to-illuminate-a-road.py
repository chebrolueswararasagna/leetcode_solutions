
class Solution:
    def minLights(self, lights):
        n = len(lights)

        diff = [0] * (n + 1)

        # Mark existing bulb coverage
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        count = 0
        active = 0
        add_right = -1

        for i in range(n):
            active += diff[i]

            # Already covered by an additional bulb
            if i <= add_right:
                continue

            # Already covered by an existing bulb
            if active > 0:
                continue

            # Install an additional bulb
            count += 1
            pos = min(i + 1, n - 1)

            add_right = min(n - 1, pos + 1)

        return count
