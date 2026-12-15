from OFS.Application import AppInitializer
from plone.app.contenttypes.testing import PLONE_APP_CONTENTTYPES_FIXTURE
from plone.app.robotframework.testing import REMOTE_LIBRARY_BUNDLE_FIXTURE
from plone.app.testing import applyProfile
from plone.app.testing import FunctionalTesting
from plone.app.testing import IntegrationTesting
from plone.app.testing import PloneSandboxLayer
from plone.testing.zope import WSGI_SERVER_FIXTURE

import pythoncerrado.site


class Layer(PloneSandboxLayer):
    defaultBases = (PLONE_APP_CONTENTTYPES_FIXTURE,)

    def setUpZope(self, app, configurationContext):
        # Load any other ZCML that is required for your tests.
        # The z3c.autoinclude feature is disabled in the Plone fixture base
        # layer.
        import plone.restapi

        self.loadZCML(package=plone.restapi)
        self.loadZCML(package=pythoncerrado.site)

    def setUpPloneSite(self, portal):
        applyProfile(portal, "pythoncerrado.site:default")


FIXTURE = Layer()

INTEGRATION_TESTING = IntegrationTesting(
    bases=(FIXTURE,),
    name="Pythoncerrado.SiteLayer:IntegrationTesting",
)


FUNCTIONAL_TESTING = FunctionalTesting(
    bases=(FIXTURE, WSGI_SERVER_FIXTURE),
    name="Pythoncerrado.SiteLayer:FunctionalTesting",
)


class AcceptanceLayer(PloneSandboxLayer):
    """Site used by the frontend acceptance tests.

    The frontend runs in seamless mode, as in production: its server proxies
    ``++api++`` to this site through ``VirtualHostBase`` URLs, so the test Zope
    needs a virtual host monster, which a real Zope root has.
    """

    defaultBases = (FIXTURE,)

    def setUpZope(self, app, configurationContext):
        """Install virtual hosting, as the frontend reaches Plone through it.

        :param app: The Zope application.
        :param configurationContext: The ZCML configuration context.
        """
        AppInitializer(app).install_virtual_hosting()


ACCEPTANCE_FIXTURE = AcceptanceLayer()


ACCEPTANCE_TESTING = FunctionalTesting(
    bases=(
        ACCEPTANCE_FIXTURE,
        REMOTE_LIBRARY_BUNDLE_FIXTURE,
        WSGI_SERVER_FIXTURE,
    ),
    name="Pythoncerrado.SiteLayer:AcceptanceTesting",
)
