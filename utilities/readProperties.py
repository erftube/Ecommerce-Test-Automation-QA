import configparser
import os

# Get the absolute path to the config file
current_dir = os.path.dirname(os.path.abspath(__file__))  # directory of this script
config_path = os.path.join(current_dir, '..', 'Configurations', 'config.ini')

config = configparser.RawConfigParser()
config.read(config_path)


class ReadConfig:

    @staticmethod
    def getApplicationURl():
        url = config.get('common info', 'base_URL')
        return url

    @staticmethod
    def getAdminEmail():
        adminEmail = config.get('common info', 'adminEmail')
        return adminEmail

    @staticmethod
    def getAdminPassword():
        password = config.get('common info', 'password')
        return password


rc = ReadConfig()
print(rc)
print(rc.getApplicationURl())