from states import Code
from utils import run_termux_command
from sensors import is_screen_on

def input_text_dialog(title = ''):
    command = ['termux-dialog', '-t', title, '-m']
    # if (not is_screen_on()):
    #     return {
    #         success: False,
    #         code: Code.INAPPROPRIATE_STATE
    #     }
    res = run_termux_command(command)['stdout']
    if res['code'] == -2:
        return {
            "success": False,
            "code": Code.CANCELLED,
            "message": 'Cancelled by the User'
        }
    text : str = res['text']
    if len(text) == 0:
        return {
            "success": False,
            "code": Code.CANCELLED,
            "message": 'No Data Given'
        }
    return {
        "success" : True,
        "code": Code.SUCCESS,
        "text" : text.strip()
    }
