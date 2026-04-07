"""
FamilyTree class for managing the family tree structure.
"""

from person import Person


class FamilyTree:
    """Manages the family tree structure and operations."""
    
    # Relationship mappings
    RELATIONSHIP_MAP = {
        'Son': 'get_sons',
        'Daughter': 'get_daughters',
        'Siblings': 'get_siblings',
        'Brother-In-Law': 'get_brother_in_laws',
        'Sister-In-Law': 'get_sister_in_laws',
        'Maternal-Aunt': 'get_maternal_aunts',
        'Paternal-Aunt': 'get_paternal_aunts',
        'Maternal-Uncle': 'get_maternal_uncles',
        'Paternal-Uncle': 'get_paternal_uncles',
    }
    
    def __init__(self):
        """Initialize an empty family tree."""
        self.members = {}
    
    def add_person(self, name, gender):
        """
        Add a person to the family tree.
        
        Args:
            name (str): Person's name
            gender (str): Person's gender
            
        Returns:
            Person: The newly created person
        """
        person = Person(name, gender)
        self.members[name] = person
        return person
    
    def get_person(self, name):
        """
        Get a person from the family tree by name.
        
        Args:
            name (str): Person's name
            
        Returns:
            Person or None: The person if found, None otherwise
        """
        return self.members.get(name)
    
    def add_spouse(self, person_name, spouse_name, spouse_gender):
        """
        Add a spouse relationship.
        
        Args:
            person_name (str): Name of the person
            spouse_name (str): Name of the spouse
            spouse_gender (str): Gender of the spouse
            
        Returns:
            str: Success message or error
        """
        person = self.get_person(person_name)
        if not person:
            return "PERSON_NOT_FOUND"
        
        spouse = self.add_person(spouse_name, spouse_gender)
        person.add_spouse(spouse)
        return "SPOUSE_ADDITION_SUCCEEDED"
    
    def add_child(self, mother_name, child_name, child_gender):
        """
        Add a child to a mother.
        
        Args:
            mother_name (str): Name of the mother
            child_name (str): Name of the child
            child_gender (str): Gender of the child
            
        Returns:
            str: Success message or error
        """
        mother = self.get_person(mother_name)
        
        if not mother:
            return "PERSON_NOT_FOUND"
        
        if mother.gender != 'Female':
            return "CHILD_ADDITION_FAILED"
        
        child = self.add_person(child_name, child_gender)
        mother.add_child(child)
        
        return "CHILD_ADDITION_SUCCEEDED"
    
    def get_relationship(self, person_name, relationship):
        """
        Get all relatives of a given relationship type.
        
        Args:
            person_name (str): Name of the person
            relationship (str): Type of relationship
            
        Returns:
            str: Space-separated names or error message
        """
        person = self.get_person(person_name)
        
        if not person:
            return "PERSON_NOT_FOUND"
        
        method_name = self.RELATIONSHIP_MAP.get(relationship)
        if not method_name:
            return "NONE"
        
        relatives = getattr(person, method_name)()
        
        if not relatives:
            return "NONE"
        
        return " ".join([relative.name for relative in relatives])
