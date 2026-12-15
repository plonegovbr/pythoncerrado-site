from pytest_plone import fixtures_factory
from pythoncerrado.site.testing import FUNCTIONAL_TESTING
from pythoncerrado.site.testing import INTEGRATION_TESTING


pytest_plugins = ["pytest_plone"]


# ACCEPTANCE_TESTING is left out: only the robot server of the acceptance
# tests loads it, by dotted name, and its settings must not reach these tests.
globals().update(
    fixtures_factory((
        (FUNCTIONAL_TESTING, "functional"),
        (INTEGRATION_TESTING, "integration"),
    ))
)
