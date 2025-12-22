def check_collision(rect1, rect2):
    """
    Verifică coliziunea între două dreptunghiuri (hitbox-uri).
    Fiecare argument trebuie să fie un tuplu sau listă: (x, y, width, height).
    """
    x1, y1, w1, h1 = rect1
    x2, y2, w2, h2 = rect2
    
    # Logica AABB:
    # Verificăm dacă dreptunghiurile NU se suprapun.
    # Dacă oricare dintre condițiile de mai jos e adevărată, NU e coliziune.
    
    if (x1 + w1 < x2): # Rect1 e complet în stânga lui Rect2
        return False
    if (x1 > x2 + w2): # Rect1 e complet în dreapta lui Rect2
        return False
    if (y1 + h1 < y2): # Rect1 e complet deasupra lui Rect2
        return False
    if (y1 > y2 + h2): # Rect1 e complet sub Rect2
        return False
        
    # Dacă niciuna de mai sus nu e adevărată, înseamnă că se suprapun.
    return True