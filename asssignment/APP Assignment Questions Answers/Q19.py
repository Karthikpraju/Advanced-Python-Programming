# Question 19: Minimum Team Selection to Cover Required Skills
# Question
# You are given:
#   1. A list of required technical skills for a project
#   2. A list of N candidates, where each candidate possesses a subset of these skills
#
#
#
#
#
# Your task is to select the smallest possible team (minimum number of candidates) such that all required
# skills are covered. Return the indices of selected candidates (0-based indexing) forming the smallest
# team.
# Constraints: 1 ≤ number of required skills ≤ 16, 1 ≤ N ≤ 60, each candidate has at least
# one skill, there is at least one valid team.
# Example 1: Skills: Python SQL MachineLearning DataStructures, N = 4, Candidates: 0-
# >Python SQL, 1->SQL MachineLearning, 2->MachineLearning DataStructures, 3-
# >DataStructures → Output: 0 2
# Example 2: Output: 0 1 |
# Example 3: Output: 3

def smallest_team(req_skills, people):
    skill_idx = {skill: i for i, skill in enumerate(req_skills)}
    dp = {0: []}

     for idx, skills in enumerate(people):
         person_mask = 0
         for s in skills:
             if s in skill_idx:
                 person_mask |= (1 << skill_idx[s])

           for mask, team in list(dp.items()):
               new_mask = mask | person_mask
               if new_mask not in dp or len(dp[new_mask]) > len(team) + 1:
                   dp[new_mask] = team + [idx]

     return dp[(1 << len(req_skills)) - 1]

skills = ["Python", "SQL", "MachineLearning", "DataStructures"]
candidates = [
    ["Python", "SQL"],
    ["SQL", "MachineLearning"],
    ["MachineLearning", "DataStructures"],
    ["DataStructures"]
]
print(*smallest_team(skills, candidates)) # 0 2
