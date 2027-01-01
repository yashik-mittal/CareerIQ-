
import pytest

from resume_processor.job_config import (
    get_available_roles,
    get_job_description
)


def test_get_available_roles():
    roles = get_available_roles()

    assert isinstance(roles, list)
    assert len(roles) > 0
    assert "Data Analyst" in roles


def test_get_job_description_valid_role():
    description = get_job_description("Data Analyst")

    assert description is not None
    assert description != ""


def test_get_job_description_invalid_role():
    description = get_job_description("Doctor")

    assert description is None or description == ""
