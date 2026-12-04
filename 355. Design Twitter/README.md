# 355. Design Twitter

### Difficulty: Medium

## Description
Design a simplified version of Twitter where users can post tweets, follow/unfollow another user, and is able to see the 10 most recent tweets in the user's news feed.

Implement the Twitter class:


	Twitter() Initializes your twitter object.
	void postTweet(int userId, int tweetId) Composes a new tweet with ID tweetId by the user userId. Each call to this function will be made with a unique tweetId.
	List<Integer> getNewsFeed(int userId) Retrieves the 10 most recent tweet IDs in the user's news feed. Each item in the news feed must be posted by users who the user followed or by the user themself. Tweets must be ordered from most recent to least recent.
	void follow(int followerId, int followeeId) The user with ID followerId started following the user with ID followeeId.
	void unfollow(int followerId, int followeeId) The user with ID followerId started unfollowing the user with ID followeeId.


 
Example 1:


Input
["Twitter", "postTweet", "getNewsFeed", "follow", "postTweet", "getNewsFeed", "unfollow", "getNewsFeed"]
[[], [1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]]
Output
[null, null, [5], null, null, [6, 5], null, [5]]

Explanation
Twitter twitter = new Twitter();
twitter.postTweet(1, 5); // User 1 posts a new tweet (id = 5).
twitter.getNewsFeed(1);  // User 1's news feed should return a list with 1 tweet id -> [5]. return [5]
twitter.follow(1, 2);    // User 1 follows user 2.
twitter.postTweet(2, 6); // User 2 posts a new tweet (id = 6).
twitter.getNewsFeed(1);  // User 1's news feed should return a list with 2 tweet ids -> [6, 5]. Tweet id 6 should precede tweet id 5 because it is posted after tweet id 5.
twitter.unfollow(1, 2);  // User 1 unfollows user 2.
twitter.getNewsFeed(1);  // User 1's news feed should return a list with 1 tweet id -> [5], since user 1 is no longer following user 2.


 
Constraints:


	1 <= userId, followerId, followeeId <= 500
	0 <= tweetId <= 104
	All the tweets have unique IDs.
	At most 3 * 104 calls will be made to postTweet, getNewsFeed, follow, and unfollow.
	A user cannot follow himself.

## Submission Details
- **Status**: Accepted
- **Runtime**: 35
- **Memory**: 28580000
- **Language**: python3

## Code
```python3
from collections import defaultdict
import heapq


class Twitter:

    def __init__(self):
        self.time = 0
        self.followMap = defaultdict(set)
        self.tweetMap = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append((self.time, tweetId))
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        heap = []

        self.followMap[userId].add(userId)

        for followee in self.followMap[userId]:
            if followee in self.tweetMap and self.tweetMap[followee]:
                idx = len(self.tweetMap[followee]) - 1
                time, tweetId = self.tweetMap[followee][idx]
                heapq.heappush(heap, (time, tweetId, followee, idx - 1))

        while heap and len(res) < 10:
            time, tweetId, followee, idx = heapq.heappop(heap)
            res.append(tweetId)

            if idx >= 0:
                time, tweetId = self.tweetMap[followee][idx]
                heapq.heappush(
                    heap,
                    (time, tweetId, followee, idx - 1)
                )
        return res
    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)
    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].discard(followeeId)

```
