import core.ui_components as ui
import core.popup_components as pop
from pages.base_mdi import BaseMDIWindow
from data.registros_patronales import RP_FIELDS

class RegistroPatronalPage(BaseMDIWindow):

    def open(self):
        """
        Abre la pantalla de Registros Patronales
        """

        return self.open_screen(
            screen_key="registros_patronales",
            target_title_re="Catálogo de Registros Patronales.*"
        )

    def new(self, rp_window):
        """
        Activa el modo inserción
        """

        self.action_insert(rp_window)

    def get_edition_panel(self, rp_window):
        """
        Obtiene el panel de edición
        """

        edition_tab = rp_window.child_window(
            title="&2. Edición",
            class_name="TTabSheet"
        )

        edition_panel = edition_tab.child_window(
            class_name="TPanel"
        )

        return edition_tab, edition_panel

    def fill_data(self, edition_panel, data):
        """
        Llena toda la información del Registro Patronal
        """

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["clave"],
            data["Clave"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["nombre"],
            data["Nombre"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["reg_patronal"],
            data["Reg_Patronal"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["representante"],
            data["Representante"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["guia_magnetica"],
            data["Guia_Magnetica"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["fax"],
            data["Fax"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["telefono"],
            data["Telefono"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["municipio"],
            data["Municipio"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["delegacion"],
            data["Delegacion"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["cp"],
            data["CP"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["colonia"],
            data["Colonia"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["int"],
            data["Int"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["numero"],
            data["Numero"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["calle"],
            data["Calle"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["clase"],
            data["Clase"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["rfc"],
            data["RFC"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["reg_fiscal"],
            data["Regimen_Fiscal"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["ciudad"],
            data["Ciudad"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["origen"],
            data["Origen"]
        )

        ui.enter_text_tdb(
            edition_panel,
            RP_FIELDS["nom_fiscal"],
            data["Nom_Fiscal"]
        )

        ui.enter_text_tdb(
            edition_panel,
            0,
            data["RT"],
            target_class="TDBCampoNum"
        )

        ui.select_text_tdb(
            edition_panel,
            1,
            data["Zona_Economica"],
            target_class="TDBCampoComb"
        )

        ui.select_text_tdb(
            edition_panel,
            0,
            data["Estado"],
            target_class="TDBCampoComb"
        )

    def save(self, edition_tab):

        self.action_save(edition_tab)

        warning_text = pop.catch_warning_popup(
            popup_title="Aviso !",
            button_title="Aceptar"
        )

        if warning_text:

            print(
                f"Warning handled automatically: '{warning_text}'"
            )

            pop.handle_calendar_popup(
                popup_title="Calendario",
                action="today"
            )
            
            pop.handle_confirmation_popup(
                popup_title="Confirmación",
                accept=True
            )
        return warning_text
        
    def delete(self, edition_tab):
        self.action_tab(edition_tab,"1")
        cat_page = get_current_giro_window()
        enter_text_tdb(cat_page, 0, "17")
        self.action_delete()
        self.action_enter()
