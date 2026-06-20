ALIASES = {

    "amazon web services": "aws",

    "js": "javascript",

    "node": "nodejs",

    "k8s": "kubernetes",

    "postgres": "postgresql"
}

def normalize(skill):

    skill = skill.lower()

    return ALIASES.get(
        skill,
        skill
    )