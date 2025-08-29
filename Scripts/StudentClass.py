class Student: 
    def __init__(self, first_name, last_name, kc, math, reading):
        self.first_name = first_name 
        self.last_name = last_name 
        self.kc = kc
        self.math = math 
        self.reading = reading 
    
    def __hash__(self): 
        return hash((self.first_name, self.last_name)) 
    
    def __eq__(self, other): 
        if isinstance(other, Student):
            return other.first_name == self.first_name and other.last_name == self.last_name 
        return False 
    
    def __repr__(self):
        return f"Student('first_name={self.first_name}', 'last_name={self.last_name}', kc={self.kc}, math={self.math}, reading={self.reading})"
    
    def to_dict(self):
        return {
            "First Name": self.first_name,
            "Last Name": self.last_name,
            "KC": self.kc,
            "Math": self.math,
            "Reading": self.reading
        }
        
    @classmethod 
    def search_key(cls, first_name, last_name):
        return cls(first_name, last_name, kc=False, math=False, reading=False)