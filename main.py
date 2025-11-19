import sys
sys.setrecursionlimit(2000)


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères
        passée en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    if not s:
        return []
    caract_path = [s[0]]
    occur_path = [1]

    for k in range(1, len(s)):
        if s[k] == s[k-1]:
            occur_path[-1] += 1
        else:
            caract_path.append(s[k])
            occur_path.append(1)

    return list(zip(caract_path, occur_path))
    #La fonction zip() assemble des listes en créant des paires basées sur leur position.



def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne
        de caractères passée en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    if not s:  # cas de base
        return []

    count = 1
    while count < len(s) and s[count] == s[0]:
        count += 1

    # construction du tuple pour le fragment initial et appel récursif sur la suite
    return [(s[0], count)] + artcode_r(s[count:])


def main():
    """
        Fonction principale pour exécuter les tests de base.
        """
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))


if __name__ == "__main__":
    main()

