facts = [
    "A",
    "B"
]
rules =[
    {"if" : ["A" , "B"] ,
     "then" : "C" },
    {"if" : ["C","K"] ,
     "then" : "D"},
    {"if" : ["D"] ,
     "then" : "E"},
    {"if" : ["E"] ,
     "then" : "F"}
]

def backward(goal , facts , rules ) :
    if goal in facts : 
        return True 
    for rule in rules :
        if rule["then"] == goal :
            found = True 
            goal = rule["if"]
            if type(goal) is list :
                for subgoal in goal :
                    found = found and backward( subgoal , facts ,  rules )
            else :
                found = found and backward( goal , facts , rules )
            if found : 
                return True
    return False

x = input("enter ur goal :")
if backward(x,facts,rules) :
    print(f"goal {x} is achieved")
else :
    print(f"goal {x} is not achieved")
    



"""
def backward(goal1, facts, rules):
    if goal1 in facts: 
        return True 

    for rule in rules:
        if rule["then"] == goal1:
            found = True 
            goal = rule["if"]

            if type(goal) is list:
                for subgoal in goal:
                    found = found and backward(subgoal, facts, rules)
            else:
                found = found and backward(goal, facts, rules)

            if found:
                facts.append(goal1)
                if type(goal) is list:
                    for c in goal:
                        if c not in facts:
                            facts.append(c)
                else:
                    if goal not in facts:
                        facts.append(goal)
    return facts

"""