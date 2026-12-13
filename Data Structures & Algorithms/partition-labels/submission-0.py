class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # end point 관리만 하면 됨.
        # 지금 위치에서 결정 하려면 각 글자의 마지막 위치를 알아야함
        # 한 번 훑어서 마지막 위치를 저장하기

        last = {c: i for i, c in enumerate(s)}
        res, start, end = [], 0, 0

        for i, c in enumerate(s):
            end = max(last[c], end)

            if i == end:
                res.append(end - start + 1)
                start = i + 1
        
        return res