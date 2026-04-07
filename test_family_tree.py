"""
Unit tests for the Family Tree System.
"""

import unittest
from person import Person
from family_tree import FamilyTree


class TestPerson(unittest.TestCase):
    """Test cases for the Person class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.john = Person("John", "Male")
        self.mary = Person("Mary", "Female")
        self.alice = Person("Alice", "Female")
        self.bob = Person("Bob", "Male")
    
    def test_person_initialization(self):
        """Test person is initialized correctly."""
        self.assertEqual(self.john.name, "John")
        self.assertEqual(self.john.gender, "Male")
        self.assertIsNone(self.john.mother)
        self.assertIsNone(self.john.father)
        self.assertIsNone(self.john.spouse)
        self.assertEqual(self.john.children, [])
    
    def test_add_spouse(self):
        """Test adding a spouse."""
        self.john.add_spouse(self.mary)
        self.assertEqual(self.john.spouse, self.mary)
        self.assertEqual(self.mary.spouse, self.john)
    
    def test_add_child(self):
        """Test adding a child."""
        self.john.add_spouse(self.mary)
        self.mary.add_child(self.alice)
        
        self.assertIn(self.alice, self.mary.children)
        self.assertIn(self.alice, self.john.children)
        self.assertEqual(self.alice.mother, self.mary)
        self.assertEqual(self.alice.father, self.john)
    
    def test_get_siblings(self):
        """Test getting siblings."""
        self.john.add_spouse(self.mary)
        self.mary.add_child(self.alice)
        self.mary.add_child(self.bob)
        
        alice_siblings = self.alice.get_siblings()
        self.assertIn(self.bob, alice_siblings)
        self.assertNotIn(self.alice, alice_siblings)
    
    def test_get_sons_daughters(self):
        """Test getting sons and daughters."""
        self.john.add_spouse(self.mary)
        self.mary.add_child(self.alice)
        self.mary.add_child(self.bob)
        
        self.assertEqual(self.mary.get_sons(), [self.bob])
        self.assertEqual(self.mary.get_daughters(), [self.alice])


class TestFamilyTree(unittest.TestCase):
    """Test cases for the FamilyTree class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.tree = FamilyTree()
        
        # Create a simple family
        self.tree.add_person("John", "Male")
        self.tree.add_person("Mary", "Female")
        self.tree.add_spouse("John", "Mary", "Female")
        self.tree.add_child("Mary", "Alice", "Female")
        self.tree.add_child("Mary", "Bob", "Male")
    
    def test_add_person(self):
        """Test adding a person to the tree."""
        person = self.tree.add_person("Charlie", "Male")
        self.assertEqual(person.name, "Charlie")
        self.assertEqual(person.gender, "Male")
        self.assertIn("Charlie", self.tree.members)
    
    def test_get_person(self):
        """Test retrieving a person from the tree."""
        person = self.tree.get_person("John")
        self.assertIsNotNone(person)
        self.assertEqual(person.name, "John")
        
        non_existent = self.tree.get_person("NonExistent")
        self.assertIsNone(non_existent)
    
    def test_add_child_success(self):
        """Test successfully adding a child."""
        result = self.tree.add_child("Mary", "Charlie", "Male")
        self.assertEqual(result, "CHILD_ADDITION_SUCCEEDED")
        
        mary = self.tree.get_person("Mary")
        charlie = self.tree.get_person("Charlie")
        self.assertIn(charlie, mary.children)
    
    def test_add_child_person_not_found(self):
        """Test adding child to non-existent person."""
        result = self.tree.add_child("NonExistent", "Charlie", "Male")
        self.assertEqual(result, "PERSON_NOT_FOUND")
    
    def test_add_child_to_male(self):
        """Test adding child to a male person fails."""
        result = self.tree.add_child("John", "Charlie", "Male")
        self.assertEqual(result, "CHILD_ADDITION_FAILED")
    
    def test_get_relationship_siblings(self):
        """Test getting siblings relationship."""
        result = self.tree.get_relationship("Alice", "Siblings")
        self.assertEqual(result, "Bob")
        
        result = self.tree.get_relationship("Bob", "Siblings")
        self.assertEqual(result, "Alice")
    
    def test_get_relationship_son_daughter(self):
        """Test getting son and daughter relationships."""
        result = self.tree.get_relationship("Mary", "Son")
        self.assertEqual(result, "Bob")
        
        result = self.tree.get_relationship("Mary", "Daughter")
        self.assertEqual(result, "Alice")
    
    def test_get_relationship_person_not_found(self):
        """Test getting relationship for non-existent person."""
        result = self.tree.get_relationship("NonExistent", "Siblings")
        self.assertEqual(result, "PERSON_NOT_FOUND")
    
    def test_get_relationship_none(self):
        """Test getting relationship when none exists."""
        result = self.tree.get_relationship("John", "Siblings")
        self.assertEqual(result, "NONE")


class TestComplexRelationships(unittest.TestCase):
    """Test cases for complex family relationships."""
    
    def setUp(self):
        """Set up a more complex family tree."""
        self.tree = FamilyTree()
        
        # Maternal grandparents
        self.tree.add_person("MaternalGrandpa", "Male")
        self.tree.add_person("MaternalGrandma", "Female")
        self.tree.add_spouse("MaternalGrandpa", "MaternalGrandma", "Female")
        
        # Mother and her siblings (maternal aunt/uncle)
        self.tree.add_child("MaternalGrandma", "Mother", "Female")
        self.tree.add_child("MaternalGrandma", "Aunt", "Female")
        self.tree.add_child("MaternalGrandma", "Uncle", "Male")
        
        # Father
        self.tree.add_person("Father", "Male")
        self.tree.add_spouse("Mother", "Father", "Male")
        
        # Children
        self.tree.add_child("Mother", "Child1", "Male")
        self.tree.add_child("Mother", "Child2", "Female")
    
    def test_maternal_aunt(self):
        """Test getting maternal aunt."""
        result = self.tree.get_relationship("Child1", "Maternal-Aunt")
        self.assertEqual(result, "Aunt")
    
    def test_maternal_uncle(self):
        """Test getting maternal uncle."""
        result = self.tree.get_relationship("Child1", "Maternal-Uncle")
        self.assertEqual(result, "Uncle")
    
    def test_brother_in_law(self):
        """Test getting brother-in-law."""
        self.tree.add_spouse("Child2", "BrotherInLaw", "Male")
        result = self.tree.get_relationship("Child1", "Brother-In-Law")
        self.assertEqual(result, "BrotherInLaw")
    
    def test_sister_in_law(self):
        """Test getting sister-in-law."""
        self.tree.add_spouse("Child1", "SisterInLaw", "Female")
        result = self.tree.get_relationship("Child2", "Sister-In-Law")
        self.assertEqual(result, "SisterInLaw")


if __name__ == "__main__":
    unittest.main()
