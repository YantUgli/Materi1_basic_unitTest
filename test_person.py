from person import Person
import pytest

def test_person_greet():
    person = Person("jhon", 19)

    assert person.greet() == 'hello, my name is jhon'

def test_person_is_adult():
    person = Person("jhon", 19)
    
    assert person.is_adult()



def test_person_not_adult():
    kids = Person("ani", 15)

    assert not kids.is_adult()

def test_person_birthday():
    person = Person("jhon", 19)

    person.birthday()

    assert person.age == 20

def test_name_not_string():
    with pytest.raises(ValueError):
        Person(90, 19)
    
def test_age_not_int():
    with pytest.raises(ValueError):
        Person("90", "string")

def test_person_rename():
    person = Person('bob', 10)
    person.rename('budi')

    assert person.name == 'budi'

def test_rename_not_string():
    with pytest.raises(ValueError):
        Person('budy', 19).rename(0)