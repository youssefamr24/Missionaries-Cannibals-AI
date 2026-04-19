class State:
    def __init__(self, m_left, c_left, boat, m_right, c_right):
        self.m_left = m_left
        self.c_left = c_left
        self.boat = boat # 1 for left, 0 for right
        self.m_right = m_right
        self.c_right = c_right
        self.parent = None # To keep track of the parent state for backtracking 

        # Goal state is when all missionaries and cannibals are on the right side and the boat is also on the right side
    def is_goal(self):
        return self.m_left == 0 and self.c_left == 0 and self.boat == 0
        
    def is_valid(self):
        # Check if numbers are negative
        if self.m_left < 0 or self.c_left < 0 or self.m_right < 0 or self.c_right < 0:
            return False
            
        # Check Missionaries are not outnumbered by cannibals on either side
        if(self.m_left > 0 and self.m_left < self.c_left):
            return False
        if(self.m_right > 0 and self.m_right < self.c_right):
            return False
        return True
        
    def __eq__(self, other):
        return self.m_left == other.m_left and self.c_left == other.c_left and self.boat == other.boat and self.m_right == other.m_right and self.c_right == other.c_right
            
    def __hash__(self):
        return hash((self.m_left, self.c_left, self.boat, self.m_right, self.c_right))