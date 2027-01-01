def add_skill(skills, skill):
    skills.append(skill)    
    return skills

def count_skills(skills):
    return len(skills)
    
def search_skill(skills, skill):
    if skill in skills:
        return True
    else:
        return False