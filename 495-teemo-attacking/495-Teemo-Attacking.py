class Solution:
    def findPoisonedDuration(self, timeSeries: list[int], duration: int) -> int:
        seconds = 0
        for i in range(len(timeSeries)):
            difference = duration
            if i < len(timeSeries)-1:
                difference = timeSeries[i+1] - timeSeries[i]
            if difference < duration:
                seconds += difference
            else:
                seconds += duration
        return seconds