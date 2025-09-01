"""
Voting System

Task:
- Implement a simple voting system.
- Store candidates in a dictionary { "candidate_name": vote_count }
- Allow voters (by ID) to vote only once.
- Use *args to register multiple candidates at once.
- Use **kwargs to update candidate details like party, region.


// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Candidate as a class.
- Voter as a class with has_voted flag.
- Election as a manager class.
"""
"""
candidates = {}
voters = set()

def register_candidates(*args, **kwargs):
   #Register candidates with optional metadata.
    """
 

#def casgitt_vote(voter_id, candidate):
#    """Cast vote if voter has not voted before.
       #after all the vote logic is completeted sucessfully,
        return: Vote casted for {candidate}.
    
 

#def election_result():
 #Return the winner(s).
    # max_votes = #add logic
    # winners = #add logic
    # return {"winners": winners, "candidates": candidates}
"""

candidates = {}
voters = set()


def register_candidates(*args, **kwargs):
    for name in args:
        if name not in candidates:
            candidates[name] = {"votes": 0}
    for name, details in kwargs.items():
        if name not in candidates:
            candidates[name] = {"votes": 0}
        candidates[name].update(details)

def cast_vote(voter_id, candidate):
    if voter_id in voters:
        return "You have already voted!"
    if candidate not in candidates:
        return "Candidate not found!"
    candidates[candidate]["votes"] += 1
    voters.add(voter_id)
    return f"Vote casted for {candidate}."

def election_result():
    if not candidates:
        return {"winners": [], "candidates": {}}
    max_votes = max(c["votes"] for c in candidates.values())
    winners = [name for name, data in candidates.items() if data["votes"] == max_votes]
    return {"winners": winners, "candidates": candidates}
