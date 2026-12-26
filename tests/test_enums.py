# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: MIT

"""Tests of the Category and Urgency enums."""

import pytest

from notification import Category, Urgency


@pytest.mark.parametrize("category", Category)
def test_category_from_str(category: Category) -> None:
    assert Category.from_str(f" {category.value.upper()} ") is category


@pytest.mark.parametrize("urgency", Urgency)
def test_urgency_from_str(urgency: Urgency) -> None:
    assert Urgency.from_str(f" {urgency.name.title()} ") is urgency


def test_invalid_str() -> None:
    with pytest.raises(ValueError, match="not a valid category"):
        Category.from_str("invalid")
    with pytest.raises(ValueError, match="not a valid urgency level"):
        Urgency.from_str("invalid")
