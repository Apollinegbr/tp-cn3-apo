def verifier_position(x, y, taille=12):
    return 0 <= x < taille and 0 <= y < taille

def deplacer(x, y, dx, dy, taille=12):
    nx, ny = x + dx, y + dy
    if verifier_position(nx, ny, taille):
        return nx, ny
    return x, y
