def check_collision(rect1, rect2):
    x1, y1, w1, h1 = rect1
    x2, y2, w2, h2 = rect2
    
    # AABB Logic:
    # We check if the rectangles do NOT overlap.
    # If any of the conditions below is true, there is NO collision.
    
    if (x1 + w1 < x2): # Rect1 is completely to the left of Rect2
        return False
    if (x1 > x2 + w2): # Rect1 is completely to the right of Rect2
        return False
    if (y1 + h1 < y2): # Rect1 is completely above Rect2
        return False
    if (y1 > y2 + h2): # Rect1 is completely below Rect2
        return False
        
    # If none of the above are true, the rectangles must be overlapping.
    return True