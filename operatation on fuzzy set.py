class FuzzySet:
    def __init__(self, universe, membership_function):
        self.universe = universe 
        self.membership_function = membership_function 

    def membership(self, element):
        """Returns the membership value of an element."""
        return self.membership_function.get(element, 0.0)

    def __add__(self, other):
        """Union operation (max membership values)."""
        if self.universe != other.universe:
            raise ValueError("Universes must be the same for union operation.")
        
        new_membership_function = {}
        for element in self.universe:
            new_membership_function[element] = max(self.membership(element), other.membership(element))
        
        return FuzzySet(self.universe, new_membership_function)

    def __mul__(self, other):
        """Intersection operation (min membership values)."""
        if self.universe != other.universe:
            raise ValueError("Universes must be the same for intersection operation.")
        
        new_membership_function = {}                              
        for element in self.universe:
            new_membership_function[element] = min(self.membership(element), other.membership(element))
        
        return FuzzySet(self.universe, new_membership_function)

    def complement(self):
        """Returns the complement of the fuzzy set."""
        new_membership_function = {}
        for element in self.universe:
            new_membership_function[element] = 1.0 - self.membership(element)
        
        return FuzzySet(self.universe, new_membership_function)

    def __repr__(self):
        """String representation of the fuzzy set."""
        return f"FuzzySet({self.membership_function})"


if __name__ == "__main__":
    universe = ['a', 'b', 'c', 'd']

    membership_A = {'a': 0.9, 'b': 0.6, 'c': 0.2, 'd': 0.0}
    membership_B = {'a': 0.4, 'b': 0.8, 'c': 0.5, 'd': 0.1}

    fuzzy_set_A = FuzzySet(universe, membership_A)
    fuzzy_set_B = FuzzySet(universe, membership_B)
    union_set = fuzzy_set_A + fuzzy_set_B
    intersection_set = fuzzy_set_A * fuzzy_set_B
    complement_A = fuzzy_set_A.complement()
    complement_B = fuzzy_set_B.complement()
    
    print("Fuzzy Set A:", fuzzy_set_A)
    print("Fuzzy Set B:", fuzzy_set_B)
    print("Union of A and B:", union_set)
    print("Intersection of A and B:", intersection_set)
    print("Complement of A:", complement_A)
    print("Complement of B:", complement_B)
