"""
Main entry point for the Family Tree System.
"""

from family_tree import FamilyTree
from command_processor import CommandProcessor


def initialize_sample_family(family_tree):
    """
    Initialize a sample family tree (King Arthur's family).
    This can be customized or loaded from a config file.
    """
    # Root family - King Arthur and Queen Margret
    king_arthur = family_tree.add_person("King-Arthur", "Male")
    queen_margret = family_tree.add_person("Queen-Margret", "Female")
    king_arthur.add_spouse(queen_margret)
    
    # First generation children
    family_tree.add_child("Queen-Margret", "Bill", "Male")
    family_tree.add_child("Queen-Margret", "Charlie", "Male")
    family_tree.add_child("Queen-Margret", "Percy", "Male")
    family_tree.add_child("Queen-Margret", "Ronald", "Male")
    family_tree.add_child("Queen-Margret", "Ginerva", "Female")
    
    # Spouses
    family_tree.add_spouse("Bill", "Flora", "Female")
    family_tree.add_spouse("Percy", "Audrey", "Female")
    family_tree.add_spouse("Ronald", "Helen", "Female")
    family_tree.add_spouse("Ginerva", "Harry", "Male")
    
    # Second generation children
    family_tree.add_child("Flora", "Victoire", "Female")
    family_tree.add_child("Flora", "Dominique", "Female")
    family_tree.add_child("Flora", "Louis", "Male")
    
    family_tree.add_child("Audrey", "Molly", "Female")
    family_tree.add_child("Audrey", "Lucy", "Female")
    
    family_tree.add_child("Helen", "Rose", "Female")
    family_tree.add_child("Helen", "Hugo", "Male")
    
    family_tree.add_child("Ginerva", "James", "Male")
    family_tree.add_child("Ginerva", "Albus", "Male")
    family_tree.add_child("Ginerva", "Lily", "Female")
    
    # Third generation spouses
    family_tree.add_spouse("Victoire", "Ted", "Male")
    family_tree.add_spouse("Rose", "Malfoy", "Male")
    
    # Third generation children
    family_tree.add_child("Victoire", "Remus", "Male")
    family_tree.add_child("Rose", "Draco", "Male")
    family_tree.add_child("Rose", "Aster", "Female")


def main():
    """Main function to run the family tree system."""
    # Initialize family tree
    family_tree = FamilyTree()
    
    # Initialize with sample family (optional)
    initialize_sample_family(family_tree)
    
    # Create command processor
    processor = CommandProcessor(family_tree)
    
    # Process commands from file
    import sys
    
    if len(sys.argv) > 1:
        filename = sys.argv[1]
        processor.process_file(filename)
    else:
        # Interactive mode or use default commands file
        print("Usage: python main.py <commands_file>")
        print("\nExample commands:")
        print("  ADD_CHILD Flora Ted Male")
        print("  GET_RELATIONSHIP Bill Siblings")
        print("  GET_RELATIONSHIP Lily Maternal-Aunt")
        print("\nTrying sample queries on pre-loaded family:")
        print()
        
        # Run some example queries
        sample_queries = [
            "GET_RELATIONSHIP Lily Siblings",
            "GET_RELATIONSHIP Victoire Brother-In-Law",
            "GET_RELATIONSHIP Remus Maternal-Aunt",
            "GET_RELATIONSHIP Lily Paternal-Uncle",
            "ADD_CHILD Flora Newborn Male"
        ]
        
        for query in sample_queries:
            print(f"Command: {query}")
            result = processor.process_command(query)
            if result:
                print(f"Output: {result}")
            print()


if __name__ == "__main__":
    main()
