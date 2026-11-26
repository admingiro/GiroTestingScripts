import pytest
import time
import core.ui_components as ui
from pages.registro_patronal_page import RegistroPatronalPage
from pywinauto import Desktop
from data.registros_patronales import RP_VALID

class TestGiroRegistroPatronal:
    @pytest.mark.debug(reason="Not finished")
    
    def test_open_rp_window(self, app_GIRO_RH):
        page = RegistroPatronalPage(app_GIRO_RH)
        try:
            rp_window = page.open()
            time.sleep(0.5)
            page.new(rp_window)
            edition_panel,edition_tab = page.get_edition_panel(rp_window)
            page.fill_data(edition_panel,RP_VALID)
            page.save(edition_tab)
            page.delete(edition_tab)
            
        except Exception as e:
            pytest.fail(f"Open RP window failed, {e}")

        