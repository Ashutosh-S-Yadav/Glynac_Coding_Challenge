"""
Command processor for handling family tree operations.
"""

from family_tree import FamilyTree


class CommandProcessor:
    """Processes commands for family tree operations."""
    
    def __init__(self, family_tree):
        """
        Initialize the command processor.
        
        Args:
            family_tree (FamilyTree): The family tree to operate on
        """
        self.family_tree = family_tree
    
    def process_command(self, command_line):
        """
        Process a single command line.
        
        Args:
            command_line (str): The command line to process
            
        Returns:
            str or None: Output message if any
        """
        parts = command_line.strip().split()
        
        if not parts:
            return None
        
        command = parts[0]
        
        if command == "ADD_CHILD":
            # ADD_CHILD Mother_Name Child_Name Gender
            if len(parts) != 4:
                return "Invalid command format"
            mother_name, child_name, child_gender = parts[1], parts[2], parts[3]
            return self.family_tree.add_child(mother_name, child_name, child_gender)
        
        elif command == "GET_RELATIONSHIP":
            # GET_RELATIONSHIP Person_Name Relationship
            if len(parts) != 3:
                return "Invalid command format"
            person_name, relationship = parts[1], parts[2]
            return self.family_tree.get_relationship(person_name, relationship)
        
        elif command == "ADD_SPOUSE":
            # ADD_SPOUSE Person_Name Spouse_Name Spouse_Gender
            if len(parts) != 4:
                return "Invalid command format"
            person_name, spouse_name, spouse_gender = parts[1], parts[2], parts[3]
            return self.family_tree.add_spouse(person_name, spouse_name, spouse_gender)
        
        return None
    
    def process_file(self, filename):
        """
        Process commands from a file.
        
        Args:
            filename (str): Path to the file containing commands
        """
        try:
            with open(filename, 'r') as f:
                for line in f:
                    result = self.process_command(line)
                    if result:
                        print(result)
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found")
        except Exception as e:
            print(f"Error processing file: {e}")
