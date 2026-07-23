import pytest
from app.services.nutrition import calculate_protein_per_serving, is_high_protein

@pytest.mark.smoke
def test_norm():
    result = calculate_protein_per_serving(40,2)
    assert result == 20

def test_one_serving():
    result = calculate_protein_per_serving(40,1)
    assert result == 40

def test_null_serving():                                                                                                                                                                                    
    result = calculate_protein_per_serving(40,0)
    assert result == 0

def test_fraction():                                                                                                                                                                                    
    result = calculate_protein_per_serving(25,3)
    assert result == 8.33

def test_large_values():  
    # Arrange
    total = 200        
    # Act                                                                                                                                                                          
    result = calculate_protein_per_serving(total,4)
    # Assert
    assert result == 50

def test_fail():
    result = calculate_total_protein(30, 4)
    assert result == 120

def test_is_high_protein():
    result = is_high_protein(25)
    assert result == True

def test_is_high_protein_false():
    result = is_high_protein(15)
    assert result == False

def test_is_high_protein_true():
    result = is_high_protein(20)
    assert result == True