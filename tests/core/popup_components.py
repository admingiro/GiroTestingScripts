#popup_components.py
from pywinauto import Desktop

def catch_warning_popup(popup_title="Aviso !", button_title="Aceptar", wait_time=3):
    """
    Searches the top-level Desktop for a pop-up warning, dismisses it, 
    and returns the extracted error message safely.
    """
    desktop = Desktop(backend="win32")
    popup = desktop.window(title=popup_title)
    
    if popup.exists(timeout=wait_time):
        try:
            raw_texts = popup.texts()
            filtered_texts = [t for t in raw_texts if t and t not in (popup_title, button_title)]
            error_msg = " ".join(filtered_texts)
            if not error_msg.strip():
                error_msg = "Popup detected but no readable text found."
        except Exception:
            error_msg = "Warning text could not be extracted."  
        btn = popup.child_window(title=button_title)
        btn.click()
        
        popup.wait_not("visible", timeout=wait_time)
        return error_msg
        
    return None
    
def handle_calendar_popup(popup_title="Calendario", action="today", wait_time=3):
    """
    Searches the top-level Desktop for the calendar window, selects a date 
    (clicking 'Today' by default), and confirms it.
    """
    desktop = Desktop(backend="win32")
    calendar_popup = desktop.window(title=popup_title)
    
    if calendar_popup.exists(timeout=wait_time):
        calendar_popup.set_focus()
        try:
            if action == "today":
                calendar_popup.child_window(title="Today Button").click()
            else:
                calendar_popup.type_keys("{ENTER}")
        except Exception:
            calendar_popup.type_keys("{ENTER}")
            
        calendar_popup.wait_not("visible", timeout=wait_time)
        return True
        
    return False
    
from pywinauto import Desktop


def handle_confirmation_popup(popup_title="Confirmación",accept=True,wait_time=3):
    """
    Searches the top-level Desktop for a pop-up decision, click yes if not it clicks np, 
    and returns the extracted error message safely.
    """
    desktop = Desktop(backend="win32")
    popup = desktop.window(title=popup_title)

    if not popup.exists(timeout=wait_time):
        return False
    popup.set_focus()

    try:
        button_title = "Si" if accept else "No"
        btn = popup.child_window(title=button_title)
        btn.click_input()
        popup.wait_not("visible", timeout=wait_time)
        return True

    except Exception as e:

        raise Exception(
            f"Unable to process confirmation popup: {e}"
        )
