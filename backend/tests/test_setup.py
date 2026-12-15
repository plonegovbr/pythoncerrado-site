from plone import api


class TestSetup:
    def test_project_installed(self, installer):
        """O perfil do projeto está instalado."""
        assert installer.is_product_installed("project") is True

    def test_addon_installed(self, installer):
        """O pythoncerrado.site está instalado no site."""
        assert installer.is_product_installed("pythoncerrado.site") is True

    def test_profile_depends_on_addon(self, portal):
        """O perfil do projeto instala o pythoncerrado.site."""
        setup_tool = api.portal.get_tool("portal_setup")
        dependencies = setup_tool.getDependenciesForProfile("project:default")
        assert "profile-pythoncerrado.site:default" in dependencies
