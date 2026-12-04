from collections import defaultdict, deque
class Solution:
    def findAllRecipes(self, recipes, ingredients, supplies):
        graph = defaultdict(list)
        indegree = {}
        for recipe, ings in zip(recipes, ingredients):
            indegree[recipe] = len(ings)
            for ing in ings:
                graph[ing].append(recipe)
        q = deque(supplies)
        ans = []
        while q:
            item = q.popleft()
            for recipe in graph[item]:
                indegree[recipe] -= 1
                if indegree[recipe] == 0:
                    ans.append(recipe)
                    q.append(recipe)
        return ans