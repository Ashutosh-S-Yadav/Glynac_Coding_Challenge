"""
Person class representing an individual in the family tree.
"""

class Person:
    """Represents a person in the family tree with relationships."""
    
    def __init__(self, name, gender):
        """
        Initialize a person with name and gender.
        
        Args:
            name (str): Person's name
            gender (str): Person's gender ('Male' or 'Female')
        """
        self.name = name
        self.gender = gender
        self.mother = None
        self.father = None
        self.spouse = None
        self.children = []
    
    def add_spouse(self, spouse):
        """
        Add a spouse to this person.
        
        Args:
            spouse (Person): The spouse to add
        """
        self.spouse = spouse
        spouse.spouse = self
    
    def add_child(self, child):
        """
        Add a child to this person.
        
        Args:
            child (Person): The child to add
        """
        self.children.append(child)
        
        if self.gender == 'Female':
            child.mother = self
            if self.spouse:
                child.father = self.spouse
                self.spouse.children.append(child)
        else:
            child.father = self
            if self.spouse:
                child.mother = self.spouse
                self.spouse.children.append(child)
    
    def get_siblings(self):
        """
        Get all siblings of this person.
        
        Returns:
            list: List of Person objects who are siblings
        """
        if not self.mother:
            return []
        
        return [child for child in self.mother.children if child != self]
    
    def get_sons(self):
        """Get all male children."""
        return [child for child in self.children if child.gender == 'Male']
    
    def get_daughters(self):
        """Get all female children."""
        return [child for child in self.children if child.gender == 'Female']
    
    def get_brothers(self):
        """Get all male siblings."""
        return [sibling for sibling in self.get_siblings() if sibling.gender == 'Male']
    
    def get_sisters(self):
        """Get all female siblings."""
        return [sibling for sibling in self.get_siblings() if sibling.gender == 'Female']
    
    def get_brother_in_laws(self):
        """
        Get all brothers-in-law (spouse's brothers and siblings' husbands).
        
        Returns:
            list: List of Person objects who are brothers-in-law
        """
        brother_in_laws = []
        
        # Spouse's brothers
        if self.spouse:
            brother_in_laws.extend(self.spouse.get_brothers())
        
        # Sisters' husbands
        for sibling in self.get_siblings():
            if sibling.gender == 'Female' and sibling.spouse:
                brother_in_laws.append(sibling.spouse)
        
        return brother_in_laws
    
    def get_sister_in_laws(self):
        """
        Get all sisters-in-law (spouse's sisters and siblings' wives).
        
        Returns:
            list: List of Person objects who are sisters-in-law
        """
        sister_in_laws = []
        
        # Spouse's sisters
        if self.spouse:
            sister_in_laws.extend(self.spouse.get_sisters())
        
        # Brothers' wives
        for sibling in self.get_siblings():
            if sibling.gender == 'Male' and sibling.spouse:
                sister_in_laws.append(sibling.spouse)
        
        return sister_in_laws
    
    def get_maternal_aunts(self):
        """Get mother's sisters."""
        if not self.mother:
            return []
        return self.mother.get_sisters()
    
    def get_paternal_aunts(self):
        """Get father's sisters."""
        if not self.father:
            return []
        return self.father.get_sisters()
    
    def get_maternal_uncles(self):
        """Get mother's brothers."""
        if not self.mother:
            return []
        return self.mother.get_brothers()
    
    def get_paternal_uncles(self):
        """Get father's brothers."""
        if not self.father:
            return []
        return self.father.get_brothers()
