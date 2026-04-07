# Family Tree System

A clean, extensible object-oriented family tree management system built in Python.

## Features

- **Person Management**: Track individuals with their gender, parents, spouse, and children
- **Relationship Queries**: Find various family relationships including:
  - Direct: Son, Daughter, Siblings
  - In-laws: Brother-In-Law, Sister-In-Law
  - Extended: Maternal/Paternal Aunt/Uncle
- **Command Processing**: Read and execute commands from files
- **Validation**: Proper error handling with meaningful messages

## Architecture

The system follows clean OOP design principles with clear separation of concerns:

### Classes

1. **Person** (`person.py`)
   - Represents an individual in the family tree
   - Manages relationships (mother, father, spouse, children)
   - Provides methods to query different relationship types

2. **FamilyTree** (`family_tree.py`)
   - Manages the overall family structure
   - Maintains a registry of all family members
   - Handles operations like adding children and spouses
   - Routes relationship queries to appropriate Person methods

3. **CommandProcessor** (`command_processor.py`)
   - Processes text commands from files or strings
   - Parses command syntax and delegates to FamilyTree
   - Handles file I/O and error reporting

## Usage

### Command Line

```bash
python main.py commands.txt
```

### Command Format

The system supports three commands:

#### 1. ADD_CHILD
Add a child to a mother (only mothers can add children).

```
ADD_CHILD <Mother_Name> <Child_Name> <Gender>
```

Example:
```
ADD_CHILD Flora Victoire Female
```

Responses:
- `CHILD_ADDITION_SUCCEEDED` - Child added successfully
- `PERSON_NOT_FOUND` - Mother doesn't exist
- `CHILD_ADDITION_FAILED` - Attempted to add child to non-female person

#### 2. GET_RELATIONSHIP
Query relationships for a person.

```
GET_RELATIONSHIP <Person_Name> <Relationship_Type>
```

Supported relationships:
- `Son` - All male children
- `Daughter` - All female children
- `Siblings` - All siblings (same mother)
- `Brother-In-Law` - Spouse's brothers + sisters' husbands
- `Sister-In-Law` - Spouse's sisters + brothers' wives
- `Maternal-Aunt` - Mother's sisters
- `Paternal-Aunt` - Father's sisters
- `Maternal-Uncle` - Mother's brothers
- `Paternal-Uncle` - Father's brothers

Example:
```
GET_RELATIONSHIP Lily Siblings
```

Responses:
- `<Name1> <Name2> ...` - Space-separated list of matching relatives
- `NONE` - No relatives of that type found
- `PERSON_NOT_FOUND` - Person doesn't exist

#### 3. ADD_SPOUSE (Optional utility command)
Add a spouse relationship.

```
ADD_SPOUSE <Person_Name> <Spouse_Name> <Spouse_Gender>
```

## Example Commands File

```
GET_RELATIONSHIP Bill Siblings
GET_RELATIONSHIP Flora Son
ADD_CHILD Flora Newborn Male
GET_RELATIONSHIP Victoire Sister-In-Law
GET_RELATIONSHIP Remus Maternal-Aunt
```

## Code Structure

```
family_tree_system/
├── person.py              # Person class with relationship methods
├── family_tree.py         # FamilyTree management class
├── command_processor.py   # Command parsing and execution
├── main.py               # Entry point and sample family initialization
├── commands.txt          # Sample commands file
└── README.md            # This file
```

## Design Principles

1. **Single Responsibility**: Each class has a clear, focused purpose
2. **Encapsulation**: Internal state is managed through methods
3. **Extensibility**: Easy to add new relationship types by adding methods
4. **Maintainability**: Clear naming and modular structure
5. **DRY (Don't Repeat Yourself)**: Common patterns abstracted into reusable methods

## Extending the System

### Adding New Relationships

1. Add a method to the `Person` class:
```python
def get_cousins(self):
    """Get all cousins."""
    cousins = []
    if self.mother:
        for aunt_uncle in self.mother.get_siblings():
            cousins.extend(aunt_uncle.children)
    if self.father:
        for aunt_uncle in self.father.get_siblings():
            cousins.extend(aunt_uncle.children)
    return list(set(cousins))  # Remove duplicates
```

2. Add to the `RELATIONSHIP_MAP` in `FamilyTree`:
```python
RELATIONSHIP_MAP = {
    ...
    'Cousins': 'get_cousins',
}
```

### Adding New Commands

Add command handling in `CommandProcessor.process_command()`:
```python
elif command == "REMOVE_PERSON":
    person_name = parts[1]
    return self.family_tree.remove_person(person_name)
```

## Testing

Run the system with the provided commands file:
```bash
python main.py commands.txt
```

Expected output:
```
Charlie Percy Ronald Ginerva
Louis
NONE
Dominique
NONE
NONE
CHILD_ADDITION_SUCCEEDED
Louis Newborn
Dominique Louis Newborn
PERSON_NOT_FOUND
PERSON_NOT_FOUND
```

## Requirements

- Python 3.6 or higher
- No external dependencies

## License

This is a demonstration project for educational purposes.
