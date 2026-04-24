from typing import Dict, Tuple, List, Optional


def revise(domains: Dict[Tuple[int, int], List[int]], 
          xi: Tuple[int, int], 
          xj: Tuple[int, int]) -> bool:
    
    revised = False
    to_remove = []
    
    for value_xi in domains[xi]:
        if not any(value_xi != value_xj for value_xj in domains[xj]):
            to_remove.append(value_xi)
            revised = True
    
    for value in to_remove:
        domains[xi].remove(value)
    
    return revised


def ac3_algorithm(domains: Dict[Tuple[int, int], List[int]], 
                  variables: List[Tuple[int, int]], 
                  neighbors: Dict[Tuple[int, int], List[Tuple[int, int]]]) -> bool:
    
    queue: List[Tuple[Tuple[int, int], Tuple[int, int]]] = [
        (xi, xj) for xi in variables for xj in neighbors[xi]
    ]
    
    while queue:
        xi, xj = queue.pop(0)
        
        if revise(domains, xi, xj):
            if len(domains[xi]) == 0:
                return False
            
            for xk in neighbors[xi]:
                if xk != xj:
                    queue.append((xk, xi))
    
    return True


def select_unassigned_variable(assignment: Dict[Tuple[int, int], int], 
                               domains: Dict[Tuple[int, int], List[int]], 
                               variables: List[Tuple[int, int]]) -> Optional[Tuple[int, int]]:
    
    unassigned = [v for v in variables if v not in assignment]
    
    if not unassigned:
        return None
    
    return min(unassigned, key=lambda var: len(domains[var]))


def order_domain_values(var: Tuple[int, int], 
                       domains: Dict[Tuple[int, int], List[int]]) -> List[int]:
    
    return domains[var]


def is_consistent(var: Tuple[int, int], 
                 value: int, 
                 assignment: Dict[Tuple[int, int], int], 
                 neighbors: Dict[Tuple[int, int], List[Tuple[int, int]]]) -> bool:
    
    for neighbor in neighbors[var]:
        if neighbor in assignment and assignment[neighbor] == value:
            return False
    
    return True


def backtrack(assignment: Dict[Tuple[int, int], int], 
             domains: Dict[Tuple[int, int], List[int]], 
             variables: List[Tuple[int, int]], 
             neighbors: Dict[Tuple[int, int], List[Tuple[int, int]]]) -> Optional[Dict[Tuple[int, int], int]]:
    
    if len(assignment) == len(variables):
        return assignment
    
    var = select_unassigned_variable(assignment, domains, variables)
    
    if var is None:
        return None
    
    for value in order_domain_values(var, domains):
        if is_consistent(var, value, assignment, neighbors):
            assignment[var] = value
            
            result = backtrack(assignment, domains, variables, neighbors)
            
            if result is not None:
                return result
            
            del assignment[var]
    
    return None


def backtracking_search(domains: Dict[Tuple[int, int], List[int]], 
                       variables: List[Tuple[int, int]], 
                       neighbors: Dict[Tuple[int, int], List[Tuple[int, int]]]) -> Optional[Dict[Tuple[int, int], int]]:
    
    assignment: Dict[Tuple[int, int], int] = {}
    
    for var in variables:
        if len(domains[var]) == 1:
            assignment[var] = domains[var][0]
    
    return backtrack(assignment, domains, variables, neighbors)