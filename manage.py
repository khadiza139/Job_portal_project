
#!/usr/bin/env python
import os, sys
def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE','Khadiza_Akter_Mimyea_Job_Portal.settings')
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)
if __name__=='__main__':
    main()
