
class Solution:
    def countBalls(self, lowLimit, highLimit):

        boxes = {}

        for i in range(lowLimit, highLimit + 1):

            total = 0
            num = i

            while num > 0:
                total += num % 10
                num //= 10

            if total in boxes:
                boxes[total] += 1
            else:
                boxes[total] = 1

        return max(boxes.values())
