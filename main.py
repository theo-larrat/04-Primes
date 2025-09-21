"""Module pour déterminer et afficher les nombres premiers."""

from math import sqrt

def isprime(p):

    """Détermine si un nombre est premier."""
    if p < 2:
        return False
    for i in range(2, int(sqrt(p)) + 1):
        if p % i == 0:
            return False
    return True

#### Fonction principale



def main():
    """Fonction principale : affiche les nombres premiers de 0 à 99."""
    print(isprime(7))
    print(isprime(8))
    for n in range(100):
        if isprime(n):
            print(n, end=", ")
    print()



if __name__ == "__main__":
    main()
    print()
