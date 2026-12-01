"""Regression tests for EcucContainerValue identity equality.

EcucContainerValue is a dataclass whose default structural __eq__ compared every
field, including the cyclic parent / sub_containers / referenced_by / module_config
back-pointers. Comparing two *distinct* container objects then recursed through the
object graph forever (RecursionError in the tree view's _select_instance traversal).

Containers are unique runtime objects, so equality is object identity and must never
walk the cyclic graph.
"""
from autosar_configurator.core.model.configuration_model import (
    EcucContainerValue,
    EcucReferenceValue,
)


def _linked_pair():
    """Two distinct containers that reference each other cyclically."""
    c1 = EcucContainerValue(short_name="C1", definition_ref="/Def/C")
    c2 = EcucContainerValue(short_name="C2", definition_ref="/Def/C")
    # parent/sub_containers cycle
    c1.sub_containers = [c2]
    c2.parent = c1
    # module_config cycle
    c1.module_config = c2
    c2.module_config = c1
    # referenced_by cycle (same shape as WorkspaceProject.build_reverse_reference_index)
    ref = EcucReferenceValue(
        definition_ref="/Def/Ref",
        value_ref="/Config/C1",
        dest_type="ECUC-REFERENCE-DEF",
    )
    ref.target = c1
    c2.referenced_by = [ref]
    return c1, c2


def test_same_object_is_equal():
    c1, c2 = _linked_pair()
    assert c1 == c1
    assert c2 == c2


def test_distinct_objects_are_not_equal():
    c1, c2 = _linked_pair()
    # Would previously RecursionError via the parent/sub_containers/referenced_by cycle.
    assert c1 != c2
    assert not (c1 == c2)


def test_equality_is_identity_not_structural():
    # Same short_name and definition_ref, different objects -> not equal.
    a = EcucContainerValue(short_name="Same", definition_ref="/Def/Same")
    b = EcucContainerValue(short_name="Same", definition_ref="/Def/Same")
    assert a != b


def test_hash_matches_identity_equality():
    c1, c2 = _linked_pair()
    assert hash(c1) == hash(c1)
    assert len({c1, c2}) == 2
    assert c1 in [c1, c2]
    assert c2 in {c1: "x", c2: "y"}


def test_comparison_with_unrelated_type_is_false():
    c1, _ = _linked_pair()
    assert (c1 == "not-a-container") is False
    assert (c1 != "not-a-container") is True


def test_reverse_reference_object_is_the_same_instance():
    """The exact identity the workspace reverse-ref index relies on."""
    c1, c2 = _linked_pair()
    # referenced_by stores the *same* EcucReferenceValue object.
    ref = c2.referenced_by[0]
    assert ref.target is c1