from interface.dialog import input_text_dialog
from interface.toast import toast

def main():
    res = input_text_dialog(title='What is going on your mind?')
    toast(res['text'])

if __name__ == '__main__':
    main()
